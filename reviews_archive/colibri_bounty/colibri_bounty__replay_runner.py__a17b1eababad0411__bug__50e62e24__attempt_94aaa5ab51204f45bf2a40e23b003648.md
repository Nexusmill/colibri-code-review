# BUG review: colibri_bounty\replay_runner.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\replay_runner.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:39
- tokens: in 6663 / out 30125
- est cost: $0.0188

---

## Verdict
Not safe to ship. The biggest risk is that the snapshot-integrity guarantees are not actually enforced: tarball hashing and extraction are separate operations, truth hashing and loading are separate operations, and workroot paths are followed through symlinks. A replaced tarball, drifted judging file, or symlinked `code` directory can therefore be scored under a hash that does not describe the bytes actually scanned.

## Bugs & vulnerabilities

**[CRITICAL] Symlinked workroot paths redirect extraction/scoring outside the intended tree** - `lines 60-69, 33-45, 89, 134, 169-174`
- What: `_ensure_extract` and `safe_extract` follow symlinks in `workroot/name/code`. `dest.mkdir(..., exist_ok=True)` succeeds on a symlink to a directory, and `dest.resolve()` then treats the symlink target as the extraction root. The cache check also follows symlinks, so a pre-created `.extracted`/`.code_sha256` in the target makes `_ensure_extract` return the symlink without extracting.
- Trigger: attacker or stale process creates `workroot/name/code` as a symlink to an attacker-controlled or sensitive directory, with `.extracted` and `.code_sha256` set to the known tarball sha, or simply leaves it for extraction.
- Impact: scanner scans attacker-controlled code; extraction can overwrite files outside `workroot` if the process has write permission; cache poisoning. `shutil.rmtree` on a symlink also raises, causing DoS.
- Fix: reject symlinks in all workroot-derived paths (`os.lstat`/`O_NOFOLLOW`), resolve and verify containment under `workroot` before use, and make `safe_extract` reject a symlinked `dest` or accept a trusted root and check `dest.resolve()` is under it.

**[HIGH] `code_sha` is not bound to the extracted tree (TOCTOU)** - `lines 61, 71, 154-156`
- What: `_ensure_extract` hashes the tarball, then later extracts it; `run_replay` ignores the returned `code_sha` and re-hashes the tarball after extraction. The tarball can change between hash and extract, or between extract and the second hash.
- Trigger: concurrent replacement/deletion of `code_tarball` (or a symlink target).
- Impact: the recorded `code_sha256` can describe different bytes than the tree that was scanned; `run_replay` can even crash if the tarball is removed after extraction. The G47R2 T4 cache key is not a reliable snapshot stamp.
- Fix: read the tarball bytes once, hash those bytes, and extract from the same bytes/temp copy. In `run_replay`, use the `code_sha` returned by `_ensure_extract` instead of re-hashing.

**[HIGH] Failed/partial extraction is not cleaned when `.extracted` is absent** - `lines 63-71`
- What: `shutil.rmtree(code_dir)` only runs inside `if (code_dir / ".extracted").exists()`. If a previous extraction failed midway, or a stale directory exists, and `.extracted` was never written, the next run extracts over the existing tree without cleaning it.
- Trigger: interrupted extraction (crash, disk full, timeout) or pre-existing `workroot/name/code` directory without `.extracted`.
- Impact: stale files from the old tarball remain and are scanned under the new tarball's `code_sha`; snapshot contamination.
- Fix: always treat an existing `code_dir` without a valid matching stamp as invalid and `rmtree` it before extraction; preferably extract to a fresh temp dir and atomically rename.

