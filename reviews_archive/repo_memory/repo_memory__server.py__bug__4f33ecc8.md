# Colibri review — repo_memory/server.py (bug)

- source: `C:\Users\User\source\repos\repo-memory\repo_memory\server.py`
- model: claude-fable-5-1 (in-session Phase-3 gate over the external raw z-ai/glm-5.3-flash review, `.colibri_reviews/_external_raw/repomem__server.py__glm-5.3-flash.md`, run 2026-09-02 at sha `af25b1547fd853e8…`)
- sha256: `4f33ecc8c3581ffa550dfc5e26a47e627209ec0b0b18ac854e6a381ec9d9b930` (current bytes at dispatch, 2026-09-05; CHANGED since the raw: fix commit 30b4bd9 (2026-09-02, 'READONLY freezes auto-index too; recent() reports clamped window').)
- date: 2026-09-05
- mode: bug
- context pack: current bytes read end to end; jCodemunch/call-site lookups on this repo; `git log -S` for the fix commits cited below; the raw review; the repo's existing `.colibri_reviews/_manifest.json` (no prior bug-mode record for this file). Every external finding re-traced against the cited lines (Phase 3): CONFIRMED / PLAUSIBLE kept, fixed-since-raw ones recorded verified-stale with their commit, refuted ones listed with the reason (G35: neither class is ever re-fixed).

## Verdict
Two externals fixed in 30b4bd9, one refuted against the MCP transport's own source; one honest LOW remains and one concurrency PLAUSIBLE.

## Verified-stale external findings (fixed on disk — G35: never re-fix)
- MEDIUM #3 `REPO_MEMORY_READONLY=1` did not stop auto-index writes — FIXED 30b4bd9: startup sync and `_refresh` are both gated on `READONLY` (line 72-75, 94).
- LOW #6 `memory_recent` header reported the raw `days` — FIXED 30b4bd9: the clamped value is used in both the query and the header (line 198, 202).
- MEDIUM #1 `_refresh` does not swallow failures — the contract HOLDS on current bytes: `autoindex.maybe_sync` wraps `sync` in `try/except` and returns an error dict (autoindex.py 354-358, present since 072d7a9), so nothing propagates out of the read tools. Recorded verified-stale rather than refuted because the guard lives in the callee the reviewer did not have in scope.

## Bugs & vulnerabilities (still open on current bytes)
**[LOW] Embedder "degrade" path degrades nothing — CONFIRMED** - `line 62-67`
- After a warm-up failure the server starts, then the first `memory_search` re-enters `get_embedder()` inside `STORE.query` and raises inside the tool; FastMCP returns a tool error rather than crashing, but the comment overpromises. Set a flag and return a readable "search unavailable" message.

**[LOW] Unsynchronised `STORE` across worker threads — PLAUSIBLE** - `line 179-181, 199-201, 245-253`
- FastMCP dispatches sync tools on a thread pool; `maybe_sync`'s throttle is check-then-act (autoindex.py 350-352) and nothing serialises `STORE.upsert` against a concurrent index sync. LanceDB's tolerance of interleaved add/delete on one table was not verified here; a single lock around `_refresh` and `upsert` is cheap.

## Refuted external findings
- MEDIUM #2 "`redirect_stdout(sys.stderr)` on worker threads diverts protocol frames": the MCP stdio transport captures `sys.stdout.buffer` into its own `TextIOWrapper` when `stdio_server()` starts (`.venv/Lib/site-packages/mcp/server/stdio.py:49`), so rebinding `sys.stdout` later cannot touch the frames it writes; the redirect only affects library `print` calls, which is its purpose.
