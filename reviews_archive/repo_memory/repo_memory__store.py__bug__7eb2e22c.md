# Colibri review — repo_memory/store.py (bug)

- **Source:** `C:\Users\User\source\repos\repo-memory\repo_memory\store.py`
- **Model:** claude-fable-5 (in-session), gating GLM-5.3-flash findings
- **sha256:** `7eb2e22cc3457c32b52fc226e3828c20af4df3de85374fbc29d9d580bda0af54` (GLM reviewed the same bytes)
- **Date:** 2026-09-02 · **Mode:** bug
- **Context:** the LanceDB-backed durable memory store; silent record loss is the top severity class for this repo. Canonical-shape handling honored.

## Verdict
One HIGH data-loss (non-atomic delete-then-add) plus a filter-injection and two silent-failure MEDIUMs; the escaping in the write paths is otherwise careful.

## Bugs & vulnerabilities

**[HIGH] Non-atomic delete-then-add loses a record if `add` fails** — `upsert` (`table.delete(topic=…)` then `table.add([row])`), and `batch_upsert`'s purge-then-add — CONFIRMED (read)
- `upsert` deletes the topic's existing row, then `table.add([row])`. If `add` raises (disk full, lock, schema/vector error, crash between the two) the old row is already gone and the new one never lands — permanent silent loss of a durable memory record. `batch_upsert` loses the whole purge set the same way.
- Fix: add-first-then-delete-stale (`delete "topic=… AND id != new_id"`), or a merge-insert/`update` if the LanceDB version supports it.

**[MEDIUM] `upsert`/`batch_upsert` swallow delete failures (`except Exception: pass`) → duplicate rows, contract violation** — CONFIRMED (read, `upsert`)
- The delete is wrapped in `except Exception: pass`; the `add` runs regardless, so a failed delete leaves the old row AND adds a new one — `query` returns stale+fresh indistinguishably, silently. Fix: don't swallow; on delete failure drop the row from the add batch or raise, and log.

**[MEDIUM] Unescaped f-string interpolation in `query`'s category filter** — `q.where(f"category = '{category}'")` — PLAUSIBLE (per GLM; every other write path here doubles quotes, this one doesn't). A category with a `'` breaks/injects the filter; category text comes from review-archive parsing (repo-controlled, not trusted). Fix: `category.replace("'","''")`.

**[MEDIUM] `query`'s outer `except Exception: return []` makes a broken store look empty** — PLAUSIBLE (per GLM). A corrupt index / SQL error / embedder failure is indistinguishable from "no matches" — silent read failure on a durable archive. Fix: catch only "no such table"; log the rest.

## Missing safeguards
- Lazy `_embedder` init is not thread-safe (LOW, per GLM — benign double-construct); duplicate topics within one `batch_upsert` batch are all inserted (LOW). Both worth closing given the MCP server dispatches tools on a thread pool.
