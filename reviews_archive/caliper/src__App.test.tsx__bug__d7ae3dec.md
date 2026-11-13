# Colibri bug review — src/App.test.tsx

- **file:** `E:\AI/Caliper/src/App.test.tsx` · `src/App.test.tsx`
- **mode:** bug · **reviewed:** 2026-10-24 14:09
- **model:** in-session colibri standing reviewer
- **sha256:** `d7ae3dec3da12bb97e00bff16029697156fd727432dc0ab7fd15d00f8aab8bae`
- **context pack:** full read `App.test.tsx` (32 lines, 3 symbols); `get_file_outline(App.tsx)` + prior bug review manifest entry (2026-09-05, `src/App.tsx__bug__1050686b.md`); read `vite.config.ts` to verify the stub-leak gate; `git log --since=2026-09-19 -- src/*`→no `src/` commits; repo-wide `search_ast category=all`→0 matches.

## Verdict
One LOW finding (DOM teardown only on the success path). Otherwise shippable: the WebSocket stub is contained by the config-level `unstubGlobals: true` (vite.config.ts:44), so no cross-file leak.

## Bugs & vulnerabilities
**[LOW] DOM host is removed only after a passing assertion** - `line 30`
- What: `host.remove()` runs at line 30, immediately after `expect(host.textContent).toContain("Generate")` (line 29). If the assertion throws, the `document.body.appendChild(host)` div (line 21) is never removed.
- Trigger: the "Generate" smoke assertion fails (e.g. App.tsx heading rename, or a boot regression).
- Impact: cross-test DOM pollution — the leaked `<div>` persists in `document.body` for subsequent tests in the same file and worker.
- Fix: create/append the host in a `beforeEach` and remove it in an `afterEach(() => host.remove())` so teardown is unconditional. (This is the TESTFILEHUNT-2026-09-17 "cleanup only on success path" class — rem. row 68 — which App.test.tsx was not in scope for.)

**Adversarial note (refuted, for the record):** the module-level `vi.stubGlobal("WebSocket", FakeSocket)` (line 17) was initially flagged as a stub leak, but `vite.config.ts` sets `unstubGlobals: true` (line 44, verbatim: "stubs unwind on every exit"), so the global unwinds after the test and never reaches other files. Not a defect.

## Missing safeguards / coverage gaps (LOW — information only)
- Single smoke test for the app shell; no assertion beyond the heading text check.