**[HIGH] Truth file hash and load are not atomic; scoring can use different truth than the gate** - `lines 80, 137, 147, 183, 199, 216`
- What: `_score_and_dump` loads truth, then hashes it twice; `rescore_from_dumps` hashes the file, then later loads it. A concurrent write can change the file between hash and load, or between the two hashes.
- Trigger: judging file modified while a replay/rescore is running.
- Impact: meta/result can claim one `truth_sha256` while the matcher used different truth bytes; the truth-sha gate in `rescore_from_dumps` can pass and still score against drifted truth.
- Fix: read the judging bytes once, compute `truth_sha` from those bytes, and parse truth from the same bytes. Pass the loaded truth/truth_sha into `_score_and_dump` so all scanners in a tier use the same snapshot.

**[HIGH] Path traversal via `name` / `scanner_name` in filesystem paths** - `lines 60, 89, 105, 134, 169-170, 225`
- What: `name` and `scanner_name` are interpolated directly into `workroot / name / ...` and `f"scan_meta_{scanner_name}.json"` without sanitization.
- Trigger: `name = "../../etc"` or `scanner_name = "../x"` (or an absolute path in `name`).
- Impact: extraction, dump, and meta writes/reads can escape `workroot`; arbitrary file overwrite/read, cache poisoning.
- Fix: validate names against a strict allowlist (e.g., `[A-Za-z0-9._-]+`), reject path separators/absolute paths, and resolve/verify the final path is under `workroot`.

**[HIGH] Partial writes leave a new dump with an old successful meta** - `lines 89-92, 134-142, 239-241`
- What: `_score_and_dump` writes the dump first and the meta last. Any exception after the dump write (raw shadow JSON, matcher v3, metrics, meta JSON) leaves the new dump on disk while the old meta remains `status: ok`. `run_replay_tiers` only catches `scanner.scan` errors, so matcher/metrics failures propagate without writing a failed meta.
- Trigger: exception in shadow processing, matcher, metrics, or meta write after the dump is written; or a crash between the two writes.
- Impact: `rescore_from_dumps` can later score the new dump using the old meta's provenance (old `code_sha256`, same `truth_sha256`), silently attributing a failed run to a previous snapshot.
- Fix: write dump and meta atomically (temp files + `os.replace`), and on any exception in `_score_and_dump` write a `status: failed` meta (and remove/rename the dump) before re-raising. In `run_replay_tiers`, ensure failures in `_score_and_dump` also produce an explicit failed meta.

**[MEDIUM] `rescore_from_dumps` has no dump-integrity check** - `lines 135-142, 169-189`
- What: The meta stores `truth_sha256` and `code_sha256`, but not a hash of the dump. `rescore_from_dumps` trusts the dump file contents as long as the meta says `ok` and truth matches.
- Trigger: tampering or accidental modification of `scan_findings_<scanner>.json` after a run.
- Impact: an altered dump is scored and reported as the frozen run's results; no way to detect it.
- Fix: store `dump_sha256` in the meta when writing, and verify it in `rescore_from_dumps` before parsing.

**[MEDIUM] `rescore_from_dumps` does not validate dump item shape/fields** - `lines 192-198`
- What: It checks only that `title` and `severity` are strings. If `items` is not a list, or an item is not a dict, `f.get` raises `AttributeError`/`TypeError` instead of the intended `ValueError`. `detail` and `path` are passed through without type validation.
- Trigger: malformed, truncated, or tampered dump JSON (e.g., `[null]`, `{"title":...}`, `"detail": null`).
- Impact: unhandled exceptions; or non-string `detail`/`path` reach `ScanFinding` and the matcher, causing crashes or incorrect matching.
- Fix: validate `isinstance(items, list)`; for each item validate `isinstance(f, dict)` and coerce/validate all four fields to `str` (or reject non-strings with a clear `ValueError`).

**[MEDIUM] `raw_stats`/`raw_cands` are trusted scanner data and can crash after the verified dump is written** - `lines 101-107, 111-115`
- What: `(raw_stats or {}).get(...)` assumes `raw_stats` is a dict; `json.dumps(raw_cands)` runs before the consumption-point coercion; `for c in raw_cands: c.get(...)` assumes every element is a dict.
- Trigger: `scanner.last_stats` is a non-dict truthy value, `shadow_raw_candidates` is a dict/string, contains `None`/non-dict items, or contains non-JSON-serializable objects.
- Impact: `AttributeError`/`TypeError` after the verified dump is written, leaving partial state and aborting the replay.
- Fix: validate `isinstance(raw_stats, dict)` and `isinstance(raw_cands, list)`; coerce/filter each candidate to a serializable dict before writing the raw dump and before building `raw_scan`.

