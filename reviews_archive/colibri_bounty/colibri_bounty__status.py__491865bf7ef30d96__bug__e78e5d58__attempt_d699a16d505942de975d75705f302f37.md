# BUG review: colibri_bounty\status.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\status.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:39
- tokens: in 3713 / out 6203
- est cost: $0.0041

---

## Verdict
Not safe to ship as-is: the status document's core promise — trustworthy provenance for the corpus denominator — is broken because `sync_runs` is read without `ORDER BY`, so the report silently describes an arbitrary (in practice, the oldest) sync run. Everything else is secondary to that.

## Bugs & vulnerabilities
Worst first:

**[HIGH] `sync_runs` read without ORDER BY returns a stale/arbitrary run** — `line 15`
- What: `SELECT * FROM sync_runs WHERE source='solodit'` then `.fetchone()`. There is no `ORDER BY`/`LIMIT`, and nothing enforces a single row per source (the schema clearly anticipates many: `pages_done`, `next_page`, `finished_at`). SQLite returns rows in scan order (rowid), i.e. the *first/oldest* run, not the latest. If an index on `source` is used, the result is still unspecified.
- Trigger: any DB with more than one `source='solodit'` row — i.e. any corpus that has been synced twice, which is the normal steady state.
- Impact: `last_run`, `total_results`, `status`, `pages_done`, `next_page` and therefore the computed `gap` all describe an old run. The file explicitly exists to answer "was the crawl ever run / is the corpus complete?", so it can report `status='done'`, `gap 0` from a months-old run while the current one is half-finished — a silent, authoritative-looking lie.
- Fix: `SELECT * FROM sync_runs WHERE source='solodit' ORDER BY COALESCE(finished_at, started_at, '') DESC, rowid DESC LIMIT 1` (adjust to the real timestamp column), and if multiple concurrent runs are possible, prefer a deterministic tiebreak on `status`.

**[MEDIUM] NULL `kind` crashes rendering and the status file is never written** — `line 23` / `line 84`
- What: `GROUP BY kind` emits a group with `kind = NULL` if any `github_repos.kind` is NULL; that becomes the dict key `None` at line 23. `render_md` then does `sorted(st["kinds"].items())` (line 84), which compares `None` against `str` and raises `TypeError: '<' not supported between instances of 'NoneType' and 'str'`.
- Trigger: one row in `github_repos` with `kind IS NULL` (or any mixed-type kind), plus at least one non-NULL kind to force a comparison.
- Impact: `render_md`/`write_status_md` raise, the tracked `CORPORA_STATUS.md` is not regenerated (or the caller crashes), and the failure surfaces at the least convenient moment.
- Fix: normalise in the query and in code — `SELECT COALESCE(kind,'(unclassified)') AS kind, ...` and/or `sorted(st["kinds"].items(), key=lambda kv: str(kv[0]))`. Add a NOT NULL constraint on `kind` if that is the real invariant.

**[MEDIUM] Non-atomic write of a tracked, human-trusted file** — `line 98`
- What: `path.write_text(...)` truncates then writes in place. No temp file + `os.replace`, no `fsync`.
- Trigger: process killed / disk full mid-write; or two processes (a sync job and a manual `status` run, or two CI jobs) regenerating the file concurrently.
- Impact: `CORPORA_STATUS.md` is left truncated or with interleaved content while still looking like a valid generated report ("REGENERATE, never hand-edit" discourages anyone from noticing). Because it is tracked in git, a corrupted commit is easy to produce.
- Fix: write to `path.with_suffix(path.suffix + '.tmp')` in the same directory, `f.flush(); os.fsync(f.fileno())`, then `os.replace(tmp, path)`.

**[LOW] `datetime.fromtimestamp` outside the try, and local-time vs UTC mismatch** — `line 50`
- What: only `stat()` is guarded by `except OSError`. `datetime.fromtimestamp(mtime)` can raise `OSError`/`OverflowError`/`ValueError` for out-of-range mtimes (very common on Windows for pre-epoch times, and for corrupt/absurd timestamps). It also yields a naive *local* timestamp with no offset, while `generated_at` (line 98) is UTC — the two stamps in the same file are in different zones.
- Trigger: mirror on a filesystem reporting a negative or extreme mtime, or a reader in a non-UTC locale.
- Impact: `corpus_status` aborts entirely over a cosmetic freshness hint; or "fetched 2024-01-01T09:00:00" is misread as UTC when it is local time.
- Fix: wrap the conversion in the same `try/except (OSError, OverflowError, ValueError): continue`, and use `datetime.fromtimestamp(mtime, tz=timezone.utc).isoformat(...)`.

