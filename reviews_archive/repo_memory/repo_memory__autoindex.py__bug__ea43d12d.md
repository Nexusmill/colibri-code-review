# Colibri review — repo_memory/autoindex.py (bug)

- source: `C:\Users\User\source\repos\repo-memory\repo_memory\autoindex.py`
- model: claude-fable-5-1 (in-session Phase-3 gate over the external raw z-ai/glm-5.3-flash review, `.colibri_reviews/_external_raw/repomem__autoindex.py__glm-5.3-flash.md`, run 2026-09-02 at sha `b7c82293e630edc2…`)
- sha256: `ea43d12d9723a16344e8ff3246967ccf42ce97fcece8a65c96a9e1e3d314a742` (current bytes at dispatch, 2026-09-05; CHANGED since the raw: fix commit 46b0ba4 (2026-09-02, 'autoindex opt-out purge + hub retry', +36/-.. lines) landed the same day the review ran.)
- date: 2026-09-05
- mode: bug
- context pack: current bytes read end to end; jCodemunch/call-site lookups on this repo; `git log -S` for the fix commits cited below; the raw review; the repo's existing `.colibri_reviews/_manifest.json` (no prior bug-mode record for this file). Every external finding re-traced against the cited lines (Phase 3): CONFIRMED / PLAUSIBLE kept, fixed-since-raw ones recorded verified-stale with their commit, refuted ones listed with the reason (G35: neither class is ever re-fixed).

## Verdict
Both external HIGHs and two of the MEDIUMs were fixed in 46b0ba4 before this gate ran; what remains open is a non-atomic registry write and two stale-row gaps.

## Verified-stale external findings (fixed on disk — G35: never re-fix)
- HIGH #1 docs opt-out purges the store — FIXED 46b0ba4: `docs_wanted` gates both `changed` and `removed` (line 243-247) with the comment stating exactly this failure.
- HIGH #2 hub mirror failure persisted as success — FIXED 46b0ba4: failed slugs are dropped from the persisted fingerprint (`hub_failed`, line 295-326) so the next sync retries.
- MEDIUM #3 `reviews: false` freezes change detection — FIXED 46b0ba4: the review block is gated on `_wants(config, "reviews")` (line 274), so an opted-out repo neither rebuilds nor freezes.
- LOW #8 import-time `int()` on the env var — FIXED 46b0ba4: `_int_env` (line 39-49) falls back to the default with a stderr note.

## Bugs & vulnerabilities (still open on current bytes)
**[MEDIUM] `register()` is an unlocked, non-atomic read-modify-write — CONFIRMED** - `line 159-171`
- `load_registry` → mutate → plain `write_text`. Concurrent server starts lose entries (last writer wins); a crash mid-write leaves truncated JSON that `load_registry` swallows into `{}` (152-156), after which the next `register()` persists a one-entry registry. `_hub_fingerprint` (174-195) then silently stops seeing those repos. Fix: temp file + `os.replace`, and re-read-and-merge under a lock; log loudly on a parse failure instead of starting over.

**[MEDIUM] A changed docs file that yields zero sections keeps its stale rows — CONFIRMED** - `line 249-263`
- `rows` carries only sources that still produce sections, and `batch_upsert(replace_all=True)` purges only the sources present in `rows` (store.py 145-152, 195-207); nothing calls `delete_source` for a changed file that now yields nothing, and the new stamp is saved, so the old rows are served until the file changes again. Fix: `delete_source(f"docs/{stem}/section")` for every changed file absent from `rows`.

**[MEDIUM] `colibri/<mode>` rows are deleted only when the whole reviews directory vanishes — CONFIRMED** - `line 274-287`
- Removing one mode's records rebuilds the surviving modes but never deletes the absent mode's source. Fix: diff the rebuilt `colibri/...` sources against `store.source_breakdown_full()` and delete the difference.

**[LOW] `--force` disables the cleanup a normal sync performs — CONFIRMED** - `line 234, 281`
- `previous = {}` when forced, so `prev_reviews` is falsy and the delete branch can never run; the "rebuild everything" path is weaker than a normal sync for cleanup.

**[LOW] Config booleans coerced by truthiness — CONFIRMED** - `line 107, 137`
- `"docs": "false"` (a string) reads as enabled.

**[LOW] No serialisation around `sync` — PLAUSIBLE** - `line 350-355`
- `maybe_sync`'s throttle is check-then-act; two concurrent read tools can both run a full sync against one LanceDB table. Unverified whether LanceDB tolerates the interleaved add/delete; a per-`db_path` lock closes it either way.

## Fixed 2026-09-06 (remediation item 8, TDD, gated commit)
- **MEDIUM `register()` non-atomic - FIXED.** Read-merge-write under a module lock, written
  temp-then-`os.replace`; a registry that exists but does not parse is preserved beside the new
  one as `_registry.json.corrupt-<ts>` and logged, never silently swallowed into `{}`
  (`_read_registry_strict` distinguishes absent / empty / unreadable; `load_registry` keeps its
  lenient contract for the readers). The lock is in-process: two SERVER PROCESSES still race on
  the read-merge window (the replace itself is atomic, so no truncated file can result) - stated
  here, not hidden.
- **MEDIUM changed doc with zero sections keeps stale rows - FIXED, and the stem collision
  underneath it with it.** **Gate round 1 (grok, 11:23) caught the first cut:** sources are
  keyed by STEM (`docs/<stem>/section`), so `README.md` and `docs/README.md` share one, and an
  unguarded `delete_source` on a zero-section edit purged the unchanged sibling's rows. Tracing
  it further: the collision is older than the delete - `batch_upsert(replace_all=True)` purges
  the WHOLE shared source, so rebuilding one file alone already dropped its sibling's rows (a
  RED check showed README.md's row gone the moment docs/README.md was indexed), and the
  removed-file loop purged the sibling on a delete. Fix: the docs block groups by stem - every
  current file of an affected stem (changed or removed) is rebuilt together, and a source is
  dropped only when no current file of that stem yields sections. Three checks: emptying one
  same-stem file keeps the other's rows AND drops the emptied file's own stale rows; deleting
  one same-stem file keeps the other's rows.
- **MEDIUM `colibri/<mode>` rows deleted only when the whole directory vanishes - FIXED.** After
  the reviews upsert, colibri sources in `store.source_breakdown_full()` that the rebuilt rows do
  not carry are deleted (logged per source).
- **Cross-file topic collapse (recorded on indexer.py, same shape here at the two dedup sites) -
  FIXED.** Both dedup maps key on `(source, topic)`.
- Tests: `tests/test_autoindex_hygiene.py` (script idiom of `tests/test_autoindex.py`): same
  heading in two files keeps both rows; edited doc with no sections drops its rows; removing one
  review mode drops that mode's rows; corrupt registry preserved + logged, no temp file left,
  second register merges - five checks RED on the old bytes, plus the same-stem checks RED on
  the round-1 bytes; ALL PASS now, alongside every existing script.
- Still open: `--force` disables cleanup, truthiness-coerced config booleans, `sync` not
  serialised across processes (PLAUSIBLE).
