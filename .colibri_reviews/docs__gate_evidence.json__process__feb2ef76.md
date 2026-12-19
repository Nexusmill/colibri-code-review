# Process retrospective - docs/gate_evidence.json docket arc (2026-12-19)

- **Mode:** process (the 3-round escalation, owner order 2026-11-11)
- **Unit:** docs/gate_evidence.json (+ companion human view GATE_EVIDENCE_DOCKET.md)
- **sha8 derivation:** first 8 hex of sha256 over the unit string 'docs/gate_evidence.json';
  detection is __process__ pattern-based per the arc document
  (adversary-gate__adversary_gate.py__process__b06a87eb: 'Valve: a staged __process__ artifact
  resets the arc it overlaps').
- **Context pack:** gate round gate_20261219-142716 (tier-2 @preset/gate-haiku-55, MEDIUM BLOCK,
  response_sha256 e4c4ec79735b63fd470f17ec1d1e054ccc50573c7aa9b277eb251051519dc5da); escalation
  refusal trace check=86f3d7e84ac54363b86a14c38d72f864 (recurrence-screen 0, secret-prescan 0,
  docscan 0 - all deterministic layers clean); docket rows
  work-sampled-audit-basalt-disk-retention-queue-mismatch,
  work-sampled-audit-basalt-1mx1-queue-mismatch, work-adjudication-basalt-docket-selfcatch
  (worktree bytes at refusal); parse-gate evidence (Nexusmill junk/parse_docket.py: PARSE_OK,
  entries 621, all three ids present exactly once); live config measurement
  %LOCALAPPDATA%/Win5080/basalt-*.json 2026-12-19 (1mx2=14336, 1mx1=14336, 500x4=8192,
  500x1=12288).

## The arc

| Round | Verdict | Material | Class |
|---|---|---|---|
| A1 (attempt 1) | BLOCK (MEDIUM, tier-2 @preset/gate-haiku-55, gate_20261219-142716) | Evidence contradiction across the two new docket entries: the same 1mx2 queue value cited from two different store rows (13312 via the ac86b8fa fix row; 14336 via the later APPLIED row) with no supersession stated; the pbi Corrections note could propagate a stale value as verified | Real finding; author-caught; no rebuttal. Addressed by in-place amendment with measured supersession chain |
| A2 (attempt 2, post-amendment) | ESCALATION REQUIRED (count-based valve, no new finding) | Deterministic layers all clean (recurrence 0 / secret-prescan 0 / docscan 0); valve reports '3 rounds without CLEAR on this arc' | Procedural stop; this artifact is the release material. Count anomaly recorded as an observation in Diagnosis P3 |

## Diagnosis

**P1 - adjudication-text contradiction (real, agent-authored).** The first version of the two docket
entries each cited a different store row as authoritative for the same 1mx2
conversation-cache-disk-queue-mib value without stating which supersedes. Fixed: measured
supersession chain recorded in place (covenant: rows never deleted, amendments in place with
evidence): 12288 (pbi table, stale) -> 13312 (ac86b8fa window; truthful for disk-retention's
verification, closed 2026-12-16T10:45:00Z) -> 14336 (later same-day APPLIED row, closed
2026-12-16T11:50:00Z; deployed value measured live 2026-12-19). Companion pbi notes amended in the
work repo as tranches 53f4362 + 5c62aa3.

**P2 - JSON append defect (real, agent-authored, caught pre-commit).** The first docket append placed
the sibling-entry comma directly after the previous entry's source value; the anchor consumed that
entry's closing brace without re-emitting it. The Python parse gate caught it at char 1277180
('Expecting property name enclosed in double quotes', line 9165 col 5); repaired byte-exact via
safe_replace; post-repair PARSE_OK (entries 620, then 621 with the self-catch row). Lesson reinforced:
byte-stability is not validity - parse-gate every structural edit before commit. No malformed bytes
ever entered a commit.

**P3 - round-count observation (not a claim).** This session made two commit attempts on this arc and
exactly one paid review round fired (A1's tier-2 BLOCK); A2's trace shows the escalation without a
new review attempt. The valve message reports '3 rounds'. This mechanism has documented historical
false-escalation classes: the r11 two-process seam double-count (adversary-gate__adversary_gate.py
__process__3ec197a9: 'two invocations of one round -> rounds = 2') and the legacy clearance-row
identity gap (same artifact). Whether this count includes pre-session arc state for the same file
set or a seam re-count is gate-side investigation; recorded here as an observation only. The docket's
own bytes carry no A2 finding - the deterministic layers were clean and tier-2 did not re-run.

## Valve statement

This artifact is process-retrospective release material under owner order 2026-11-11. It is **not** a
clearance, binds no verdict, and carries no colibri manifest row (H-tranche self-issuance lesson).
The staged docket bytes remain subject to whatever review the next attempt fires. G43 adjustments
logged this session (REPO_MEM_LOGGED store=colibri-code-review; store=work for the pbi tranches).
