# BUG review: colibri_bounty\config.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\config.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:31
- tokens: in 2981 / out 11186
- est cost: $0.0070

---

## Verdict

Mostly safe to ship: no injection/secret/auth issues, and the malformed-config fallbacks are genuinely defensive. The biggest risk is **silent mislocation of data** — `dump_dir()` ignores both the `BOUNTY_CORPUS_ROOT` override and an explicit `root` argument whenever `config.json` carries a `dump_dir` key, so a sandboxed/test run can still write dumps into the production location.

## Bugs & vulnerabilities

**[MEDIUM] `dump_dir()` ignores env override and explicit `root` when config has `dump_dir`** - `line 90`
- What: `dump_dir` unconditionally reads `config.json` first (line 90-93) and returns the config `dump_dir` before ever consulting `root` or the environment. This contradicts the module docstring's claim of "the same precedence style" as `corpus_resolution()` (env > config > default). For dumps, the precedence is config > root-arg > env-via-`corpus_root()`.
- Trigger: `BOUNTY_CORPUS_ROOT=/tmp/sandbox python -m colibri_bounty ...` (or `dump_dir(root=sandbox)`) while `PROJECT_DIR/config.json` contains `"dump_dir": "E:\\prod-dumps"`. The dump is written to `E:\prod-dumps`.
- Impact: Dumps land outside the intended corpus, so a test/sandbox run contaminates or overwrites production dump data; the resolution "receipt" for the corpus root disagrees with where dumps actually go.
- Fix:
```python
def dump_dir(root: Path | None = None) -> Path:
    if root is not None:                      # explicit arg always wins
        return Path(root) / "dumps"
    raw, _ = _config_read()
    d = raw.get("dump_dir") if raw else None
    if isinstance(d, str) and d:
        return Path(d)
    return corpus_root() / "dumps"            # honours BOUNTY_CORPUS_ROOT
```
(If config must override env, make that explicit and document it — don't leave the precedence implicit.)

**[MEDIUM] `corpus_resolution()` reads `config.json` twice (TOCTOU + wasted I/O)** - `line 60` and `line 63`
- What: Line 60 calls `_config_file_root()` (which reads the file at line 43), then line 63 calls `_config_read()` again. The file is parsed twice per resolution on the "config lost" path.
- Trigger: Config has no usable `corpus_root` (missing/empty/non-string). Between the two reads the file is deleted or rewritten (e.g., a writer/atomic-rename, or an editor saving concurrently).
- Impact: The returned `(path, source, reason)` can be internally inconsistent — e.g., read #1 saw a valid object with an empty key (expect `config-corpus-root-empty`), read #2 sees it deleted and reports `config-missing`. Since this tuple is the "stamp" on every measurement row, the receipt can be wrong. Also doubles I/O on every CLI invocation.
- Fix: read once and derive both the root and the reason from the same snapshot:
```python
raw, code = _config_read()
if raw is None:
    return DEFAULT_CORPUS_ROOT, "default", code
root = raw.get("corpus_root")
if isinstance(root, str) and root:
    return Path(root), "config.json", "config-corpus-root"
if root is None or root == "":
    return DEFAULT_CORPUS_ROOT, "default", "config-corpus-root-empty"
return DEFAULT_CORPUS_ROOT, "default", "config-corpus-root-not-string"
```

**[MEDIUM] Uncaught `RecursionError` breaks `corpus_probe()`'s never-raise contract** - `line 28`
- What: `_config_read` catches `json.JSONDecodeError`, `UnicodeDecodeError`, and `OSError`, but not `RecursionError`. CPython's JSON decoder raises `RecursionError` on deeply nested input (e.g. tens of thousands of `[[[...]]]`), and `MemoryError` on huge files.
- Trigger: A corrupted or adversarially placed `config.json` with pathological nesting; every call into `corpus_probe()`/`corpus_root()` then raises instead of returning `False`s.
- Impact: Violates the explicitly documented "never raises" contract (lines 100-101) and the EV-254 F3 gate rationale in the comment at lines 30-32; crashes all CLI paths that read config.
- Fix: widen the guard, e.g. `except (json.JSONDecodeError, UnicodeDecodeError, OSError, RecursionError):` (and consider `MemoryError`), returning `None, "config-invalid-json"`.

**[LOW] Relative `corpus_root` / `dump_dir` resolve against CWD, not the config location** - `line 47`, `line 59`, `line 93`
- What: `Path(root)` is built from a config/env string without a base, so a relative value like `"corpus_root": "data/corpus"` is interpreted relative to the process working directory, not `PROJECT_DIR` where `config.json` lives.
- Trigger: Run the tool from any directory other than `PROJECT_DIR`.
- Impact: Silently reads/writes a different (or nonexistent) corpus depending on cwd — measurements appear "empty" or are taken against the wrong tree, with no error.
- Fix: anchor relative config/env paths to `PROJECT_DIR` (and document it): `p = Path(root); return p if p.is_absolute() else (PROJECT_DIR / p)`.

**[LOW] `_config_read` mislabels non-JSON failures as `config-invalid-json`** - `line 29`
- What: `OSError` (e.g. `PermissionError`, `EIO`, symlink loop) is reported with the same reason code as malformed JSON.
- Trigger: Unreadable config file (permissions, transient I/O).
- Impact: Misleading resolution receipt / diagnostics — operators chase a JSON problem that doesn't exist.
- Fix: split the handlers: `except (json.JSONDecodeError, UnicodeDecodeError): return None, "config-invalid-json"` and `except OSError: return None, "config-unreadable"`.

**[LOW] `if root` truthiness silently discards explicit falsy `root`** - `line 77`, `line 85`, `line 94`, `line 102`
- What: `Path(root) if root else corpus_root()` treats any falsy value as "not provided." For `Path` this is fine (always truthy), but a caller passing `root=""` (or `0`/`False`) gets `corpus_root()` instead of an error or the requested path.
- Trigger: `db_path("")`, `corpus_probe("")`, `ensure_dirs("")`.
- Impact: Silent fallback to the resolved corpus root, masking a caller bug.
- Fix: use `if root is not None`.

## Missing safeguards

- **No error handling in `ensure_dirs`** (line 80): `mkdir` raises `FileExistsError` if `root` is an existing *file*, and `PermissionError`/`OSError` otherwise. These propagate uncaught; the function returns a `dict[str, Path]` as if creation succeeded on every call.
- **`ensure_dirs` never creates the dump directory** returned by `dump_dir()`, so callers that `mkdir` implicitly rely on the dumps path existing (it won't when `dump_dir` is configured separately).
- **No validation of `BOUNTY_CORPUS_ROOT`** (line 57-59): a whitespace-only or null-byte value becomes a valid-looking winner; consider rejecting/normalizing before it becomes the stamped resolution.
- **No tests for precedence edge cases**: env set + config `dump_dir` present; empty-string vs `None` vs non-string `corpus_root`; relative paths under a changed cwd; unreadable (`PermissionError`) config; deeply-nested-JSON config; `dump_dir(root=...)` overriding config.
- **No documented relative-path base**: neither `config.json` nor the module states whether paths are cwd- or config-relative; make it explicit and test it.