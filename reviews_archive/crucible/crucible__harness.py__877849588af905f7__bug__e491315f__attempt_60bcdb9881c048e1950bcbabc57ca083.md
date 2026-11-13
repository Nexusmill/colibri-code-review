# BUG review: crucible\harness.py

- source: `C:\Users\User\source\repos\Crucible\crucible\harness.py`
- model: qwen/qwen3-coder-30b-a3b-instruct
- completion: complete
- reviewed: 2026-10-27 00:32
- tokens: in 3507 / out 456
- est cost: $0.0004

---

## Verdict
This code is **not safe to ship** due to a critical path traversal vulnerability in `_msvc_env()` and a high-severity resource leak in `run_cli()`.

## Bugs & vulnerabilities
**[CRITICAL] Path traversal via vcvars64 launcher file** - `line 50`
- What: The launcher file path is constructed using `workroot / "_vcenv.cmd"` without validating that `workroot` is within a safe directory, allowing an attacker to place the launcher file in a controlled location.
- Trigger: If `workroot` is user-controlled or can be manipulated to point to a directory under attacker control.
- Impact: Allows arbitrary file write in the `workroot` directory, which could be used to overwrite or inject malicious content into the build environment.
- Fix: Validate that `workroot` is a subdirectory of a known safe location or sanitize the path to prevent directory traversal.

**[HIGH] Resource leak in CLI invocation** - `line 100`
- What: The `_run` function is called with `capture_output=True`, but the `subprocess.CompletedProcess` object is not explicitly closed or cleaned up, leading to potential resource leaks if many invocations occur.
- Trigger: Repeated calls to `run_cli()` without proper cleanup of subprocess resources.
- Impact: Accumulation of file descriptors or memory usage over time, potentially leading to resource exhaustion.
- Fix: Explicitly close or manage the subprocess resources, or ensure that the `subprocess.run()` call is properly scoped to avoid resource accumulation.

## Missing safeguards
- Input validation for `workroot` in `_msvc_env()` to prevent directory traversal.
- Proper cleanup of subprocess resources in `run_cli()` or `run_bench()` to avoid resource leaks.
- Error handling for file I/O operations in `_msvc_env()` (e.g., `launcher.write_text()`), which could fail silently.
- Boundary checks for string slicing in `extract_generation()` to prevent index errors if `lines` is empty or malformed.
- Validation of `n_predict` and `threads` parameters in `run_cli()` and `run_bench()` to prevent invalid or malicious values from being passed to the CLI.