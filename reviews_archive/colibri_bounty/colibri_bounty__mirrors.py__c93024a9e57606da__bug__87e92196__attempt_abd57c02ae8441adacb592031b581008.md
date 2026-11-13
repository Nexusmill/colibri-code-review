# BUG review: colibri_bounty\mirrors.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\mirrors.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-26 22:48
- tokens: in 5189 / out 690
- est cost: $0.0006

---

## Verdict
This code is **not safe to ship** due to a critical path traversal vulnerability in `resolve_contest_root()` and a high-severity race condition in `sync_all()`. The biggest risk is that an attacker could manipulate the contest root resolution to access arbitrary files on the filesystem.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal in contest root resolution** - `line 126`
- What: The `rglob(contest_id)` call can match files or directories anywhere in the tree, not just under the mirror root, allowing path traversal.
- Trigger: A contest ID that matches a path component in the mirror root (e.g., `../somefile` or `../../../etc/passwd`).
- Impact: Arbitrary file access or directory traversal, potentially leading to information disclosure or privilege escalation.
- Fix: Add validation to ensure that `matches` are within the mirror root directory.

**[HIGH] Race condition in mirror synchronization** - `line 100`
- What: The `rev-parse` call on line 100 is executed after a successful sync but before the manifest is written, allowing a race where the mirror state changes between sync and rev-parse.
- Trigger: Concurrent modification of the mirror during sync.
- Impact: The manifest may contain an incorrect SHA, leading to inconsistent state reporting.
- Fix: Perform `rev-parse` before the sync operation or ensure atomicity of the sync and rev-parse steps.

**[MEDIUM] Insecure subprocess call with untrusted input** - `line 35`
- What: The `runner` function (which defaults to `subprocess.run`) is called with untrusted input from `url` and `ref` parameters.
- Trigger: A malicious `url` or `ref` value that includes shell metacharacters.
- Impact: Potential command injection if `runner` is not properly sanitized.
- Fix: Ensure that all inputs to `subprocess.run` are properly escaped or validated.

**[MEDIUM] Missing error handling in manifest writing** - `line 75`
- What: The `write_manifest` function does not handle potential errors during file writing.
- Trigger: Disk full, permission denied, or other I/O errors during `out.write_text()`.
- Impact: Silent failure of manifest writing, leading to inconsistent state.
- Fix: Add error handling around `out.write_text()` to catch and report I/O errors.

**[LOW] Potential integer overflow in `resolve_contest_root`** - `line 135`
- What: The `sorted()` call on line 135 may not handle very large numbers of descendants correctly.
- Trigger: A very large number of descendants in a directory tree.
- Impact: Possible performance degradation or incorrect sorting behavior.
- Fix: Add bounds checking or alternative sorting logic if necessary.

## Missing safeguards
- Input validation for `url` and `ref` parameters in `_sync_detail` and `sync_mirror`.
- Error handling for `subprocess.run` calls to prevent command injection.
- Atomicity guarantees for mirror sync and rev-parse operations in `sync_all`.
- Bounds checking for large directory trees in `resolve_contest_root`.
- Proper error handling for file I/O operations in `write_manifest`.
- Sanitization of contest IDs in `resolve_contest_root` to prevent path traversal.