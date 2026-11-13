# BUG review: colibri_bounty\mirrors.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\mirrors.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:36
- tokens: in 4612 / out 36934
- est cost: $0.0226

---

## Verdict
Not safe to ship as-is. The mirror sync path trusts dict keys, `ref`, and `url` values, so if any of those are attacker-influenced you get path traversal/arbitrary filesystem writes and git option injection (RCE); even with trusted inputs, the advertised offline `roots` workflow is broken by URL-override and JSON-serialization bugs.

## Bugs & vulnerabilities

**[CRITICAL] Arbitrary filesystem write/reset via unvalidated mirror name** - `line 94-95`, `line 41`, `line 45`
- What: `sync_all` does `Path(mirrors_dir) / name` using a raw dict key, then `_sync_detail` runs `mkdir`, `git clone ... str(dest)`, or `git fetch` + `git reset --hard` inside that path. `name` is never checked for separators, `..`, or absolute paths.
- Trigger: `urls` or `roots` containing `"../../tmp/pwn"`, `"/tmp/pwn"`, or any absolute/traversal key.
- Impact: creates directories outside `mirrors_dir`, clones files there, or destructively resets an existing git repo outside the mirror root.
- Fix: validate each `name` as a single safe path component, and/or resolve the destination and assert `dest.resolve().is_relative_to(mirrors_dir.resolve())` before any operation.

**[CRITICAL] Git option injection via `ref` / `url`** - `line 35`, `line 45`
- What: `_sync_detail` passes `ref` as a positional arg to `git fetch` after `origin` (`git fetch --depth 1 origin ref`). Git parses options after non-option arguments, so a `ref` starting with `-` can inject options such as `--upload-pack=<cmd>`. Line 45 similarly passes `url` as a positional to `git clone`, so a `url` starting with `-` can inject clone options.
- Trigger: `sync_all(..., ref="--upload-pack=/tmp/pwn")` or `urls={"x": "--upload-pack=/tmp/pwn"}`.
- Impact: arbitrary command execution via git’s `--upload-pack` (and potentially other git options), plus SSRF/local file access.
- Fix: insert `--` before positionals: `runner("fetch", "--depth", "1", "--", "origin", ref, ...)` and `runner("clone", "--depth", "1", ..., "--", url, str(dest))`; also reject `ref`/`url` values starting with `-`.

**[HIGH] Existing mirror ignores the `url` override** - `line 34-40`
- What: When `dest/.git` exists, `_sync_detail` fetches from the existing `origin` remote and never uses the passed `url`. `roots` URL overrides therefore only apply to fresh clones.
- Trigger: run `sync_all` with `roots` pointing to a new local path after the mirror already exists.
- Impact: offline batch runs silently fetch from the old remote (network access, wrong repo), while the manifest records the new URL. Contract violation.
- Fix: run `git remote set-url origin <url>` before fetch, or fetch directly from `url` (`git fetch --depth 1 <url> <ref>`).

**[HIGH] `write_manifest` crashes on `Path` values from `roots`** - `line 70-75`
- What: `roots` is documented as path overrides, but `sync_all` stores those values directly in `urls`. `write_manifest` puts `url` into the manifest and calls `json.dumps`, which cannot serialize `PosixPath`.
- Trigger: `sync_all(mirrors_dir, roots={"solodit_content": Path("/tmp/mirror")})`.
- Impact: `TypeError` after all syncs; manifest is never written; offline batch run crashes.
- Fix: normalize URLs to strings in `write_manifest` (or in `sync_all`): `"url": str(url)`.

**[HIGH] Empty `urls` falls back to defaults, breaking offline runs** - `line 89`
- What: `urls = dict(urls or DEFAULT_MIRRORS)` treats `{}` as falsy and substitutes `DEFAULT_MIRRORS`. Combined with per-name `urls.update(roots)`, you cannot start from an empty URL set.
- Trigger: `sync_all(mirrors_dir, urls={}, roots={"local": Path("/tmp/mirror")})`.
- Impact: unexpected network fetch of `solodit_content`, violating the offline-batch contract.
- Fix: `urls = dict(DEFAULT_MIRRORS if urls is None else urls)`; use `if roots is not None: urls.update(roots)`.

**[MEDIUM] `load_remappings` crashes on malformed UTF-8 or TOML structure** - `line 148`, `line 153`, `line 158`
- What: `read_text(encoding="utf-8")` can raise `UnicodeDecodeError`, which is not caught. Line 158 assumes `profile` and `default` are dicts; malformed TOML like `profile = "x"` or `[profile] default = "x"` raises `AttributeError`.
- Trigger: mirror contains invalid UTF-8 in `remappings.txt`/`foundry.toml`, or a malformed `foundry.toml`.
- Impact: resume-side helper crashes instead of returning `()`.
- Fix: catch `UnicodeDecodeError` (or use `errors="replace"`), and validate `profile`/`default` with `isinstance(..., dict)` before `.get`.

