# BUG review: colibri_bounty\p2_poc.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\p2_poc.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:36
- tokens: in 5986 / out 16615
- est cost: $0.0106

---

## Verdict
Not safe to ship as-is. The executor runs **untrusted candidate Solidity inside the untrusted target repo** with no ffi/fs hardening, and its one write target (`test/PocSuite.t.sol`) is a fixed path that follows symlinks and is never restored — the biggest risk is host-level code execution / arbitrary file overwrite driven by attacker-controlled PoC or repo content, not a wrong verdict.

## Bugs & vulnerabilities
Worst first:

**[HIGH] Untrusted PoC runs under `forge test` with no `--no-ffi` / fs sandbox** - `line 114`
- What: `run_poc_tests` shells out to `forge test ... --json` with no `--no-ffi`, no fs-permission override, and no sandbox. The test source is generated from candidate-supplied PoC bodies and compiled/executed in the target project.
- Trigger: The (untrusted) target repo's `foundry.toml` sets `ffi = true` (or permissive `fs_permissions`); the candidate PoC calls `vm.ffi([...])` / `vm.writeFile(...)`.
- Impact: Arbitrary host command execution / file write as the pipeline user — full RCE in the grading environment.
- Fix: Always pass `--no-ffi`, and run the executor in a container/namespace with a read-only mount of the repo; reject or neutralize `ffi`/`fs_permissions` in the target config before running.

**[HIGH] `write_poc_test` follows symlinks and clobbers a pre-existing file** - `lines 60-63`
- What: `out = test_dir / POC_FILE` then `out.write_text(...)` writes through an existing symlink and unconditionally overwrites any real file at that path; it is never backed up or removed.
- Trigger: The untrusted target repo ships `test/PocSuite.t.sol` as a symlink (e.g. to `../foundry.toml`, `~/.bashrc`, another repo file) or as a real file.
- Impact: Arbitrary file overwrite with attacker-influenced content, plus destruction of the target's own file. Classic TOCTOU/ symlink write primitive.
- Fix: `if out.is_symlink(): out.unlink()` (or open with `os.open(..., O_CREAT|O_EXCL|O_NOFOLLOW)`), write to a unique temp file in a controlled dir, and delete it after the run; refuse to write if the path exists and is not the pipeline's own file.

**[MEDIUM] Fail-soft contract is violated — exceptions escape `run_poc_tests`** - `lines 128-129` (and `86-88`)
- What: Only the `run(...)` call is inside the `try`. `proc.stdout`/`proc.stderr` are read at `128` outside it, so a custom `runner` returning a non-`CompletedProcess` (tuple, dict, `None`) raises `AttributeError`. Separately, `parse_forge_json` does `tests = suite.get("test_results") or {}` and then `tests.items()` (`86-88`) without an `isinstance(dict)` check, so a malformed-but-valid-JSON `test_results` that is a non-empty list/str/int raises `AttributeError`.
- Trigger: Injecting a test-double runner (the whole point of the `runner=None` parameter), or any forge JSON whose `test_results` isn't an object.
- Impact: The documented "never raises" tier contract is broken; one bad candidate crashes the batch instead of yielding INCONCLUSIVE.
- Fix: Wrap the entire body (including stdout parsing) in the `try/except Exception`; guard `if not isinstance(tests, dict): tests = {}`.

**[MEDIUM] Suite matching is a substring test — foreign suites enter the PoC roster** - `line 84`
- What: `if POC_CONTRACT not in str(suite_key) and POC_FILE not in str(suite_key): continue` includes *any* suite key containing `PocSuite` (e.g. `test/MyPocSuite.t.sol:MyPocSuiteHelper`, `PocSuiteHelper`).
- Trigger: A target/leftover suite whose name merely contains `PocSuite` and has a test named `testPoc{i}` (passing → REFUTED, or failing with a `POC-{i}` string → CONFIRMED). It also inflates `passed`/`failed`, flipping `ran` to True.
- Impact: Verdicts can be produced from another suite's evidence — i.e. evidence *against* a candidate (REFUTED) or a false CONFIRM — defeating the "positive per-name proof" invariant.
- Fix: Match on the exact contract name / exact file suffix, e.g. `suite_key.endswith(f":{POC_CONTRACT}") or suite_key.endswith(POC_FILE)`, not `in`.

