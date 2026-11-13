# BUG review: colibri_bounty\priors.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\priors.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:38
- tokens: in 5360 / out 14270
- est cost: $0.0091

---

## Verdict
Not safe to ship as-is. The module has exactly one data dependency (`priors.json`) and loads it with **zero** error handling or shape validation, so a missing/corrupt/oddly-shaped registry turns a documented fail-soft audit step into a hard crash or an `AttributeError` deep in rendering. Biggest risk: the unguarded `load()` (line 46), which every public function funnels through; runner-up is the non-deterministic keyword walk, which silently classifies the same tree differently on different machines.

## Bugs & vulnerabilities

**[HIGH] `load()` is unguarded and unvalidated — every entry point hard-crashes on a bad registry** — `line 46`
- What: `json.loads(Path(path).read_text(encoding="utf-8"))` has no `try/except` and no check that the parsed value is a `dict`. `FileNotFoundError`, `IsADirectoryError`, `PermissionError` (all `OSError`) and `json.JSONDecodeError` propagate straight out of `load()` and therefore out of `classify_scores`/`classify_result`/`classify_protocol`/`render_prompt`/`render_prompt_hybrid`/`render_invariant_seeds`.
- Trigger: `priors.json` absent from the package/checkout (it is a loose file at `parent.parent`, not packaged data), empty/truncated file, trailing comma, or `path` pointing at a directory.
- Impact: the S3/S2 audit step raises instead of degrading. `render_invariant_seeds`' stated contract ("empty stays empty so fail-soft tiers are unchanged") is violated, and any caller that doesn't wrap this loses the whole audit rather than running unsteered.
- Fix: 
```python
try:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as e:
    log.warning("priors unavailable (%s): %s", path, e)
    return {"protocol_types": {}, "classes": {}}
if not isinstance(data, dict):
    return {"protocol_types": {}, "classes": {}}
```

**[MEDIUM] Registry shape is trusted everywhere — `null`/wrong-typed fields raise or silently misbehave** — `line 60, 63, 65, 139-140`
- What: `data.get("protocol_types", {})` returns `None` when the JSON contains `"protocol_types": null`, then `.items()` raises `AttributeError`. `_classes_for` does `...get(protocol_type, {}).get("classes", [])`: a non-dict entry raises, `"classes": null` returns `None` (so `for name in _classes_for(...)` at line 195 raises `TypeError`), and `"classes": "foo"` iterates characters. `_keywords_for` does `tuple(kw.lower() for kw in kws)` — a string `keywords` field yields single-character keywords, a non-string element raises.
- Trigger: any hand-edited or regenerated `priors.json` with a null or mistyped field.
- Impact: crash at render time, or silently absurd scores (every type scoring on letters of the alphabet).
- Fix: coerce at the boundary — `types = data.get("protocol_types") or {}` + `isinstance(types, dict)` check; in `_classes_for` return the value only `if isinstance(names, list)`; in `_keywords_for` accept only `list/tuple` of `str`.

**[MEDIUM] `skip_parts` is matched against the absolute path, so a parent dir named `lib`/`test`/`tests`/… silently zeroes the corpus** — `line 81`
- What: `any(part.lower() in skip_parts for part in f.parts)` inspects *every* component of the absolute path, including ancestors above `code_dir`. The comment only reasons about a directory named `test_*` inside the tree.
- Trigger: `classify_scores("/home/ci/tests/protocol")`, `/srv/lib/contest`, `/opt/scripts/audit/target`, any checkout under `node_modules`.
- Impact: every `.sol` is skipped, all scores are 0, `classify_result` returns `best: ""`, and a perfectly classifiable protocol is steered with the UNCLASSIFIED sentinel — a silent false negative.
- Fix: scope to the tree — `rel = f.relative_to(src); if any(p.lower() in skip_parts for p in rel.parts): continue`.

**[MEDIUM] Non-deterministic file ordering makes scores and classification machine-dependent** — `line 78-88`
- What: `src.rglob("*.sol")` yields in `os.scandir` order (unsorted), while `if len(text) > 200_000: break` stops accumulating once the budget is blown. *Which* files make it into the corpus therefore depends on filesystem enumeration order. Related: `text += ...` concatenates file bodies with no separator, so a token split across two files can fabricate or destroy a `\b`-delimited hit.
- Trigger: any real contest whose `.sol` bodies exceed ~200 KB (≈50 files × 4 KB) — the normal case.
- Impact: the same source tree classifies as a different protocol type and receives a different priors block on different machines/runs. For a module whose stated purpose is "clean measurement requires fresh contests", this silently corrupts the measurement record.
- Fix: `for f in sorted(src.rglob(pat)):` and accumulate with `"\n"` separators; make the cap deterministic.

