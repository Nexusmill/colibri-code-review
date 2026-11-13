# Colibri review - colibri_bounty/portfolio.py (bug, external pass)

- source: colibri_bounty/portfolio.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: e5e1386e761e043550e06e114c2b0b2bb1df490036d99c9882e6c7a0ad2d8373
- date: 2026-10-24 17:58
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: THE MONEY PATH (program-wide CEILING_USD=100 against real spend),
  the lock discipline (reserve = atomic check-and-record; every total-moving
  write under one O_EXCL lock; LedgerWriteLost; release gives back RESERVED
  headroom only), RSI-0007 directly applicable.

## Findings

### F1 [CONFIRMED mechanism, EXECUTED][RISK - latent] `release`'s in-memory clamp is DEAD CODE and the row-sum fallback over-releases, driving `total_usd` negative (ceiling bypass)
- **Where:** portfolio.py:260-305 (`SpendLedger.release`), esp. 293-297.
- **Verbatim:**
```python
            held = self._held.setdefault(label, 0.0)
            releaseable = min(usd, held) if held else min(
                usd, sum(r["usd"] for r in data["rows"]
                         if r.get("label") == label
                         and r.get("usd", 0) > 0))
```
- **Fact 1 - the clamp never runs:** `self._held` appears exactly 3 times
  repo-wide: the `{}` init (portfolio.py:137) and these two lines. `reserve`
  (359-448) and `record` (178-258) NEVER populate it. So `held` is always 0.0
  (falsy), the `min(usd, held)` clamp is dead, and the docstring's promise
  (261-265: "...tracked per label, clamped - a release can never drive the
  total negative or bypass the ceiling") is not what executes.
- **Fact 2 - the fallback ignores release rows:** it sums ALL historical
  positive rows for the label; release rows are written under
  `label + "/release"` (line 302) and are excluded. A release with no
  outstanding hold therefore gives back money that is not held.
- **Executed counterexample (probe, %TEMP%, 2026-10-24, real class):**
  `reserve("frontier/hold", 10.0)` -> True, total 10.0, `_held == {}` (the
  clamp is provably unpopulated); release #1 -> total 0.0; release #2 (NO
  outstanding hold) -> total **-10.0**; `check(105.0)` -> **True**, i.e. a
  ledger that has spent nothing would admit a $105 next spend against the
  $100 ceiling. Row trail: one +10.0 hold, two -10.0 releases.
- **Trigger / producing caller:** a `release` without a matching outstanding
  `reserve` in the same process (a second release for the same label, or a
  release from a process that never reserved). **No repo caller can produce
  this today** - `release`'s only caller is `FrontierClient.chat`
  (portfolio.py:547/558/579), always paired reserve -> release, and a reserve
  refusal raises before any release. Per the finding contract this is a
  **RISK (latent trap), not defect-level** - kept because the public API's
  own documented guard is dead, the failure direction is fail-OPEN (real
  money past CEILING_USD), and the documented cross-process flow ("the live
  entry may hold its own reservation", 534-546) makes a release-without-hold
  the natural next caller.
- **Fix direction:** populate `_held` in `reserve` on success
  (`self._held[label] = self._held.get(label, 0.0) + usd`), or make the
  fallback subtract release rows; pin with a test that release-without-hold
  never drives the total below 0 and that `check()` still refuses past the
  ceiling.

### F2 [CONFIRMED][LOW] `release` silently drops a release it cannot take the lock for - no stale reap, no signal
- **Where:** portfolio.py:273-283 (`except FileExistsError: if time.monotonic()
  > deadline: return`), versus its siblings: `record` reaps a stale lock (>30 s
  mtime) and RAISES TimeoutError at the deadline (200-225); `reserve` reaps and
  returns False loudly (390-408). `release` alone neither reaps nor signals.
- **Impact:** the whole release is dropped silently; the +est hold row stays in
  the ledger forever, so headroom (`default_call_estimate_usd = 2.0` per call)
  is silently lost and can accumulate into false BudgetExceeded refusals.
  Direction is fail-CLOSED (conservative) - which is why I record LOW where the
  reviewer said MEDIUM; the silent drop is the defect, not the direction.
- **Trigger:** a lock file present for >5 s at release time: a crashed holder's
  lock not yet reaped by an intervening reserve/record (narrow - the preceding
  reserve normally reaps first), two frontier processes with a crash between
  reserve and release, or persistent unlink/IO faults.

### F3 [CONFIRMED][LOW] `stamp_overrun` shares the same silent lock-drop shape
- **Where:** portfolio.py:328-338 (same silent `return`), 349-350
  (`except (ValueError, OSError): pass`).
- **Impact:** `ceiling_overrun` is not written when the stamp cannot take the
  lock; advisory flag only (the overrun itself stays visible in `total_usd`).
  Same trigger class as F2.

## Considered, not filed
- Two duplicated `import os` lines and a duplicated `_valid_amount` check in
  `reserve` (366-372) - harmless redundancy, no behavior.
- `_write`'s per-PID tmp naming - the gate r10 comment covers the collision
  class; no reachable defect found.

## Verification protocol (local agent, current bytes)
- Every cited line re-read fresh (portfolio.py:1-255, 255-460, 460-504,
  500-584); `_held` census by repo-wide search (3 hits, none in reserve or
  record); the `_release`-without-hold sequence EXECUTED against the real class
  (probe A), including the `check()` ceiling-bypass observation.
- `FrontierClient.chat` audited for reserve/release pairing on every path
  (one reserve, exactly one release on success and exception paths).
- Model-type 1 of 3 toward the three-model lock at this sha.
