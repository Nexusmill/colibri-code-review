# BUG review: crucible\types.py

- source: `C:\Users\User\source\repos\Crucible\crucible\types.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:35
- tokens: in 1460 / out 723
- est cost: $0.0003

---

## Verdict
This is **not safe to ship**. The single biggest risk is the **module name `types.py` shadowing Python's standard library `types` module**, which will cause runtime import errors and break dependent code.

## Bugs & vulnerabilities
**[CRITICAL] Module name shadows standard library `types`** - `line 1`
- What: The filename `types.py` shadows the built-in Python `types` module, causing import conflicts and runtime errors when other modules try to import `types`.
- Trigger: Any import of `types` in the same package or environment.
- Impact: Import errors, broken dependencies, and silent failures in downstream code.
- Fix: Rename the file to `data_types.py` or `crucible_types.py`.

**[HIGH] Missing input validation for `score` in `Hotspot`** - `line 18`
- What: The `score` field in `Hotspot` is a `float` but not validated for non-finite values (e.g., `inf`, `nan`).
- Trigger: Construction of `Hotspot` with `score=float('inf')` or `float('nan')`.
- Impact: Invalid or unstable sorting, incorrect ranking, and potential downstream failures.
- Fix: Add validation in `__post_init__` to reject non-finite floats.

**[HIGH] Missing input validation for `value` in `BenchResult`** - `line 56`
- What: The `value` field in `BenchResult` is a `float` but not validated for non-finite values.
- Trigger: Construction of `BenchResult` with `value=float('inf')` or `float('nan')`.
- Impact: Invalid benchmarking data, incorrect comparisons, and downstream errors.
- Fix: Add validation in `__post_init__` to reject non-finite floats.

**[MEDIUM] Missing validation for `n` in `RewriteCandidate`** - `line 29`
- What: The `n` field in `RewriteCandidate` is an `int` but not validated for negative or zero values.
- Trigger: Construction of `RewriteCandidate` with `n <= 0`.
- Impact: Invalid candidate numbering, incorrect join keys, and potential logic errors in downstream systems.
- Fix: Add validation in `__post_init__` to require `n > 0`.

**[LOW] Unhandled `None` in `delta_vs_base` of `BenchResult`** - `line 57`
- What: `delta_vs_base` is typed as `float | None` but no handling is enforced for `None` in usage contexts.
- Trigger: Any code that assumes `delta_vs_base` is always a `float`.
- Impact: Potential `TypeError` if `None` is used in arithmetic or comparison.
- Fix: Add explicit handling or validation in downstream consumers.

## Missing safeguards
- No validation for non-finite floats (`inf`, `nan`) in `score` (Hotspot), `value` (BenchResult).
- No validation for `n` (RewriteCandidate) to ensure it's positive.
- No `__post_init__` methods to enforce invariants on fields.
- No tests for invalid inputs (e.g., `float('inf')`, `float('nan')`, negative `n`).
- No explicit handling or tests for `None` in `delta_vs_base` or `solver_time_s`.