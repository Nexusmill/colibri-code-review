# Colibri bug review — src/stores/screenStore.test.ts

- **file:** `E:\AI/Caliper/src/stores/screenStore.test.ts` · `src/stores/screenStore.test.ts`
- **mode:** bug · **reviewed:** 2026-10-24 14:09
- **model:** in-session colibri standing reviewer
- **sha256:** `c7be94c89809e6f419499d3a157902dd4d5ca7a51e4c8e4f9df2cf05389985be`
- **context pack:** `get_file_outline(screenStore.test.ts)` + full read; full read `screenStore.ts` (contract source, BUGHUNT12 `closeByPrefix`/z-order fixes closed per rem. row 49); `git log --since=2026-09-19 -- src/*`→no `src/` commits; repo-wide `search_ast category=all`→0 matches.

## Verdict
No defects. All eleven assertions were traced against `screenStore.ts` layout constants (SCREEN_W=990, SCREEN_H=455, TASKBAR_H=30, MIN_W=240, MIN_H=180) and the open/move/resize/maximize/close/closeByPrefix contracts, including the BUGHUNT12 zombie-window guard. Geometry assertions (e.g. line 59 `[990, 455-30]`, line 107 `990-g.x`, line 115 maximize fill) match the clamping math exactly.

## Bugs & vulnerabilities
(none — all prior findings remediated; no new defects surfaced)

## Missing safeguards / coverage gaps (LOW — information only)
- `assetFromOutputs` (line 13-16) implicitly relies on `pickFiles` (assetsStore) returning both `video`+`image` from `[png, mp4]`; the contract is asserted but `pickFiles` itself is not reviewed in this unit (assetsStore.ts was reviewed 2026-08-26). No defect — the toMatchObject pin is meaningful.
- `closeByPrefix` (the BUGHUNT12 delete-zombie guard) has no positive-path test here; only the window-focus/lifecycle paths are exercised. Its correctness rests on the closed remediation + the absence of a regression (git-frozen source).
