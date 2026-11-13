# BUG review: crucible\tiers\bench.py

- source: `C:\Users\User\source\repos\Crucible\crucible\tiers\bench.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:34
- tokens: in 3038 / out 637
- est cost: $0.0004

---

## Verdict
This code is **not safe to ship** due to a critical logic error in `_primary()` that can cause a `TypeError` when `r["test"]` is missing or not a string. The single biggest risk is silent failure or crash during benchmark result processing.

## Bugs & vulnerabilities
**[CRITICAL] Null test key access in `_primary` function** - `line 27`
- What: The lambda `lambda r: r["tps"]` assumes `r["test"]` exists and is a string, but `r["test"]` can be missing or None, causing `r["test"].startswith(pref)` to raise `TypeError` or `AttributeError`.
- Trigger: When `parse_bench_table()` returns rows with missing or malformed `"test"` keys, or when `r["test"]` is `None`.
- Impact: Runtime crash during benchmark tier evaluation, breaking the entire CI/CD pipeline for performance checks.
- Fix: Add defensive checks in `_primary()` to validate `r["test"]` before calling `.startswith()` and handle missing keys gracefully.

**[HIGH] Unused variable `base_prim`** - `line 53`
- What: The variable `base_prim` is assigned but never used after assignment.
- Trigger: Any execution path through `measure_pair()`.
- Impact: Code bloat and potential confusion during maintenance.
- Fix: Remove unused variable `base_prim`.

**[MEDIUM] Potential division by zero in delta calculation** - `line 51`
- What: If `b` is zero (i.e., base TPS is 0), the expression `(r["tps"] - b) / b` will raise `ZeroDivisionError`.
- Trigger: When base benchmark produces 0 TPS for a test case.
- Impact: Crash during benchmark result processing.
- Fix: Add a check for `b == 0` before division and handle appropriately (e.g., skip or set delta to `None`).

**[LOW] Missing input validation for `reps`, `threads`, `timeout`** - `line 31`
- What: No validation of `reps`, `threads`, or `timeout` parameters in `measure_pair()`.
- Trigger: Invalid values passed to `measure_pair()` (e.g., negative `reps`).
- Impact: Unpredictable behavior or crashes in underlying `harness.run_bench()` call.
- Fix: Validate inputs with appropriate bounds checks and raise `ValueError` for invalid values.

## Missing safeguards
- Input validation for `reps`, `threads`, `timeout` parameters in `measure_pair()`
- Defensive checks in `_primary()` to ensure `r["test"]` exists and is a string before calling `.startswith()`
- Handling of zero TPS values in delta calculation to prevent `ZeroDivisionError`
- Unit tests for edge cases like missing keys, malformed rows, and zero TPS values
- Error handling for `harness.run_bench()` failures beyond the current `RuntimeError` (e.g., timeout, permission denied)