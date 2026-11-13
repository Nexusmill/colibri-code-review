# BUG review: llm\token_tracker.py

- source: `C:\Users\User\source\repos\hound\llm\token_tracker.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:38
- tokens: in 2096 / out 611
- est cost: $0.0003

---

## Verdict
This code is **not safe to ship** due to a critical race condition in `_save_to_file()` and a high-severity logic error in `track_usage()`. The single biggest risk is data corruption or loss during concurrent writes to the output file.

## Bugs & vulnerabilities
**[CRITICAL] Race condition in file save operation** - `line 82`
- What: The `_save_to_file()` method is called within a lock but the file write itself is not protected by the same lock, allowing concurrent access to the file from other threads.
- Trigger: Multiple concurrent calls to `track_usage()` when `_output_file` is set.
- Impact: File corruption or partial writes due to concurrent file access.
- Fix: Move the file write operation inside the `self._lock` context.

**[HIGH] Integer overflow in token aggregation** - `line 76`
- What: The sum of `input_tokens`, `output_tokens`, and `total_tokens` can overflow Python's int type (though Python handles this gracefully, it's still a logic error if values are expected to be bounded).
- Trigger: Extremely large token counts (though Python handles this, it's a design flaw).
- Impact: Incorrect aggregation if token counts are expected to be bounded.
- Fix: Add validation or use a more robust data type if overflow is a concern.

**[HIGH] Missing input validation for token counts** - `line 50`
- What: No validation that `input_tokens` and `output_tokens` are non-negative integers.
- Trigger: Negative or non-integer values passed to `track_usage()`.
- Impact: Invalid data in usage history, potentially causing downstream errors.
- Fix: Add type and value validation for `input_tokens` and `output_tokens`.

**[MEDIUM] Silent failure in file save** - `line 91`
- What: If `open()` or `json.dump()` fails, the error is silently ignored.
- Trigger: File system errors, permissions issues, or disk full.
- Impact: Data loss or silent failure to persist usage data.
- Fix: Add proper error handling with logging or exception propagation.

**[LOW] Potential memory leak from unbounded history** - `line 36`
- What: `usage_history` grows without bound, potentially leading to memory exhaustion.
- Trigger: Long-running application with many LLM calls.
- Impact: Out-of-memory errors.
- Fix: Implement a maximum history size with LRU eviction or periodic cleanup.

## Missing safeguards
- Input validation for `input_tokens` and `output_tokens` (should be non-negative integers).
- Error handling for file I/O operations in `_save_to_file()`.
- Thread safety for file operations (file write should be within lock).
- Memory management for `usage_history` (bounded size or periodic cleanup).
- Unit tests for concurrent access scenarios.
- Tests for edge cases like negative token counts, zero tokens, and large token values.