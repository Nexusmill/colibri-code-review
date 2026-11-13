# BUG review: colibri_bounty\replay_runner.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\replay_runner.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-26 22:48
- tokens: in 7431 / out 742
- est cost: $0.0007

---

## Verdict
This code is **not safe to ship** due to a critical vulnerability in `safe_extract()` that allows arbitrary code execution via malicious tarballs. The single biggest risk is **code execution via unsafe tar extraction**.

## Bugs & vulnerabilities
**[CRITICAL] Unsafe tar extraction allows arbitrary code execution** - `line 45`
- What: The `safe_extract` function uses `tarfile.extractall(dest, filter="data")` which does not properly prevent directory traversal attacks. While it checks for symbolic links, it doesn't validate that extracted files don't escape the destination directory when using `filter="data"`.
- Trigger: A malicious tarball containing files with paths like `../../../etc/passwd` that resolve outside the destination directory.
- Impact: Arbitrary file write or read on the host system, potentially leading to privilege escalation or data exfiltration.
- Fix: Replace `filter="data"` with a more restrictive filter or implement additional checks to ensure all extracted paths remain within the destination directory.

**[HIGH] Missing error handling for file operations in `_ensure_extract`** - `line 70`
- What: When `shutil.rmtree(code_dir)` fails due to permission issues or other OS-level errors, the exception is not caught or handled, potentially causing the entire replay process to crash.
- Trigger: A directory that cannot be removed due to permissions or locks.
- Impact: Unhandled exception leading to process termination and potential data loss.
- Fix: Wrap `shutil.rmtree(code_dir)` in a try-except block to handle potential OS errors gracefully.

**[MEDIUM] Potential race condition in `_ensure_extract`** - `line 63`
- What: The check for `.extracted` file existence is not atomic with the subsequent operations, creating a potential race condition where another process could modify the directory between the check and the actual extraction.
- Trigger: Concurrent execution of multiple replay processes targeting the same contest name.
- Impact: Inconsistent state or incorrect extraction behavior.
- Fix: Use atomic file operations or acquire a lock before checking and modifying the extraction state.

**[MEDIUM] Insecure use of `json.loads` without validation** - `line 174`
- What: The code directly loads JSON without validating its structure or content, potentially leading to runtime errors or unexpected behavior if the metadata file is malformed or missing required fields.
- Trigger: A corrupted or improperly formatted metadata file.
- Impact: Runtime exceptions or incorrect scoring results.
- Fix: Add validation checks after loading the JSON to ensure required fields exist and have expected types.

**[LOW] Potential integer overflow in time calculation** - `line 86`
- What: The elapsed time calculation uses `time.monotonic()` which can theoretically overflow on very long-running processes, though this is unlikely in practice.
- Trigger: Extremely long-running scanner processes.
- Impact: Incorrect elapsed time reporting.
- Fix: Implement overflow checking or use a more robust time measurement approach if needed.

## Missing safeguards
- Input validation for tarball contents in `safe_extract()` - should verify all paths are within destination before extraction
- File permission checks during extraction in `_ensure_extract()` - should verify write permissions before attempting to write files
- Atomic operations for cache invalidation in `_ensure_extract()` - should use file locking or atomic rename operations
- Comprehensive error handling for all file I/O operations - should catch and log OS-level errors during file operations
- Schema validation for loaded JSON metadata files - should validate structure and required fields before processing
- Input sanitization for scanner names and contest names - should prevent injection attacks through these identifiers