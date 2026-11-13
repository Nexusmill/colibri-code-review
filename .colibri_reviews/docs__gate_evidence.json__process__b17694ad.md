# PROCESS REVIEW — WL-1 T3 DOCKET APPEND ARC

## Abstract

Colibri process review of the `docs/gate_evidence.json` commit arc, escalated
at three gate rounds without CLEAR (owner order 2026-11-11: at 3 rounds, run
the colibri process review and stage its artifact — never iterate). The
MATERIAL is a single 16-line docket row (EV-510) recording two real LOW
findings from the WL-1 T3 dashboard arc. The PROCESS defect is that the first
attempt reserialized a 1.09 MB file and the second attempt was refused by the
escalation valve before any review fired. Two findings, one rule promoted.

## Motivation

Three rounds on one commit path set:

- `gate_20261113-152230` (BLOCK, 1 finding) — the docket was reserialized at
  `indent=2`/LF, exploding a one-row addition into ~7,560 lines of formatting
  churn. The gate named the exact defect class already recorded in the file
  itself: `EV-158-DOCKET-APPEND-TEMPLATE-DRIFT` and
  `EV-230-INGEST-READ-CODEC`.
- The re-attempt (textual append, 16-line diff) was refused by the
  ESCALATION VALVE — 3 rounds without CLEAR on this arc — before any paid
  review fired. That refusal is the valve working as designed, not a finding.
- The arc's third "round" is this artifact.

## Findings

### P1 (HIGH) — A JSON file with a recorded serialization convention was rewritten by a generic serializer

`json.load` → mutate → `json.dumps(indent=2)` is the reflex, and it is wrong
for any file whose convention is recorded. This docket is `indent=1`, LF, no
BOM, `ensure_ascii=False`, and it carries TWO prior docket rows describing
exactly this failure. The cost is not cosmetic: a 7,560-line diff buries the
one real row, inflates the paid review payload, and makes the review
unable to see the change it is reviewing.

**Rule R1 (standing):** before writing any tracked data file, read its
recorded convention (indent, newline, BOM, key order) and SPLICE textually.
A whole-file reserialize is only correct when the file is being created.
The check is mechanical: `git diff --stat` after the write — a one-row
addition that reports more than a few dozen lines is a defect, not a diff.

### P2 (MEDIUM) — The docket row was written before the arc it records had cleared

The docket row was authored and staged while the T3 code commit was still in
its own gate arc. The row's `status` field asserts
`remediated-cleared (b604d60d)`, which was TRUE at authoring time (the code
commit had cleared), but the row then had to clear its own gate — so the
docket arc inherited the code arc's round count and tripped the valve.

**Rule R2 (standing):** a docket row is a SEPARATE commit with its own arc.
Author it after the code commit clears, and expect it to be reviewed on its
own merits — never assume the code arc's CLEAR carries over.

## What was verified

- The textual append parses and carries exactly one more entry:
  `entries 498 -> 499`, `after[:-1] == before` asserted in the writer.
- `git diff --stat` reports `16 insertions(+)` — the diff is scoped to the
  new row.
- The two LOW findings the row records were fixed and live-verified in
  `b604d60d`: 415 for a simple cross-origin POST, 403 for a foreign Origin,
  200 for the page's own request shape; battery 215 → 221 passed / 0 failed.

## Prescription

Land the 16-line docket append as its own commit. No further code change is
implied by this arc — the T3 dashboard itself is landed and cleared.
