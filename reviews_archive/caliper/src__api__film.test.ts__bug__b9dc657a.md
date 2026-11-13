# Colibri bug review — src/api/film.test.ts

- **file:** `E:\AI/Caliper/src/api/film.test.ts` · `src/api/film.test.ts`
- **mode:** bug · **reviewed:** 2026-10-24 14:09
- **model:** in-session colibri standing reviewer
- **sha256:** `b9dc657ae99bc6ada10a5a5b80529a97bc422f5699e604da3ef08c3afae73fd7`
- **context pack:** `get_file_outline(film.test.ts)` + read full source `film.test.ts`; `get_file_outline(film.ts)` + read full source `film.ts` (the three GET wrappers + `post`); repo-wide `search_ast category=all`→0 matches; `git log --since=2026-09-19 -- src/*`→no `src/` commits; remediation manifest consulted — BUGHUNT11 error-truth fixes in `film.ts` (filmList/autopilotList/autopilotStatus/filmBatteryStatus must reject error bodies instead of resolving empty) all **closed** and pinned here.

## Verdict
No defects. Asserts the exact BUGHUNT11 error-truth contract: each GET wrapper rejects with the server's own error string on a 4xx/5xx and resolves on a clean 200. Every case was traced line-by-line against `film.ts:64-323` and matches.

## Bugs & vulnerabilities
(none — all prior findings remediated; no new defects surfaced)

## Missing safeguards / coverage gaps (LOW — information only)
- The `filmBatteryStatus` describe (lines 41-60) has no `afterEach` — each test stubs and `vi.unstubAllGlobals()` inline. If a future test is appended that throws before its manual unstub, a `fetch` leak could reach the next test until config `unstubGlobals` resets it (mitigated, but inconsistent with the `film GET error truth` describe's `afterEach`). Recommend unifying on `afterEach(() => vi.unstubAllGlobals())`.
- No positive-path coverage of `autopilotList` with `notes` absent (the `...(data.notes ? {notes} : {})` branch, film.ts:123) — minor.
