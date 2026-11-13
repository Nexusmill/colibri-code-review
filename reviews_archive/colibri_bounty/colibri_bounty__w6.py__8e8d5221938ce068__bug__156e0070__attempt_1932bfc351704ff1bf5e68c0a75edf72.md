# BUG review: colibri_bounty\w6.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\w6.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-26 22:49
- tokens: in 6083 / out 550
- est cost: $0.0006

---

## Verdict
This code is **not safe to ship**. The single biggest risk is a **critical logic error in `build_pool()` that allows arbitrary file system writes via mutation replacement**, enabling path traversal and potential code execution.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal via mutation replacement** - `line 111`
- What: The `apply_mutation()` function uses `p.write_text(text.replace(spec["find"], spec["repl"], 1))` which can write to arbitrary paths if `spec["find"]` contains path traversal sequences like `../../../etc/passwd` in the replacement text.
- Trigger: A malicious mutation spec with `find` containing `../../../` and `repl` pointing to a sensitive file.
- Impact: Arbitrary file system writes, potential code execution, privilege escalation.
- Fix: Validate that `spec["file"]` is within the tree directory before writing.

**[HIGH] Missing input validation for `n_pristine`** - `line 132`
- What: The check `if n_pristine != 1` is insufficient - it doesn't validate that `n_pristine` is an integer or positive.
- Trigger: Passing a non-integer or negative value for `n_pristine`.
- Impact: Unexpected behavior or crashes.
- Fix: Add type and value validation for `n_pristine`.

**[MEDIUM] Insecure temporary file usage** - `line 151`
- What: `shutil.copytree(src, tree, ignore=_SKIP)` may copy files that are not intended to be part of the pool.
- Trigger: Source directory contains files that should not be copied.
- Impact: Potential exposure of sensitive data or incorrect behavior.
- Fix: Explicitly define which files to copy instead of relying on ignore patterns.

**[LOW] Potential race condition in key file access** - `line 187`
- What: The key file is read without any locking mechanism, potentially leading to race conditions if multiple processes access it simultaneously.
- Trigger: Concurrent access to the same pool directory.
- Impact: Inconsistent or corrupted results.
- Fix: Implement file locking or atomic operations when accessing the key file.

## Missing safeguards
- Input validation for `n_pristine` (type, range)
- Sanitization of file paths in mutation specs
- File locking for key file access
- Explicit file inclusion/exclusion in `build_pool()`
- Error handling for `shutil.copytree()` failures
- Validation of `spec["file"]` path to ensure it's within the tree directory
- Unit tests for mutation replacement with malicious inputs