**[MEDIUM] `resolve_contest_root` path traversal / glob injection** - `line 126`, `line 135`
- What: `dest.rglob(contest_id)` uses `contest_id` as a glob pattern. On Python <3.13, `..` components can escape `dest`; `*`, `?`, `[` can match unintended directories; absolute or malformed patterns raise unhandled exceptions.
- Trigger: `contest_id="../../etc"`, `contest_id="*"`, or `contest_id="/etc"`.
- Impact: information disclosure outside the mirror, wrong contest resolution, or crash.
- Fix: validate `contest_id` as a single safe path component (no separators, no `..`, no glob metachars, not absolute) and use exact name matching instead of `rglob` pattern matching.

**[MEDIUM] `resolve_contest_root` picks the wrong project root** - `line 132-138`
- What: The loop returns the first descendant of the first marker that has any match, without checking `is_file()` and without comparing across markers. A deep `foundry.toml` directory or file beats a shallow `hardhat.config.js`; a directory named `foundry.toml` is treated as a project file.
- Trigger: contest dir contains `sub/dir/foundry.toml` (or a directory named `foundry.toml`) and a shallow `hardhat.config.js`.
- Impact: returns the wrong project root, so the tier walks the wrong tree.
- Fix: collect all descendants for all markers, filter `p.is_file()`, then pick the minimum by `(len(p.parts), str(p))`; or first check direct project files across all matches before descending.

**[MEDIUM] No locking / atomic writes: concurrent sync and manifest races** - `line 30-46`, `line 74-75`, `line 94-106`
- What: `sync_all` and `write_manifest` have no locking. Concurrent runs can clone/fetch/reset the same `dest` simultaneously, corrupting the shallow repo or failing; concurrent manifest writes can interleave/truncate `manifest.json`.
- Trigger: two processes run `sync_all` on the same `mirrors_dir`.
- Impact: corrupted mirror, lost manifest, failed sync.
- Fix: acquire a lock (e.g., `fcntl.flock` on `mirrors_dir/.lock`) around per-mirror sync and manifest write; write manifest atomically via temp file + `os.replace`.

**[MEDIUM] `write_manifest` gives “missing” mirrors a non-null sha** - `line 65-69`
- What: The condition only skips disk `rev-parse` when status is `"error"`. A mirror name absent from `results` (status `"missing"`) but present on disk gets a non-null `sha`, contradicting the documented contract that missing/error mirrors keep an explicit null sha.
- Trigger: `write_manifest(mirrors_dir, urls, results={})` while `mirrors_dir/name/.git` exists.
- Impact: manifest reports `status: missing` with a sha, misleading consumers.
- Fix: skip disk lookup when `name not in results` or status in `("error", "missing")`; set `sha = None`.

**[LOW] `read_manifest` unhandled `UnicodeDecodeError`** - `line 82`
- What: `p.read_text(encoding="utf-8")` can raise `UnicodeDecodeError` for corrupted manifest; only `OSError` and `JSONDecodeError` are caught.
- Trigger: `manifest.json` contains invalid UTF-8.
- Impact: crash instead of returning `{}`.
- Fix: add `UnicodeDecodeError` to the except tuple.

**[LOW] `default_runner` can hang indefinitely** - `line 25-27`
- What: `subprocess.run` has no timeout and inherits stdin, so a hung network or credential prompt can block forever; `GIT_TERMINAL_PROMPT=0` is not set.
- Trigger: private URL, network stall, or git asking for credentials.
- Impact: resource exhaustion / stuck process.
- Fix: add `timeout=...`, catch `subprocess.TimeoutExpired`, set `stdin=subprocess.DEVNULL`, and pass `env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}`.

**[LOW] Successful sync can silently have a null rev** - `line 100-101`
- What: If `rev-parse` fails after a successful clone/update, `entry["rev"]` is `None` but status remains `"cloned"`/`"updated"`. The manifest then has a non-error status with null sha.
- Trigger: `git rev-parse HEAD` fails in the synced dir.
- Impact: manifest cannot be used to pin the synced revision; silent failure.
- Fix: set status to `"error"` (or include a `rev_error`) when `rev-parse` fails.

## Missing safeguards
- No validation of `name`, `url`, `ref`, or `contest_id` for path separators, absolute paths, leading `-`, glob metacharacters, or empty/null values.
- No timeout or credential-prompt suppression in `default_runner`; `subprocess.run` exceptions (`FileNotFoundError` when git is missing, `PermissionError`, `TimeoutExpired`) are not converted into per-mirror errors.
- No locking or atomic write for mirror sync and `manifest.json`.
- `resolve_contest_root` does not filter `descendants` with `is_file()`, so directories named like project files are treated as projects.
- `write_manifest` does not include error details, so failed sync stderr is only in the returned `results`, not the citable manifest.
- `read_manifest` silently swallows corruption; consider logging or surfacing a distinct error.
- Tests missing for: empty `urls`, `roots` with `Path` values, malformed `foundry.toml`, invalid UTF-8, concurrent `sync_all`, traversal names, `ref`/`url` starting with `-`, missing mirror with existing disk, and directory-named project markers.