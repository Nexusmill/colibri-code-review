# Colibri review — repo_memory/indexer.py (bug)

- source: `C:\Users\User\source\repos\repo-memory\repo_memory\indexer.py`
- model: claude-fable-5-1 (in-session Phase-3 gate over the external raw z-ai/glm-5.3-flash review, `.colibri_reviews/_external_raw/repomem__indexer.py__glm-5.3-flash.md`, run 2026-09-02 at sha `9f38b265e4d6c1a0…`)
- sha256: `9f38b265e4d6c1a0c04c0450e739438a85ea5c93d1580d41e7c2fa21fa2dd589` (current bytes at dispatch, 2026-09-05; unchanged since the raw.)
- date: 2026-09-05
- mode: bug
- context pack: current bytes read end to end; jCodemunch/call-site lookups on this repo; `git log -S` for the fix commits cited below; the raw review; the repo's existing `.colibri_reviews/_manifest.json` (no prior bug-mode record for this file). Every external finding re-traced against the cited lines (Phase 3): CONFIRMED / PLAUSIBLE kept, fixed-since-raw ones recorded verified-stale with their commit, refuted ones listed with the reason (G35: neither class is ever re-fixed).

## Verdict
The external HIGH mis-describes the store's purge semantics; the real defects are a stale-row gap and a cross-file topic collision, both silent.

**[MEDIUM] Cross-file topic dedup collapses distinct sections — CONFIRMED** - `line 142-147` (same shape in autoindex.py 259, 277)
- The key is the bare heading, so `README.md##Usage` and `docs/usage.md##Usage` keep only the last one; common headings ("Overview", "Usage", "Installation") lose real content with only an aggregate count as a hint. The comment calls it deliberate for duplicate topics, but the key carries no source, so distinct content is conflated. Fix: key on `(source, topic)` or namespace the topic with the source prefix.

**[LOW] Unreadable or zero-section files are skipped silently and their old rows go stale — CONFIRMED (re-scoped from the external HIGH)** - `line 61-65, 134-140, 167`
- `split_sections` returns `[]` on `OSError`/`UnicodeDecodeError`; the file contributes no source, so `batch_upsert(replace_all=True)` does NOT purge its old rows — the store's purge is scoped to the sources present in `rows` (store.py 145-152). The consequence is the opposite of the "durable loss" claimed: the previous rows survive, unchanged and unrefreshed, and the run prints a success summary. Fix: report unreadable files and delete their source explicitly when they are gone.

**[LOW] `path.relative_to(repo_root)` on an unresolved root — PLAUSIBLE (library callers only)** - `line 122, 135`
- `collect_files` resolves every path while `index_repo` uses its argument as-is; both in-repo callers resolve first (`main` line 180, bootstrap.py 85), so only a library caller with a symlinked/8.3 root hits the `ValueError`. Resolve at the top of `index_repo`.

## Refuted external findings
- HIGH "a previously indexed file that becomes unreadable is purged by `replace_all=True`": `RepoStore.batch_upsert` purges only the distinct `source` values present in the rows it is given, and adds before it deletes (store.py 142-219); a file that yields no rows is simply not touched. Re-scoped above.

## Fixed 2026-09-06 (remediation item 8, TDD, gated commit)
- **MEDIUM cross-file topic dedup - FIXED.** `index_repo` keys the dedup map on
  `(source, topic)`; a repeated heading inside ONE file is still last-wins, a shared heading
  across files keeps every row (the store's `replace_all` purges by source and rows carry their
  own ids, so distinct sources never collide there). Autoindex's two dedup sites got the same
  key. Test: `tests/test_autoindex_hygiene.py` "same heading in two files keeps both rows"
  (through the autoindex path; RED on the old bytes with only `docs/README/section` surviving).
- The two LOWs (silent skip of unreadable files; unresolved-root `relative_to`) stay open.
