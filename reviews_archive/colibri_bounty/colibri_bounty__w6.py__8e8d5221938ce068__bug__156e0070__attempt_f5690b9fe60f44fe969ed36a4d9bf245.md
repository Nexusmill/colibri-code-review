# BUG review: colibri_bounty\w6.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\w6.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:41
- tokens: in 5329 / out 10929
- est cost: $0.0071

---

## Verdict
Not safe to ship as-is: the module's central safety guarantee (a score is only valid with a *measured* pristine control arm) can be satisfied vacuously, and the "sealed" blinding key is a plaintext, default-permission sibling file that the auditing session can simply read. Either one silently defeats the blinding the whole protocol exists to provide.

## Bugs & vulnerabilities

**[HIGH] Control-arm gate is vacuously true when the key has no pristine entry** - `line 190-194`, `line 222`
- What: `controls = [... if k["kind"] == "pristine"]` and `controls_measured = all(c in dumps for c in controls)`. When `controls` is empty, `all(...)` returns `True`, so `report["score_valid"]` can be `True`, `pristine_false_positives` stays empty, and the `if not controls_measured:` block that sets `control_arm="unmeasured"` never runs. The "exactly one pristine" invariant is enforced only at *build* time (line 132); `eval_findings` never re-checks it.
- Trigger: any key on disk without a pristine entry — corrupted/edited key, a key produced by a different tool/version, or any caller that reaches `eval_findings` without `build_pool`.
- Impact: the single most important safety property — "detection without a clean control arm is not a score" — is silently bypassed; a pool with no control reads as a *valid* score with **zero** false positives (the exact false-positive arm the protocol says must be measured).
- Fix: before scoring, `if len(controls) != 1: report["score_valid"] = False; report["control_arm"] = "invalid"; ` and void `detected` on that condition too.

**[HIGH] "Sealed" key is a plaintext sibling file with default permissions** - `line 120`, `line 165`
- What: `key_path` writes `<pool>.key.json` via `write_text` with no `chmod`/restricted mode; it contains `seed` and the full `id -> {kind, class}` map. The docstring claims the audit path "cannot reach the key," but the key sits in the pool's *parent* directory, which any session able to list/read the pool directory can also list/read.
- Trigger: the auditing session does `ls <parent>` / `cat <pool>.key.json`.
- Impact: total de-blinding — the auditor learns which tree is the control and which class each mutant is, defeating the structural blinding. This leak is *not* among the disclosed residuals (cross-tree hashing/diffing).
- Fix: write the key `0o600` (`os.chmod`), keep it out of the auditor's filesystem entirely, or don't persist the seed/kind mapping in plaintext at all (hold it in the injector process). Document that filesystem-level secrecy is required, since it is not structural.

**[MEDIUM] `eval_findings` crashes on malformed dump entries** - `line 170-174`, `line 200`
- What: `_finding(d)` calls `d.get(...)`, assuming every element is a dict. A dump list containing a string, `null` (JSON), or nested value raises `AttributeError` (or silently stringifies a dict/list into `title`).
- Trigger: any dump not matching the assumed `{"title","severity","detail","path"}` shape.
- Impact: the whole post-hoc eval aborts with an unhandled exception; all results lost. No input validation on untrusted dump content.
- Fix: validate `isinstance(d, dict)` and skip/report malformed entries (record them in a `malformed` bucket) instead of raising.

**[MEDIUM] `eval_findings` trusts the sealed key and crashes on any deviation** - `line 187`, `line 190`, `line 206`
- What: `key["trees"]` (KeyError if absent), `kind["class"]` and `MUTATIONS[kind["class"]]` (KeyError for an unknown/missing class) are all unguarded. `json.loads` on a missing/partial file raises `FileNotFoundError`/`JSONDecodeError`.
- Trigger: truncated key write, edited key, or a class not in `MUTATIONS`.
- Impact: unhandled exception aborts scoring; combined with Finding 1 it also means the validity invariant is only as good as the file's contents.
- Fix: validate the key schema up front (presence of `trees`, each entry has a known `kind` and, for mutants, a known `class`); fail closed with a clear error and `score_valid=False`.

