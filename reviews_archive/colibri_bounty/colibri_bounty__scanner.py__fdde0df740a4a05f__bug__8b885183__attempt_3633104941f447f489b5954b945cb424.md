# BUG review: colibri_bounty\scanner.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\scanner.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:39
- tokens: in 1297 / out 4916
- est cost: $0.0022

---

## Verdict

Nothing here is exploitable on its own, but the module's one explicit guarantee — that `status` reliably separates a skipped tier from a measured zero — is broken by design: status is mutable instance state written *before* the work happens. The oracle's self-proof can also silently pass while `path` plumbing is dead, because `from_judged` swallows a missing attribute. Fix those two before relying on this harness for scoring.

## Bugs & vulnerabilities

**[HIGH] `status` is written before the work, so failures and concurrent scans report the wrong disposition** — `line 53`, `line 67`
- What: Both `scan()` implementations assign `self.status` as their *first* statement, then do the real work (`return []` / the list comprehension over `valid_findings`). `status` is per-instance mutable state, not part of the return value.
- Trigger: (a) `valid_findings(self.truth)` or `from_judged` raises — the exception propagates as documented, but `self.status` is already left at `"ok"` from line 67, so any caller that catches the exception and then reads `scanner.status` records a failed scan as a clean success. (b) Two threads share one `OracleScanner`/`StubScanner` instance (the dataclass is trivially shareable and the harness caches scanners per contest) and call `scan()` concurrently: whichever write lands last wins, and a `"degraded"` result can be reported as `"ok"`.
- Impact: Exactly the failure the module claims to prevent — a skipped/degraded/failed tier is recorded as a measured zero, silently corrupting precision/recall aggregation downstream.
- Fix: Make the disposition part of the call result, not the scanner: `@dataclass class ScanResult: findings: list[ScanFinding]; status: str` and `def scan(...) -> ScanResult`, setting status only after the work completes. If the instance attribute must stay for compatibility, at minimum set a sentinel (`"running"`) first and only write the terminal value after the list is fully materialized — and document the scanners as not thread-safe.

**[MEDIUM] `from_judged` silently discards `location` via `getattr` default** — `line 40`
- What: `path=getattr(f, "location", "") or ""` returns `""` whenever `JudgedFinding` has no `location` attribute, has it under a different name, or the attribute is `None`. The docstring at lines 36-38 explicitly warns that "every new `ScanFinding` field must round-trip HERE or the 1.0 proof stops exercising it" — but the code makes that exact failure invisible.
- Trigger: `JudgedFinding` renames/removes `location`, or a new field is added to `ScanFinding` and `from_judged` isn't updated. `test_replay_runner` still passes precision=recall=1.0 because both sides of the oracle comparison are empty on `path`.
- Impact: The harness self-proof certifies a `path` pipeline that does not exist; real scanners emitting paths then diverge from the oracle in a way the test cannot detect.
- Fix: Reference the attribute directly so a rename is a hard error: `path=f.location or ""` (declare `location: str = ""` on `JudgedFinding` if it isn't there), or assert on the attribute set at import time. If you keep `getattr`, assert `hasattr(f, "location")` and raise instead of defaulting.

**[MEDIUM] `status` defaults to `"ok"` on a scanner that has never scanned** — `line 50`, `line 64`
- What: The module header (lines 11-14) states `status` "separates a skipped tier from a measured zero." A freshly constructed scanner, and any scanner whose `scan()` raised before line 53/67 executed, reports `"ok"` — indistinguishable from a completed successful scan.
- Trigger: A tier that is never run, or a scanner constructed and inspected before use; also the pre-assignment window if `scan()` raises early.
- Impact: Consumers cannot tell "measured, clean" from "never measured," defeating the stated contract and skewing aggregate scoring.
- Fix: Default to a non-terminal value (`status: str = "uninitialized"` or `None`) and require `scan()` to transition it to a terminal state.

**[LOW] `path` is copied verbatim from external ground truth with no validation** — `line 40`
- What: `JudgedFinding.location` (paid, externally sourced contest data) flows unmodified into `ScanFinding.path`, which is annotated `str` but never normalized, type-checked, or bounds-checked.
- Trigger: A `location` such as `"../../etc/passwd"`, an absolute path, or a non-`str` value (tuple/list) in the truth data.
- Impact: If any downstream consumer resolves `path` relative to `code_dir` to read/display a source snippet, this is a path-traversal sink; a non-string value silently violates the declared type.
- Fix: Validate at the boundary: reject non-`str`, reject absolute paths, normalize and confirm the resolved path stays under `code_dir` (`Path(code_dir, p).resolve().is_relative_to(code_dir.resolve())`) before it is used to open anything.

## Missing safeguards

- `OracleScanner.scan` (`line 66`) ignores `code_dir` entirely and returns the truth regardless of what directory it is handed. The oracle therefore cannot detect a `code_dir` plumbing bug — add a harness assertion that the resolved directory passed to `scan()` is the one under test.
- No validation that `f.title` / `f.severity` are non-empty strings before constructing `ScanFinding` (`line 39`); a `None` title produces a `ScanFinding` that violates its own annotations, and the failure surfaces far from the cause.
- No constraint on the `status` vocabulary — `"ok"`, `"floor"`, `"skipped"`, `"degraded"` are documented in prose only. An enum or a `__post_init__` check would stop typos from becoming silent mis-scoring.
- No test that asserts a *raising* scanner leaves a non-`ok` status, and no test for concurrent `scan()` on a shared instance. Both are the exact paths where the current design breaks.
- `valid_findings(self.truth)` (`line 68`) is consumed without any check that it returns an iterable of `JudgedFinding`; a generator that yields `None` fails inside `from_judged` with an opaque `AttributeError`.