**[LOW] `.get(key, default)` does not apply when the column exists but is NULL** — `line 76` / `line 77`
- What: `run` is `dict(row)`, so `finished_at`/`status` are present keys with value `None`. `run.get('finished_at', 'never')` returns `None`, and `run.get('status', 'n/a')` returns `None`.
- Trigger: a `sync_runs` row with `finished_at IS NULL` (a run in progress) or `status IS NULL`.
- Impact: the report prints "last run: None — status `None`", defeating the intended "never"/"n/a" defaults and confusing the reader about whether the crawl ran.
- Fix: `run.get('finished_at') or 'never'` and `run.get('status') or 'n/a'` (same pattern at lines 64 and 77).

**[LOW] NULL `total_results` silently becomes 0, producing a bogus negative gap** — `line 62`
- What: `total = sol.get("total_results") or 0` conflates "unknown/None" with "zero". If a run row exists but `total_results IS NULL`, `gap = 0 - count` → a large negative number.
- Trigger: any `sync_runs` row where `total_results` was never populated.
- Impact: the "gap" figure — the whole point of the sync line — is meaningless and reads as "we have far more findings than upstream claims".
- Fix: keep `None` distinct and render `unknown` instead of a number when `total_results` is falsy/None.

**[LOW] Unescaped values injected into a Markdown table** — `line 86`
- What: `kind`/`label` (and the counts) are interpolated raw into a `|`-delimited row. A `kind` containing `|` or a newline breaks the table; a crafted `kind` value can inject arbitrary Markdown into a file that is committed and reviewed.
- Trigger: a `github_repos.kind` value containing `|` or `\n`.
- Impact: corrupted/forgeable status table; misleading rendered output.
- Fix: escape with something like `str(kind).replace('|', '\\|').replace('\n', ' ')` before interpolation.

**[LOW] No handling for missing tables / non-`sqlite3.Row` connections** — `lines 14, 15, 17, 29`
- What: `row["c"]`, `row["kind"]`, `run["total_results"]` require the connection's `row_factory` to be `sqlite3.Row`; a plain connection raises `TypeError: tuple indices must be integers`. Any missing table (`solodit_findings`, `sync_runs`, `github_repos`) raises `sqlite3.OperationalError` straight out of `corpus_status`. Also, `db_path` is derived from `root`, not from the connection actually queried, so the report can name a database it never read.
- Trigger: fresh checkout before migrations; a caller that passes a default connection.
- Impact: hard crash instead of a "corpus not initialised" status; and a mismatched `db_path` line undermines the report's provenance claim.
- Fix: document/assert `conn.row_factory is sqlite3.Row`, catch `sqlite3.OperationalError` and return a degraded status dict, and derive/verify the DB path (e.g. `PRAGMA database_list`) rather than assuming `root / "corpus.db"`.

## Missing safeguards
- No test for multiple `sync_runs` rows, which is what exposes the `fetchone()` bug — the highest-value regression test to add.
- No test for `NULL kind`, `NULL finished_at`, `NULL status`, `NULL total_results`, or a `github_repos` table with zero rows (all `SUM(...)` are NULL → relies on the `or 0` fallbacks; verify).
- No atomicity/durability guarantee for a file that is tracked in git and treated as the source of truth.
- `_mirror_state`'s docstring claims a never-updated mirror "must not read as a plain 'present'", but the implementation only emits a timestamp with no reference point — a frozen tree still reads as healthy to anyone who doesn't compare it against today. Consider an explicit staleness threshold (e.g. "stale, fetched N days ago").
- No validation that `st` passed to `render_md`/`write_status_md` has the expected keys — a partial dict raises `KeyError` after the caller has already committed to writing.
- No error handling around `path.parent.mkdir` / `write_text` (read-only checkout, `path` is an existing directory, permission denied) — the failure is reported as a raw `OSError`.