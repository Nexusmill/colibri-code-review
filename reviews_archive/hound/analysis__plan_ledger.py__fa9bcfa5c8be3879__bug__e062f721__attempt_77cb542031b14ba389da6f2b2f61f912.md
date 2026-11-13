# BUG review: analysis\plan_ledger.py

- source: `C:\Users\User\source\repos\hound\analysis\plan_ledger.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:36
- tokens: in 2183 / out 665
- est cost: $0.0003

---

## Verdict
This code is **not safe to ship** due to a critical race condition in `record()` that can cause data loss or corruption when concurrent sessions update the same ledger entry. The single biggest risk is **data inconsistency under concurrent writes**.

## Bugs & vulnerabilities
**[CRITICAL] Race condition in `record()` leads to lost updates** - `line 41`
- What: The atomic update function in `record()` does not properly handle concurrent modifications to the same key, leading to lost updates when multiple sessions modify the same frame simultaneously.
- Trigger: Concurrent calls to `record()` with the same `question` and `artifact_refs` values.
- Impact: Data loss or incorrect counts/models/sessions in ledger entries.
- Fix: Use a more robust locking mechanism or implement compare-and-swap logic to ensure atomicity of updates to existing entries.

**[HIGH] Potential null dereference in `recent()`** - `line 70`
- What: `data.get('frames', {})` may return `None` if the file is corrupted or improperly initialized, leading to a `TypeError` when calling `.values()`.
- Trigger: Corrupted or malformed ledger file.
- Impact: Unhandled exception causing service disruption.
- Fix: Add explicit `None` check or default to empty dict: `data.get('frames', {}) or {}`.

**[MEDIUM] Insecure hash function used for key generation** - `line 21`
- What: MD5 is used for generating normalized keys, which is cryptographically weak and vulnerable to collision attacks.
- Trigger: Any input that causes MD5 collision.
- Impact: Potential for key collision leading to incorrect deduplication.
- Fix: Replace with SHA-256 or another secure hash function.

**[MEDIUM] Unsafe string formatting in `summarize_recent()`** - `line 80`
- What: Direct string formatting without sanitization of user-provided `question` or `artifact_refs` values.
- Trigger: Malformed or malicious input in `question` or `artifact_refs`.
- Impact: Potential for injection or display issues.
- Fix: Sanitize or escape values before formatting into strings.

**[LOW] Missing input validation in `record()`** - `line 41`
- What: No validation of `session_id`, `question`, or `artifact_refs` parameters.
- Trigger: Invalid or unexpected parameter types.
- Impact: Silent failures or unexpected behavior.
- Fix: Add type and value validation for all inputs.

## Missing safeguards
- No validation of `session_id` or `model_sig` for empty/None values before use.
- No input sanitization for `question` or `artifact_refs` in `record()` or `summarize_recent()`.
- No error handling for file I/O failures in `_load_data()` or `_save_data()` (inherited from `ConcurrentFileStore`).
- No tests for concurrent access to `record()` or `recent()` methods.
- No validation of `k` parameter in `recent()` and `summarize_recent()` to prevent denial-of-service via large values.
- No handling of malformed or missing keys in `recent()` or `summarize_recent()`.