**[MEDIUM] `classify_hybrid` only ever considers the single runner-up** — `line 133`
- What: only `ranked[1]` is checked, so a third (or fourth) near-tied type is dropped, contradicting the docstring "best plus every runner-up within the margin".
- Trigger: scores `{"vault-yield": 12, "lending": 10, "router-dex": 9}` with `HYBRID_MARGIN=3` → returns `["vault-yield", "lending"]`, silently omitting `router-dex`.
- Impact: a genuinely tri-hybrid protocol is steered with only part of its taxonomy — a silent under-steer with no disclosure.
- Fix: iterate the ranking: `for name, score in ranked[1:]: if best_score - score <= margin: types.append(name) else: break`.

**[LOW] `render_invariant_seeds` silently drops registry-listed-but-undefined classes** — `line 223-224`
- What: `if not c: continue` discards the class, while `render_prompt` emits the explicit `[unresolved prior: …]` disclosure (line 175). The docstring claims "same order and skip rules as render_prompt", and T6's stated rule is that such a class is "DISCLOSED, never silently dropped".
- Trigger: a `protocol_types[].classes` entry with no matching key in `classes`.
- Impact: the S2 hypotheses and the S3 block disagree about the same protocol, and the missing prior is invisible in the S2 record.
- Fix: append an explicit unresolved line instead of `continue`.

**[LOW] Cache keyed on the raw `path` object, never invalidated, mutated without a lock** — `line 45-49`
- What: `path != DEFAULT_PATH` means a `str` path (or any non-default `Path`) re-reads and re-parses the JSON on every call and is never cached; the `_CACHE` entry for `DEFAULT_PATH` is never refreshed if the file changes in-process; two threads can race the check-then-set.
- Trigger: callers passing `str(DEFAULT_PATH)`, hot loops, or a build step that regenerates `priors.json` in the same process.
- Impact: wasted I/O at best, a stale taxonomy steered into the audit at worst; benign data race otherwise.
- Fix: key a module-level dict on `Path(path).resolve()` behind a `threading.Lock`, or drop the cache.

**[LOW] Unreadable files are swallowed with no signal, and whole files are read before slicing** — `line 84-86`
- What: `except OSError: continue` hides permission/encoding failures; `f.read_text(...)[:4000]` reads the *entire* file into memory before discarding all but the first 4000 chars.
- Trigger: a permission-denied file, or a huge generated `.sol`.
- Impact: a tree where nothing is readable scores 0 and is indistinguishable from a genuinely empty tree (silent failure); memory/CPU spike on oversized files.
- Fix: `with f.open(encoding="utf-8", errors="replace") as fh: chunk = fh.read(4000)` and count/log skipped files.

**[LOW] Registry strings are interpolated verbatim into the LLM prompt** — `line 147-151, 168-169, 191-192`
- What: `check`, `source`, `sample`, class names and type names are concatenated into markdown with no escaping or length cap.
- Trigger: a registry field containing `\n`, `##`, or instruction text (e.g. produced by whoever regenerates `priors.json`).
- Impact: the bullet structure breaks and arbitrary content is injected into the top-of-prompt S3 steer — prompt injection against the auditor.
- Fix: normalize every interpolated field (`" ".join(str(v).split())`) and truncate to a sane length.

**[LOW] Empty or non-string keywords produce degenerate scores** — `line 93` (built at `line 65`)
- What: `r"\b%s\b" % _re.escape("")` is `\b\b`, which matches every word boundary in the corpus.
- Trigger: `"keywords": [""]` or a punctuation-only keyword.
- Impact: one malformed entry dominates the ranking and mis-classifies every tree.
- Fix: filter to `k for k in kws if isinstance(k, str) and k.strip()`.

## Missing safeguards
- No validation that loaded JSON is an object, that `protocol_types`/`classes` are dicts, that each type entry is a dict, or that each `classes[name]` is a dict before `_class_line` calls `.get` on it (line 147).
- No test for the failure paths that matter: missing `priors.json`, malformed JSON, `"classes": null`, `"protocol_types": null`, `keywords` as a string, an empty keyword, a class defined but not listed (and vice versa).
- `classify_result` reports a non-empty `runner_up`/`runner_score` even when `best` is `""` (lines 108-113) — callers reading `runner_up` without first checking `best` get a misleading "second place" for an unclassified tree.
- No logging or counter for skipped/unreadable files (lines 81, 85-86) — an all-skipped tree is indistinguishable from an empty one, and both render the UNCLASSIFIED sentinel.
- No guard on individual file size before `read_text` (line 84); no cap on `classes` count or on prompt-block length.
- No sorting of `rglob` results (line 78) — scores are not reproducible across filesystems once the 200 KB cap engages.
- No locking around the `_CACHE` global (line 21/45-49) despite the module being callable from a parallel audit pipeline.
- No sanitization/escaping of registry-provided text before it is embedded in the prompt (lines 147-151, 168-169, 191-192).