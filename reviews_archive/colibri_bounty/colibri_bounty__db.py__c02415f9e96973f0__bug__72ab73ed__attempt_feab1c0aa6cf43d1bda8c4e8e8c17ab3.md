# BUG review: colibri_bounty\db.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\db.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:34
- tokens: in 4273 / out 39098
- est cost: $0.0239

---

## Verdict
Not safe to ship. The single biggest risk is that the schema identity check only verifies column *names* — not types, primary keys, NOT NULL/defaults, indexes, or table kind — so a drifted or tampered cache is accepted, stamped as valid, and then fails unpredictably or corrupts data later.

## Bugs & vulnerabilities

**[CRITICAL] Schema verification only checks column names** - `lines 60-72, 83-93`
- What: `_EXPECTED_COLUMNS` stores only names, and `_check_shape` compares only `r["name"]` tuples. Types, `PRIMARY KEY`, `NOT NULL`, defaults, indexes, and table kind (view / virtual / `WITHOUT ROWID`) are never verified.
- Trigger: A pre-stamp (`user_version=0`) cache with the right column names but wrong types/PK/constraints, or a cache stamped `2` that was corrupted/tampered. `connect` passes `_check_shape`, runs `CREATE TABLE IF NOT EXISTS` (which does nothing for existing objects), passes the post-DDL check, then stamps `user_version=2` at lines 151-153.
- Impact: A foreign/corrupt schema is accepted and permanently stamped as valid. Later operations fail late (e.g. `ON CONFLICT` errors if `source` lacks a unique constraint) or silently corrupt data (missing `NOT NULL`, wrong affinity changing comparisons, missing defaults producing `NULL`).
- Fix: Extend `_EXPECTED_COLUMNS` to include `(name, type, notnull, dflt_value, pk)` and compare the full `PRAGMA table_info` rows. Also verify indexes via `PRAGMA index_list` / `index_info`, and reject views/virtual tables.

**[HIGH] `sync_advance` and `sync_finish` silently no-op when the run row is missing** - `lines 175-185, 188-201`
- What: Both use `UPDATE ... WHERE source=?` and never check `cursor.rowcount`. If `sync_start` was not called, the row was deleted, or `source` is `NULL`, the update affects zero rows and commits successfully.
- Trigger: Caller invokes `sync_advance`/`sync_finish` without a prior `sync_start`, passes `source=None`, or the row was removed.
- Impact: Sync progress and completion are silently lost. The caller believes the cursor advanced/finished; on restart the sync resumes from an old cursor or appears never to have run.
- Fix: Check `cur.rowcount == 0` and raise `RuntimeError`/`ValueError`. Validate `source` is a non-empty string before the update.

**[HIGH] `source` is not validated and can be `None`, causing NULL primary keys and silent no-ops** - `lines 34-39, 157-172, 204-214`
- What: `sync_runs.source` and `sync_query.source` are declared `TEXT PRIMARY KEY`, but SQLite allows `NULL` in non-integer primary keys. The functions accept `source=None` and insert rows with `NULL` source.
- Trigger: Any call to `sync_start`, `sync_advance`, `sync_finish`, `query_fingerprint_set`, or `query_fingerprint_clear` with `source=None`.
- Impact: `sync_start(None)` inserts a new NULL-source row every time (NULLs are distinct). `sync_advance(None)` and `sync_finish(None)` update zero rows. `query_fingerprint_set(None, fp)` inserts a NULL-source fingerprint that `query_fingerprint_get(None)` can never retrieve. Silent data loss and broken resume logic.
- Fix: Add `NOT NULL` to the schema for `source` (requires `SCHEMA_ID` bump) and/or validate `source` is a non-empty string in every function.

**[HIGH] Readonly `connect` tolerates missing expected tables even when `user_version == SCHEMA_ID`** - `lines 104-129, especially 124`
- What: The readonly path always calls `_check_shape(conn, skip_missing=True)`. For a cache stamped with the current `SCHEMA_ID` (2), all tables in `_EXPECTED_COLUMNS` must exist. The write path verifies this with `_check_shape(conn)` after DDL (line 145); the readonly path does not.
- Trigger: A cache stamped `user_version=2` but missing one or more expected tables (truncated file, tampering, partial restore). A zero-byte file (`user_version=0`) is also accepted.
- Impact: The corrupted cache is accepted at open time. Later queries fail with `no such table` instead of the intended fail-closed `DbSchemaMismatch`. A zero-byte file returns a connection with no tables.
- Fix: Only use `skip_missing=True` when `stamped == 0` (pre-stamp). When `stamped == SCHEMA_ID`, call `_check_shape(conn)` without `skip_missing`.

