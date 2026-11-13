# BUG review: crucible\run.py

- source: `C:\Users\User\source\repos\Crucible\crucible\run.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:34
- tokens: in 5894 / out 739
- est cost: $0.0006

---

## Verdict
This code is **not safe to ship**. The single biggest risk is a **path traversal vulnerability** in `pick_unit()` that could allow arbitrary file reads via malicious `hotspot.path` values.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal in `pick_unit`** - `line 31`
- What: The `pick_unit` function constructs a file path using `h.path` directly from user-controlled input without sanitization, enabling path traversal attacks.
- Trigger: A `hotspot` with a `path` like `../../../etc/passwd` or `../target/repo/../../../etc/passwd`.
- Impact: Arbitrary file reads from the filesystem, potentially exposing secrets or system files.
- Fix: Sanitize `h.path` to prevent directory traversal (e.g., validate it's within `REGISTRY["llama.cpp"].repo_path`).

**[HIGH] Unhandled exception in `_finish`** - `line 203`
- What: The `_finish` function writes `record` to disk but doesn't handle potential `OSError` or `PermissionError` during file I/O.
- Trigger: Disk full, permission denied, or other I/O errors during final write.
- Impact: Silent failure of run completion, leaving incomplete or corrupted run records.
- Fix: Wrap the file write in a try/except block to log and handle I/O errors gracefully.

**[MEDIUM] Insecure filename generation in artifact output** - `line 110`
- What: The output directory name is derived from `record["started"]` with simple string replacements, which could lead to invalid or unsafe filenames if the timestamp contains special characters.
- Trigger: A malformed timestamp string (e.g., containing `/` or `\`).
- Impact: Directory creation failure or path traversal in artifact storage.
- Fix: Use a more robust method to sanitize the timestamp for use as a directory name (e.g., `re.sub(r'[^a-zA-Z0-9\-_]', '', record["started"])`).

**[MEDIUM] Potential race condition in `main`** - `line 49`
- What: The `workroot.mkdir(exist_ok=True)` call is not atomic with subsequent operations, potentially leading to race conditions if multiple processes access the same `workroot`.
- Trigger: Concurrent execution of this script with shared `workroot`.
- Impact: Inconsistent state or failure to create necessary directories.
- Fix: Use `os.makedirs(workroot, exist_ok=True)` with proper locking or atomic operations if concurrency is expected.

**[LOW] Silent failure in `_paid_and_beyond`** - `line 158`
- What: The `finally` block in `_paid_and_beyond` overwrites the `record["usage"]` field, potentially masking earlier usage data if an exception occurs during `propose_rewrites`.
- Trigger: Exception during `propose_rewrites` call.
- Impact: Incomplete or incorrect usage tracking in the final run record.
- Fix: Only update `record["usage"]` if no exception occurred, or preserve previous usage data.

## Missing safeguards
- Input validation for `hotspot.path` in `pick_unit()` to prevent path traversal.
- Error handling for I/O operations in `_finish()` to prevent silent failures.
- Sanitization of timestamp strings used for directory names.
- Atomic operations or locking for concurrent access to shared directories.
- Validation of `args.max_verify` to prevent excessive resource consumption.
- Input validation for `args.model` to prevent path traversal or injection.