**[MEDIUM] `adjudicate_poc` KeyErrors on text-path failure records** - `line 163`
- What: `by_name = {f["test"]: ... for f in failures}` assumes every failure dict has a `"test"` key. The text path (`p2_inv.parse_forge_results`) is explicitly accepted but its shape is not validated.
- Trigger: Any failure entry lacking `"test"` (or a non-dict entry).
- Impact: `KeyError` propagates out of `run_poc_candidate`, aborting the whole `run_poc_candidates` loop — later candidates never run, violating the stated per-candidate isolation.
- Fix: `by_name = {f["test"]: f.get("reason") or "" for f in failures if isinstance(f, dict) and "test" in f}`.

**[LOW] `_marker_hit` has no left boundary** - `line 54`
- What: `re.escape(marker) + r"(?!\d)"` prevents `POC-1` matching inside `POC-10`, but still matches inside larger tokens such as `XPOC-1` or `POC-1x`.
- Trigger: A reason string containing a marker not delimited on the left/right.
- Impact: Only reachable within a single candidate's own test reason, so not cross-candidate exploitable given the numeric scheme, but the "identity" claim is overstated.
- Fix: Anchor with boundaries, e.g. `(?<![0-9A-Za-z-])` + escaped marker + `(?!\d)`.

**[LOW] Shared fixed filename: no cleanup, no locking** - `lines 260, 272`
- What: Every candidate rewrites the same `test/PocSuite.t.sol`; the last one is left on disk and there is no lock.
- Trigger: Concurrent `run_poc_candidates`/`run_poc_candidate` calls against the same `project_root` (threads/processes), or reuse of the project for other tiers.
- Impact: File clobbering → mismatched test/verdict; leftover file pollutes later compiles.
- Fix: Serialize with a file lock keyed on the project root, and remove the generated file in a `finally`.

**[LOW] Dead / redundant code** - `lines 23, 210`
- What: `from . import p2_inv` is unused (pyflakes confirms); `poc_source_gaps` re-imports `re as _re` while `re` is already module-level.
- Impact: Noise, and the unused `p2_inv` import masks the fact that the text-path contract is unvalidated.
- Fix: Drop the import; use the module-level `re`.

**[LOW] PASS-roster regex silently drops modern/colored output** - `line 38`
- What: `_PASS_LINE` requires exactly `[PASS] name() (gas: N)` at line start/end.
- Trigger: Forge emits ANSI color codes (no `--color never`) or extra trailing text.
- Impact: `passed_names` stays empty, so REFUTED is never produced (fail-safe, but silently loses all refutations).
- Fix: Strip ANSI / pass `--color never`, and relax the regex.

## Missing safeguards
- No `--no-ffi` and no filesystem sandbox around `forge test`; no rejection of `ffi`/`fs_permissions` in the target's `foundry.toml`.
- No symlink/existing-file check before `write_text`; no backup/restore or `finally` cleanup of `PocSuite.t.sol`.
- No `isinstance`/shape validation of forge JSON (`test_results` must be a dict) or of `p2_inv` failure records.
- No wrapping of the post-`run` body in the fail-soft `except`, despite the docstring's "never raises".
- No exact-match (vs substring) suite filtering, so unrelated suites can enter the roster/denominator.
- No validation of `idxs`/`sources` keys (mixed types make `sorted()` raise; negative/None idx produce odd names/markers).
- No timeout/limit distinct from the hard-coded 600s lambda, and no test exercising a custom runner returning a non-`CompletedProcess` or malformed JSON.
- No concurrency guard for the single shared output filename.