**[MEDIUM] Connection leak on exceptions during `connect`** - `lines 108-129, 131-154`
- What: The connection is only closed on `DbSchemaMismatch` (lines 126, 149). If `PRAGMA user_version` (lines 117, 133), `PRAGMA journal_mode=WAL` (line 137), `executescript` (line 142), `PRAGMA user_version=` (line 152), or `commit()` raises, the connection is left open.
- Trigger: Opening a non-SQLite file (raises `DatabaseError` on the first PRAGMA), read-only filesystem where WAL cannot be set, disk full during DDL, etc.
- Impact: Leaked file handles; on Windows a leaked handle blocks the delete-and-refetch recovery. Repeated failures can exhaust handles.
- Fix: Wrap the whole setup in `try/finally` (or use `contextlib.closing`) and close on any exception, not just `DbSchemaMismatch`.

**[MEDIUM] `sync_start` leaves stale `message` and `total_results` from the previous run** - `lines 164-169`
- What: The `ON CONFLICT(source) DO UPDATE` sets `started_at`, `status='running'`, and `finished_at=NULL`, but does not clear `message` or `total_results`.
- Trigger: A new run starts after a previous run finished with an error or a result count.
- Impact: If the new run crashes before `sync_finish`, the row shows `status='running'` with the previous run's error text and result count. This is a false record, contradicting the comment in `sync_finish` that stale error text must not persist.
- Fix: Add `message=NULL` (and likely `total_results=NULL`) to the `DO UPDATE SET` clause.

**[MEDIUM] `sync_advance`/`sync_finish` do not clear `total_results` when `None` is passed** - `lines 175-185, 188-201`
- What: When `total_results is None`, the functions omit it from the `UPDATE`, leaving the previous run's value in place.
- Trigger: A new run where total results are unknown, or a finish call without `total_results`.
- Impact: Stale result count persists across runs; callers see a total from a different query/run.
- Fix: Set `total_results=NULL` when the argument is `None`, or explicitly document why the old value is intentionally preserved.

**[MEDIUM] Readonly URI path is not percent-encoded** - `line 108`
- What: `sqlite3.connect(f"file:{Path(db).as_posix()}?mode=ro", uri=True)` interpolates the path directly into a SQLite URI. Characters like `?`, `#`, and `%` are URI metacharacters.
- Trigger: `db` path contains `?`, `#`, or `%` (e.g. `corpus#1.db`, `100%cache.db`).
- Impact: SQLite parses the path incorrectly: `?` starts the query string, `#` starts a fragment, `%` is percent-decoded. The wrong file is opened or the open fails. On Windows, `#` is a legal filename character, so this is a real cross-platform bug.
- Fix: Use `Path(db).resolve().as_uri() + "?mode=ro"` (which percent-encodes) or `urllib.parse.quote(str(db), safe="/:\\")` before interpolating.

**[LOW] `PRAGMA journal_mode=WAL` result is not checked** - `line 137`
- What: The return value of `PRAGMA journal_mode=WAL` is ignored. SQLite can return `delete`, `truncate`, etc. if WAL cannot be enabled (e.g. network filesystem, read-only media).
- Trigger: Filesystem that does not support WAL.
- Impact: The code assumes WAL for concurrency but may silently run in rollback journal mode, causing unexpected locking behavior.
- Fix: Fetch the result and verify it equals `wal`; raise if not.

**[LOW] `executescript` is not atomic and leaves no rollback on failure** - `line 142`
- What: `conn.executescript(SCHEMA)` issues a `COMMIT` before running the script and does not run the whole script in a transaction. If it fails partway, some objects may be created and committed.
- Trigger: Disk full, permission error, or an unexpected SQLite error mid-script.
- Impact: A partially initialized database remains with `user_version=0`; the next open retries, but the state is inconsistent and the connection is leaked (see leak finding).
- Fix: Execute the schema statements individually inside a single transaction (`with conn: ...`) or use `conn.executescript` followed by explicit rollback on error and close.

## Missing safeguards
- Validate `source`, `fingerprint`, `status`, `pages_done`, `next_page`, and `total_results` for type/non-None before building SQL.
- Add tests for schema drift: wrong column type, missing PK, missing `NOT NULL`, missing default, missing index, table replaced by view, missing table with `user_version=2`, empty file, and paths containing `?`/`#`/`%`.
- Add tests for `sync_advance`/`sync_finish` without `sync_start`, and with `source=None`.
- Check `cursor.rowcount` on every `UPDATE`/`DELETE` that is expected to affect a row.
- Check SQLite version for `ON CONFLICT` support (requires 3.24+).
- Consider `immutable=1` for readonly opens if the database is truly immutable, to avoid WAL `-shm` creation on read-only media.
- Document/verify that `PRAGMA foreign_keys=ON` is a no-op on readonly connections (it is allowed but has no effect without writes).