**[MEDIUM] `run_replay_tiers` failed-meta write can abort remaining tiers** - `lines 225-231`
- What: The `meta.write_text(...)` inside the `except Exception` block is not itself guarded. If it raises (disk full, permission, path error), the exception propagates and the loop stops.
- Trigger: unwritable workroot, disk full, or path traversal/invalid name causing the meta path to fail.
- Impact: later scanners never run, contradicting the stated "later tiers still run" behavior; no result is appended for the failed tier.
- Fix: wrap the failed-meta write in its own `try/except` (or use a helper that never raises), always append a result, and continue.

**[MEDIUM] No locking around cache/dump/meta writes** - `lines 63-73, 89-92, 134-142, 169-174`
- What: `_ensure_extract`, `_score_and_dump`, and `rescore_from_dumps` perform read-modify-write and multi-file updates without file locks or atomic renames.
- Trigger: two replay/rescore processes for the same `name`/`scanner` concurrently.
- Impact: corrupt cache tree, interleaved/partial JSON, one process reading while another writes, lost updates.
- Fix: use a per-contest lock (e.g., `fcntl`/`msvcrt` lock file) around extraction and dump/meta updates, and write JSON via temp file + `os.replace`.

**[LOW] `_ensure_extract` does not handle `UnicodeDecodeError` on a corrupt stamp** - `lines 64-67`
- What: `stamp.read_text(encoding="utf-8")` can raise `UnicodeDecodeError`, which is not an `OSError` and is not caught.
- Trigger: corrupted `.code_sha256` bytes.
- Impact: replay crashes instead of treating the cache as invalid and re-extracting.
- Fix: catch `(OSError, UnicodeError)` or use `errors="replace"`.

**[LOW] `deleted_matched_truths` can go negative** - `lines 122-123`
- What: It is computed as `raw_matched_v3 - verified_matched_v3` without a non-negative guard.
- Trigger: verified matcher matches more truths than the raw pre-verify candidates (e.g., verification enriches fields that the matcher uses).
- Impact: the "deleted" metric becomes negative, misleading the exemption gate.
- Fix: either assert/clamp to `max(0, ...)` or report raw/verified counts separately and document that a negative delta means enrichment, not deletion.

**[LOW] `render_baseline_md` does not escape Markdown table cells and assumes metrics keys** - `lines 261-271`
- What: `contest`, `scanner`, and `error_type` are inserted into table rows without escaping `|` or newlines; non-`ok`/non-`failed` statuses fall through to `r["metrics"]`.
- Trigger: names/error types containing table-breaking characters, or a result with an unexpected status.
- Impact: malformed baseline table; `KeyError` for unexpected status.
- Fix: escape `|`/newlines (or validate names), and handle any non-ok status explicitly.

## Missing safeguards
- No size/member-count limits in `safe_extract` (decompression bomb / disk exhaustion); `tf.getmembers()` also materializes the whole tar index.
- `_sha256_file` reads the entire file into memory; use chunked hashing for large tarballs.
- No atomic writes for dump/meta; a crash can leave partial JSON.
- No validation that `scan` is a sized sequence before `len(scan)`/iteration.
- No validation that `meta` is a dict in `rescore_from_dumps`; a non-dict JSON meta raises `AttributeError`.
- No check that `meta["status"] == "ok"` before rescoring; only `"failed"` is rejected.
- No Python version guard for `filter="data"` (requires 3.12+); on older interpreters extraction raises `TypeError`.
- No test coverage for concurrent modification of tarball/judging file, symlinked workroot paths, interrupted extraction, or malformed dump/meta JSON.