**[MEDIUM] `build_pool` leaves partial/orphan/stale trees; key written non-atomically last** - `line 148-166`
- What: `out.mkdir(parents=True, exist_ok=True)` reuses an existing directory. On a mid-build failure (missing anchor) only the *current* tree is `rmtree`'d — previously created trees remain and the key is never written. Rebuilding into the same `out` leaves old trees (different opaque ids) that are absent from the new key but still present in the pool directory. The key write is a non-atomic `write_text` performed last.
- Trigger: `build_pool` into a non-empty `out`, or any anchor-missing failure partway through.
- Impact: the audit directory contains trees the key doesn't know about (an orphan-tree signal an auditor can exploit, and stale mutants), or a pool with no key at all after a crash; a concurrent reader can see a partial key.
- Fix: build into a temp directory and atomically `rename` into place; refuse a non-empty `out`; write the key to `*.tmp` then `os.replace`; clean up the whole tree on any failure.

**[MEDIUM] `apply_mutation` raises instead of returning False on unreadable/non-UTF-8 anchors** - `line 108`
- What: the docstring promises "False when the anchor text is absent," but `read_text(encoding="utf-8")` propagates `UnicodeDecodeError`/`PermissionError`/`OSError`. `build_pool` only handles the `False` return.
- Trigger: an anchor file that is binary or non-UTF-8, or unreadable.
- Impact: unhandled exception aborts the build (and, per the previous finding, leaves a partial pool).
- Fix: wrap the read in `try/except (OSError, UnicodeDecodeError)` and return False (or a distinct sentinel).

**[LOW] `out` inside `src` triggers runaway recursive copy** - `line 148-151`
- What: `out.mkdir(...)` runs *before* the copy loop, so if `out` is `src` or a subdirectory of `src`, `copytree(src, out/tid)` copies the pool directory (including the tree currently being written) into itself.
- Trigger: `build_pool(src, src / "pool")`.
- Impact: unbounded recursion / disk exhaustion / `RecursionError`.
- Fix: resolve both paths and reject `out == src` or `out.is_relative_to(src)`.

**[LOW] `key_path` mangles root/empty/trailing-backslash paths** - `line 120`
- What: `str(pool).rstrip("/\\")` strips *all* trailing separators. `Path("/")` → `""` → key becomes `.key.json` in the CWD; a POSIX directory name ending in a backslash is also stripped, relocating the key.
- Fix: `pool.parent / (pool.name + ".key.json")` (Path already normalizes separators).

**[LOW] Opaque ids are drawn with replacement and never deduplicated** - `line 96-98`
- What: 48-bit ids with no uniqueness check; duplicates collide into the same `out/tid`.
- Impact: extremely unlikely for small pools, but a collision makes `copytree` raise `FileExistsError` or silently overwrites a key entry.
- Fix: draw into a `set` and loop until `len(set) == n`, or assert uniqueness.

**[LOW] No guard that the replacement actually changes content** - `line 111`
- What: if a spec had `find == repl`, `apply_mutation` returns `True` while producing a tree byte-identical to the pristine control, silently breaking the "pairwise content-distinct by construction" claim (and re-introducing the 20261022 de-anonymization class).
- Fix: after the replace, assert the file content changed (or that `spec["repl"] != spec["find"]`).

**[LOW] `score_valid=False` while `detected` remains `True` for missing mutant dumps** - `line 193-194`, `line 220-221`
- What: only a missing *control* voids the flags; a missing *mutant* dump leaves `detected=True` with `score_valid=False`. A consumer reading `per_class[*].detected` sees a "score" the function itself labels invalid.
- Fix: either void detections whenever `score_valid` is False, or attach a per-entry validity flag and document the contract.

## Missing safeguards
- No validation that `dumps` keys exactly cover the pool ids; extra/unknown dump keys are silently ignored and a dump filed under the wrong id is misattributed.
- No schema/type validation of dump entries (see MEDIUM above) — the S3 agent shape is trusted verbatim.
- No re-validation at eval time of the build-time invariants (`exactly one pristine`, every class present); the sealed key is trusted blindly.
- No atomicity or locking around the key file (write or read) — a concurrent eval can read a partial key.
- No `chmod`/permission hardening on the key, and no disclosure that blinding depends on the auditor not reading the sibling file.
- No check that `src` exists / is a directory, and no protection against `out` being `src` or nested in it.
- No tests for: empty/zero-control keys, malformed dumps, non-UTF-8 anchor files, rebuild into a dirty `out`, and the `score_valid`/`detected` consistency contract.
- `matched[0].truth_title` / `.method` (`line 216-218`) assume `match_findings_v3` returns objects with those attributes; if it ever returns tuples/records the eval breaks — worth a defensive assertion or a documented contract.