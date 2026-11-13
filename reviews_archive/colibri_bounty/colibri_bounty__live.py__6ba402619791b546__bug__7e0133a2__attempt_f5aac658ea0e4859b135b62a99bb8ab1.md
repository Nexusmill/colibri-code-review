# BUG review: colibri_bounty\live.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\live.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-26 22:47
- tokens: in 4389 / out 627
- est cost: $0.0005

---

## Verdict
This is **not safe to ship**. The single biggest risk is a **path traversal vulnerability** in the `out_path` construction logic, which could allow an attacker to write output files outside the intended directory.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal in output file path construction** - `line 30`
- What: The `out_path` is constructed using `code_dir.parent / f"{code_dir.name}-finalists.json"` without validating or sanitizing `code_dir.name`, allowing directory traversal if `code_dir.name` contains `../`.
- Trigger: An attacker supplies a `code_dir` argument where `code_dir.name` includes `../` or similar path traversal sequences.
- Impact: An attacker could write the output JSON file to an arbitrary location on the filesystem, potentially overwriting critical files or placing malicious content in unexpected locations.
- Fix: Validate `code_dir.name` to ensure it does not contain path traversal sequences (e.g., `os.path.normpath(code_dir.name)` or regex validation).

**[HIGH] Missing input validation for `frontier_usd`** - `line 157`
- What: The `frontier_usd` argument is cast to `float` without checking for valid numeric input, which can lead to a `ValueError` if non-numeric input is provided.
- Trigger: User provides a non-numeric value for `--frontier-usd`.
- Impact: Unhandled exception causing program crash instead of graceful error message.
- Fix: Add explicit validation for numeric input before casting to `float`.

**[MEDIUM] Silent failure in `corroboration` normalization** - `line 115`
- What: Non-dict elements in `corroboration` list are replaced with empty dicts, but this could silently mask invalid data structures.
- Trigger: A finding's `corroboration` field contains non-dict elements.
- Impact: Invalid data may be silently accepted and processed, leading to incorrect results or downstream errors.
- Fix: Log a warning or raise an error when non-dict elements are encountered during normalization.

**[LOW] Duplicate key handling in `tiers` parsing** - `line 63`
- What: Duplicate tier keys in `--tiers` are handled with a loud refusal, but the logic could be simplified and made more robust.
- Trigger: User provides duplicate tier keys in `--tiers`.
- Impact: Minor code clarity and maintainability issue.
- Fix: Simplify duplicate key detection and error reporting logic.

## Missing safeguards
- Input validation for `code_dir.name` to prevent path traversal.
- Input validation for `frontier_usd` to ensure it's a valid numeric value.
- Logging or error reporting for non-dict elements in `corroboration` list.
- Unit tests for edge cases in `--tiers` parsing and duplicate key handling.
- Unit tests for `frontier_usd` input validation.
- Unit tests for path traversal scenarios in `out_path` construction.