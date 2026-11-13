# Colibri bug review — src/bundles/schema.test.ts

- **file:** `E:\AI/Caliper/src/bundles/schema.test.ts` · `src/bundles/schema.test.ts`
- **mode:** bug · **reviewed:** 2026-10-24 14:09
- **model:** in-session colibri standing reviewer
- **sha256:** `9c5634de5c975a600291f6c99a1d00435fa203c3501bfbbf943a93291bd5aa8d`
- **context pack:** `get_file_outline(schema.test.ts)` + read full source `schema.test.ts`; `get_file_outline(schema.ts)` + read full source `schema.ts` + `constraints.ts` (the `parseDetent` contract the tests assert on); repo-wide `search_ast category=all`→0 matches; `git log --since=2026-09-19 -- src/*`→no `src/` commits; remediation manifest consulted — `schema.ts` BUGHUNT10/BUGHUNT11 findings (silent vocabulary-migration discard, off-detent `frames_max`, grid adoption gate, `framesMax` floor) all **closed** and these tests pin them.

## Verdict
One LOW finding (stale test description). Otherwise shippable: every assertion was verified against `schema.ts` + `constraints.ts` bytes, including the `parseDetent` rejection semantics for `"4n"`, `"8n"`, `"0n+1"`, `"-2n+1"`, `"8n+"` (all correctly return `null`).

## Bugs & vulnerabilities
**[LOW] Stale test description — `withIds` is NOT slugged** - `line 302`
- What: the test reads "withIds assigns slugged unique ids from names", but `withIds` (schema.ts:73-85) keeps the display name VERBATIM and only appends `-2` for uniqueness — there is no slug transform. The assertions (lines 308-309) correctly check the verbatim id `"My Fancy Bundle!"` and suffix `"My Fancy Bundle!-2"`, so the test passes and guards the real behavior; only the prose lies.
- Trigger: a future maintainer reading the name assumes a slug exists and writes code depending on it.
- Fix: rename to "withIds assigns verbatim unique ids from names" (comment-only; assertions are correct and should not change).

## Missing safeguards / coverage gaps (LOW — information only)
- Line 62-69: `frames_max = 96` on an LTX bundle (`8n+1` detent) is itself off-detent, so the "defaults above frames_max" assertion also fires the detent-off issue — the test cannot isolate the single intended path (a real `frames_max=89` would isolate it). Test still passes but gives false confidence if the `d.defaults.frames > frames_max` guard (schema.ts:230) alone were removed.
- `withFactoryConstraints` idempotency (line 155) is pinned; the `merge-floors-to-positive` pathological-detent guard (schema.ts:65-66 `Math.max`) is pinned via line 240-241. No gaps in the critical regressions.
