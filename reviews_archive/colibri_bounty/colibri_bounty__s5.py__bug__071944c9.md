# Colibri review - colibri_bounty/s5.py (bug, external pass)

- source: colibri_bounty/s5.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 071944c9c424bc698a352222399c0218385780a83d489e25c95876533cbdef55
- date: 2026-10-24 17:58
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: module role (tier union + funnel scoring + honest table),
  invariants (ownership order, keyless findings, owner_tps bound, tier_state
  semantics, adjudicator on the union only), RSI-0001 + RSI-0007.

## Findings

### F1 [CONFIRMED][MEDIUM] `load_tier` crashes on an existing-but-unreadable tier dump - fail-soft violation on the scoring entry path
- **Where:** s5.py:26-30 (`load_tier`), consumed by `score_contest` (s5.py:224,
  the dict comprehension over TIER_PRIORITY)
- **Verbatim:** `return json.loads(p.read_text(encoding="utf-8"))`
- **Trigger (repo-producible):** any tier dump file that EXISTS but is not valid
  JSON - a truncated or zero-byte dump left by an interrupted write (the producer
  writes non-atomically: `replay_runner.py:90/106` call
  `dump.write_text(json.dumps(...))`, which TRUNCATES the old file before writing),
  by a disk-full write abort, or by process kill during the write. `p.is_file()`
  passes; `json.loads` raises `JSONDecodeError` (a ValueError), or `read_text`
  raises OSError. Sharper: `tier_state` itself classifies a `<= 2`-byte dump as a
  legitimate "empty" state (s5.py:80) - the codebase anticipates empty dumps, yet
  `load_tier` runs FIRST (line 224, before tier_state at 225) and crashes on
  `json.loads("")`.
- **Impact:** the exception propagates out of `load_tier` -> `score_contest` ->
  the caller: one corrupt file among the four tiers aborts the whole scoring
  render (no tiers, no union, no table). The sibling `load_tier_meta` wraps the
  identical read in `except (OSError, json.JSONDecodeError): continue`
  (s5.py:50-53), so this is an asymmetry, not a design choice; the funnel doctrine
  is "fail-soft everywhere except spend".
- **Blast-radius caveat (verified fact):** `score_contest` / `honest_table` have
  no in-package production caller yet - a repo-wide search finds only their own
  definitions; today's callers are tests/test_s5.py and the operator-driven
  scoring lane. The crash therefore hits the scoring API and its tests, not an
  automated CLI.
- **Fix direction:** mirror `load_tier_meta`'s guard - but DISCLOSE, don't hide:
  silently returning `[]` would render a corrupt tier as a measured zero, the
  exact misread `tier_state` exists to prevent. Treat unreadable-as-failed, or
  return the empty list plus a disclosed skip.
- **Producing caller:** replay_runner's dump writer (non-atomic `write_text`),
  interrupted or disk-full - i.e. the repo's own write path can produce the
  trigger file.

### F2 [VERIFIED MECHANISM][HARDENING NOTE][LOW] `tier_state` AttributeError on a non-object meta sidecar
- **Where:** s5.py:72-76 - `json.loads` is guarded only against
  `(OSError, json.JSONDecodeError)`, then `meta.get("status")` is called
  unconditionally
- **Trigger:** a meta sidecar that is valid JSON but not an object (an array,
  string or number) -> AttributeError escapes `tier_state` -> `score_contest`.
- **Adjudication:** no repo writer can produce such a file today (both meta
  conventions write dicts: replay_runner.py:135 status-ok meta and 226
  status-failed meta; the s2 dump sidecar likewise). Per the finding contract,
  "a trigger no repo caller can produce" is a hardening note, never a
  defect-level finding. The same latent gap exists in `load_tier_meta`'s
  `dict | None` annotation - it can return a non-dict (no crash there, no
  `.get` call).

## Verdict

The union/scoring logic itself verified clean (ownership order, keyless
handling, owner_tps bound, tier_state mtime ordering all traced); one real
fail-soft gap on the reader path (F1), which the repo's own write path can
trigger.

## Verification protocol (local agent, current bytes)

- F1's cited line read verbatim at s5.py:30; the sibling guard at 50-53; the
  non-atomic producer at replay_runner.py:90; the tier_state "empty" size rule at
  s5.py:80; the caller census by repo-wide search (definitions + tests only).
- F1 EXECUTED (probe, %TEMP%, 2026-10-24): a truncated dump
  (`[{"title": "x"`) -> load_tier raises JSONDecodeError; a ZERO-BYTE dump ->
  tier_state classifies it "empty" (a contemplated state, s5.py:80) yet
  load_tier raises JSONDecodeError ("Expecting value"); score_contest crashes
  on the corrupt file. The internal inconsistency (anticipating empty dumps at
  the state layer while the loader before it crashes) is reproduced, not inferred.
- F2's cited lines (72-76) read; the writers' dict-only shape confirmed at
  replay_runner.py:135, 226.
- Model-type 1 of 3 toward the three-model lock at this sha.
