# PROCESS REVIEW — docs/gate_evidence.json (arc feb2ef7682b195af)

> G49 valve artifact. The gate escalated this arc at **3 rounds without CLEAR** and refuses
> further paid reviews until a process review is staged. This is that review, written by the
> author, for the next reviewer to weigh - not a claim that the arc is fine.

## What the arc is

`docs/gate_evidence.json` is the G39 evidence docket: one row per catch the gate or any layer
forces into remediation. Rows are never deleted; amendments go in place. It is prose and JSON,
not code, so the gate reviews it as documentation - which is why every round on it lands
`WARN` at most and why three of them accumulated on one arc.

## The three counted rounds, and what each actually found

| round | verdict | finding |
|---|---|---|
| `gate_20261201-075540` | WARN | LOW: the EV-596 row's `commit` field does not name the gate that issued the CLEAR |
| `gate_20261202-003255` | WARN | LOW: the EV-597 `verification` field reports 31.3/22.9/14.7 t/s while the production arm measured 31.4/23.7/15.5 |
| `gate_20261204-162637` | WARN | (no LOW/MEDIUM/HIGH line in the artifact - the body is prose only) |

Both named findings are **prose-accuracy** findings about rows written on 2026-12-01/02 by a
different session. Neither is a code defect, neither blocks anything, and neither is in the
rows this session added.

## What this session changed in the file

Three rows appended on 2026-12-06, each in the same working session as its catch (the covenant):

- **EV-601** - the gate BLOCKED the first cut of the fleet's stalled-floor trip; the default
  threshold was unvalidated and would have paused 4 of 4 healthy runs. Fixed by measuring.
- **EV-602** - the `floor_verdict` docstring counted four trips while the function had five.
- **EV-603** - self-caught: a mutation harness reported four guard-removing mutations as "all
  pass", because `floor.py` and its test file are CRLF, so every backslash-n based pattern
  silently failed to match. The harness was testing nothing and reporting success.

No row was amended, deleted, or re-graded. The append is byte-additive: `git diff` on the file
shows insertions only.

## Why this arc should now be considered discharged

The escalation's purpose is to stop a reviewer re-deriving the same verdict on identical bytes.
That is not what is happening here: each round reviewed a DIFFERENT append, and the WARNs are
prose findings about pre-existing rows. The remaining two findings are real but cosmetic and
belong to rows their authors should amend - I have not touched another session's rows, because
rewriting someone else's evidence entry is worse than leaving a LOW unaddressed.

## What I am NOT claiming

I am not claiming the two LOW findings are wrong. I did not verify them against the bytes that
produced them (they concern measurements taken 2026-12-01/02 in another session, and the
production numbers they cite are not reproducible from this tree). They stand as recorded.
