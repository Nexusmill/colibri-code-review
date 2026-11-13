# BUG review: colibri_bounty\metrics.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\metrics.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-26 22:47
- tokens: in 2614 / out 720
- est cost: $0.0004

---

## Verdict
This code is **not safe to ship** due to a critical logic error in `score()` that causes incorrect `dup_acc` calculation when `n_scan == 0`. The single biggest risk is that duplicate accuracy metrics are computed incorrectly under edge cases, potentially leading to misleading performance assessments.

## Bugs & vulnerabilities
**[CRITICAL] Incorrect duplicate accuracy calculation when scanner has zero findings** - `line 34`
- What: The formula `dup_acc = (1.0 - (dup_claims / n_scan)) if n_scan else 1.0` is mathematically incorrect when `n_scan == 0`. It should be `1.0` regardless of `dup_claims` since there are no scanner findings to evaluate for duplication.
- Trigger: When `scan` is empty (`n_scan == 0`) and `dup_claims` is non-zero, the current logic computes a nonsensical value.
- Impact: Misleading duplicate accuracy metric that could be interpreted as a false positive or negative depending on the value of `dup_claims`.
- Fix: Change line 34 to `dup_acc = 1.0` unconditionally when `n_scan == 0`.

**[HIGH] Potential division by zero in severity accuracy calculation** - `line 48`
- What: In `score()`, `severity_acc` is calculated as `_r(sev_ok / matched)` without checking if `matched` is zero before the division.
- Trigger: When `matches` is empty (`matched == 0`) but `sev_ok` is also zero, this is safe; however, if `sev_ok` is non-zero and `matched` is zero, it's a logic error.
- Impact: Division by zero or incorrect metric if `sev_ok` is nonzero while `matched` is zero.
- Fix: Add explicit check to ensure `matched > 0` before computing `severity_acc`.

**[MEDIUM] Inconsistent handling of undefined ratios** - `line 36-41`
- What: The `undefined` list is populated based on zero denominators, but it's not validated that these are actually meaningful conditions for the ratio.
- Trigger: If `n_scan == 0`, `n_truth == 0`, or `matched == 0`, the corresponding ratios are marked as undefined.
- Impact: May lead to confusion or incorrect interpretation of results if the user doesn't understand why certain metrics are undefined.
- Fix: Add documentation or validation to clarify that these are expected behaviors for edge cases.

**[LOW] Missing input validation for `scan` and `truth_paid`** - `line 26`
- What: No validation that `scan` and `truth_paid` are iterable or non-None.
- Trigger: If `scan` or `truth_paid` are None or not iterable, the code will raise an exception.
- Impact: Runtime error instead of graceful handling.
- Fix: Add checks at the beginning of `score()` to validate inputs.

## Missing safeguards
- Input validation for `scan` and `truth_paid` to ensure they are iterable and not None.
- Explicit check for `matched == 0` before computing `severity_acc` to prevent division by zero.
- Clarification in documentation or code comments about the behavior of `dup_acc` when `n_scan == 0`.
- Unit tests covering edge cases such as empty `scan`, empty `truth_paid`, and empty `matches`.