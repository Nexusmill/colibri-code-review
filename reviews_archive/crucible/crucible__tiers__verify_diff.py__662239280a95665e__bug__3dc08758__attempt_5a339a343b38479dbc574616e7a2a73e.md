# BUG review: crucible\tiers\verify_diff.py

- source: `C:\Users\User\source\repos\Crucible\crucible\tiers\verify_diff.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:35
- tokens: in 4320 / out 812
- est cost: $0.0005

---

## Verdict
This code is **not safe to ship** due to a critical path traversal vulnerability in the `check_equivalence` function. The single biggest risk is that untrusted patch content can lead to arbitrary file system writes via `shutil.copytree` and `shutil.rmtree`, allowing an attacker to overwrite critical system files or inject malicious code.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal via untrusted patch content in `shutil.copytree`** - `line 63`
- What: The `scratch_src` directory is created using `shutil.copytree(source_repo, scratch_src, ignore=_ignore)` where `scratch_src` is derived from user-provided `build_name` and `workroot`. If `build_name` contains path traversal sequences (e.g., `../evil`), it can cause `scratch_src` to resolve outside of `workroot`, leading to arbitrary directory creation and file overwrites.
- Trigger: A malicious `RewriteCandidate` with `build_name` containing `../` or similar path traversal sequences.
- Impact: Arbitrary file system writes, potential privilege escalation, and code injection.
- Fix: Validate `build_name` to prevent path traversal. Use `os.path.normpath` or similar to sanitize the path before constructing `scratch_src`.

**[HIGH] Missing input validation for `build_name` allows directory traversal** - `line 49`
- What: The `build_name` parameter is used directly in string formatting to construct `scratch_src` and `build_dir` paths without sanitization.
- Trigger: Pass a `build_name` like `../malicious` to `check_equivalence`.
- Impact: Directory traversal leading to unauthorized file system access or modification.
- Fix: Sanitize `build_name` to ensure it does not contain path separators or parent directory references.

**[HIGH] Potential race condition in `shutil.rmtree` usage** - `line 62`
- What: The code removes `scratch_src` if it exists, but there's no synchronization or atomicity guarantee. If another process modifies or accesses the directory between the `exists()` check and `rmtree()`, it could lead to inconsistent state or errors.
- Trigger: Concurrent execution of `check_equivalence` with overlapping `workroot` paths.
- Impact: Race condition leading to inconsistent state or partial cleanup.
- Fix: Use atomic operations or ensure exclusive access to `workroot` during cleanup.

**[MEDIUM] Insecure temporary directory handling** - `line 49-51`
- What: The `workroot` path is used to create temporary directories (`scratch_src`, `build_dir`, `log_path`) without ensuring it's a secure, isolated location.
- Trigger: If `workroot` points to a shared or world-writable directory, it can be exploited.
- Impact: Potential for unauthorized access or modification of temporary files.
- Fix: Ensure `workroot` is a secure, isolated directory with appropriate permissions.

**[LOW] Incomplete error handling in `harness.run_cli`** - `line 129`
- What: The `subprocess.TimeoutExpired` exception is caught, but other exceptions from `harness.run_cli` are not explicitly handled, potentially leading to unhandled exceptions.
- Trigger: If `harness.run_cli` raises an unexpected exception (e.g., `OSError`, `ValueError`), it will propagate.
- Impact: Unhandled exceptions causing program termination or silent failures.
- Fix: Add a generic exception handler around `harness.run_cli` calls to ensure all exceptions are caught and logged appropriately.

## Missing safeguards
- Input validation for `build_name` to prevent path traversal.
- Atomic operations or locking mechanisms for concurrent access to `workroot`.
- Secure temporary directory creation with proper permissions.
- Comprehensive error handling for all subprocess calls.
- Unit tests covering edge cases such as path traversal, invalid inputs, and concurrent execution.