# BUG review: llm\schemas.py

- source: `C:\Users\User\source\repos\hound\llm\schemas.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:38
- tokens: in 2037 / out 776
- est cost: $0.0004

---

## Verdict
This schema definition is **not safe to ship** due to a critical logic error in `SEvidence` that allows invalid character offsets, which can lead to code execution or data corruption. The single biggest risk is **incorrect validation of `char_end` vs `char_start` in `SEvidence`**.

## Bugs & vulnerabilities
**[CRITICAL] Invalid character offset validation in `SEvidence`** - `line 33`
- What: `char_end` is validated with `gt=0` (greater than 0) but not validated against `char_start`, allowing `char_end <= char_start` which is semantically invalid for a code snippet.
- Trigger: A `SEvidence` object with `char_start=10` and `char_end=5` (or `char_end=10`) would pass validation.
- Impact: Invalid offsets can cause slicing errors, incorrect code snippets, or lead to security issues if used in code analysis tools.
- Fix: Add validation that `char_end > char_start` in `SEvidence` model.

**[HIGH] Missing validation of `temp_id` uniqueness in `GraphPatchProto`** - `line 63`
- What: No validation that `temp_id` values across `aspects`, `evidences`, `statements`, and `issues` are unique within a `GraphPatchProto`.
- Trigger: A `GraphPatchProto` with duplicate `temp_id` values across different entities.
- Impact: Can lead to incorrect graph resolution, data corruption, or unexpected behavior in downstream systems relying on `temp_id` as a unique identifier.
- Fix: Add a validation step or custom validator to ensure `temp_id` uniqueness across all entities in the patch.

**[MEDIUM] Potential integer overflow in `BundleInfo.total_chars`** - `line 76`
- What: `total_chars` is an `int` but not validated for maximum value, which could lead to overflow if the value exceeds system limits.
- Trigger: A `BundleInfo` with `total_chars` set to a very large integer (e.g., `2**63 - 1`).
- Impact: Can cause unexpected behavior or crashes in systems that perform arithmetic on this value.
- Fix: Add a `le` constraint to `total_chars` or validate input to prevent overflow.

**[LOW] No validation of `SAspect.summary_128` and `summary_512` length limits** - `line 22` and `line 23`
- What: While `summary_128` and `summary_512` are defined as `str | None`, there's no validation to ensure they are within the specified character limits.
- Trigger: A `SAspect` with `summary_128` longer than 128 characters.
- Impact: Data truncation or incorrect assumptions in downstream systems.
- Fix: Add `max_length=128` and `max_length=512` constraints respectively.

## Missing safeguards
- No validation that `char_end` in `SEvidence` is greater than `char_start`.
- No validation that `temp_id` values are unique across entities in `GraphPatchProto`.
- No validation that `summary_128` and `summary_512` are within their respective character limits.
- No validation that `total_chars` in `BundleInfo` is within safe integer bounds.
- No tests for invalid `char_start`/`char_end` combinations in `SEvidence`.
- No tests for duplicate `temp_id` values in `GraphPatchProto`.
- No tests for `summary_128` and `summary_512` exceeding their limits.