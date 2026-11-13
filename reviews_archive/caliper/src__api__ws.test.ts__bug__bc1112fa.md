# Colibri bug review — src/api/ws.test.ts

- **file:** `E:\AI\Caliper\src/api/ws.test.ts` · `src/api/ws.test.ts`
- **mode:** bug · **reviewed:** 2026-10-24 14:09
- **model:** in-session colibri standing reviewer
- **sha256:** `bc1112fa70cf8e8101aa881c06f42e84c94a455324c6879696b4afa8ca31be19`
- **context pack:** `get_file_outline(ws.test.ts)` + `get_file_outline(ws.ts)` + `find_references(parseWsMessage)`→1 named ref; repo-wide `search_ast category=all`→0 preset matches; `git log --since=2026-09-19 -- src/*`→no `src/` commits (only the Oct-17 ZCode arming layer touched `.githooks/`/`zcode()/tests/test_zcode_twin.py`); `docs/remediation_manifest.md` consulted — the three ws.ts defects this suite regresses (BUGHUNT10 null-output coercion; BUGHUNT11 `node_id` key; scan-ladder interruption normalizer) are all **closed**.

## Verdict
No defects. The suite is a faithful, line-by-line-verified regression net for the three remediated HIGHs in `src/api/ws.ts`. Every assertion was traced against current source bytes (`parseWsMessage` ws.ts:6-63, `ComfySocket.connect/close` ws.ts:78-126) and matches. Stub hygiene is sound: vitest config `unstubGlobals: true` (rem. row 70) plus the explicit `vi.unstubAllGlobals()` calls.

## Bugs & vulnerabilities
(none — all prior findings remediated; no new defects surfaced)

## Missing safeguards / coverage gaps (LOW — information only, not defects)
- `parseWsMessage`'s `execution_start` / `executing` branches reject non-string `prompt_id`, but no case feeds a non-string — coverage gap only.
- The `ComfySocket` fake never dispatches a synthetic `onmessage`, so `parseWsMessage` dispatch via `onmessage` (ws.ts:102) is not exercised here.
- The three prior `parseWsMessage` regressions are pinned, but the `progress` invalid-value path (ws.ts:25-26 returns `null` for non-finite / `max<=0`) is untested.
