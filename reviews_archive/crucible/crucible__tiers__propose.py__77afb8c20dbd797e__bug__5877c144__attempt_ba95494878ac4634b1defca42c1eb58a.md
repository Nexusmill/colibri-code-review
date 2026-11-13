# BUG review: crucible\tiers\propose.py

- source: `C:\Users\User\source\repos\Crucible\crucible\tiers\propose.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:34
- tokens: in 3065 / out 662
- est cost: $0.0004

---

## Verdict
This code is **not safe to ship**. The single biggest risk is a **critical logic error in `verify_rewrites`** that allows arbitrary code execution via malicious `n` values in the JSON response from the LLM, due to improper validation and use of `id()` for deduplication.

## Bugs & vulnerabilities
**[CRITICAL] Adversarial input can bypass validation and cause incorrect candidate selection** - `line 104`
- What: The check `isinstance(n, int) or isinstance(n, bool)` is logically flawed and allows `bool` values to pass through as valid integers.
- Trigger: An adversarial LLM response with `"n": true` or `"n": false`.
- Impact: The `n` value is treated as an integer index, causing `candidates[n - 1]` to access incorrect candidates or raise an IndexError.
- Fix: Change `isinstance(n, int) or isinstance(n, bool)` to `isinstance(n, int) and not isinstance(n, bool)`.

**[HIGH] Use of `id()` for deduplication is unsafe and can cause silent data loss** - `line 109`
- What: The code uses `id(orig)` to track seen candidates, which is unreliable and can cause false negatives.
- Trigger: Two different candidate dictionaries with identical content but different object IDs.
- Impact: Valid candidates may be silently dropped due to incorrect deduplication logic.
- Fix: Replace `id(orig)` with a stable hash of the candidate's content or a unique identifier.

**[MEDIUM] Potential integer overflow in `enumerate(candidates, 1)`** - `line 95`
- What: If `candidates` contains more than `2^63 - 1` items, the `enumerate` will overflow.
- Trigger: Extremely large input list (unrealistic but possible in malformed data).
- Impact: Incorrect indexing and potential crashes.
- Fix: Validate input size before enumeration or use a safer counter mechanism.

**[MEDIUM] Missing input validation for `source` truncation** - `line 76`
- What: The `source[:MAX_UNIT_BYTES]` truncation may result in invalid UTF-8 or incomplete code blocks.
- Trigger: Source code that is exactly `MAX_UNIT_BYTES` or slightly over.
- Impact: Malformed diffs or parsing errors.
- Fix: Ensure truncation preserves valid code structure or handle truncation gracefully.

**[LOW] Unused import** - `line 16`
- What: `classify_json_array` is imported but never used.
- Trigger: Static analysis.
- Impact: Minor code bloat.
- Fix: Remove unused import.

## Missing safeguards
- Input validation for `unit.path` and `unit.profile_note` to prevent injection or path traversal.
- Error handling for `client.chat()` failures or timeouts.
- Unit tests for adversarial LLM responses (e.g., `n` values that are not integers).
- Validation that `source` is valid C++ before truncation.
- Bounds checking for `candidates` list access in `verify_rewrites`.
- Logging or monitoring for unparseable responses from the LLM.