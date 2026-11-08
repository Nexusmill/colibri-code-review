# SPEC — the process-review flavor (colibri-code-review)

**PBI:** `work/colibri-code-review/process-review-flavor/pbi.md` · registered 2026-11-08T23:32:06+00:00. Owner directive 2026-11-08:
"a flavor called process-review with a specific directive and system prompt".

## Behavioral (what it does)

1. A sixth review mode `process` ("Process Review") exists in `analyzer.MODES`,
   `analyzer._PROMPTS` (keys mirror MODES exactly - the standing invariant at
   analyzer.py:116), `app.MODE_CHOICES`, and `docs/MODES.md`, selectable the same
   way the existing five are.
2. The mode reviews ONE process artifact per review unit (skill, hook, gate,
   registry, spec, rule set) against fixed criteria, hardest first:
   (a) **Verifiable artifacts** - every step produces a checkable artifact (a file
   that exists, a decidable predicate), never a claim; (b) **Real enforcement** -
   each rule names its enforcer (hook/gate/CI that DENIES) or is flagged prose;
   (c) **Fail-open vs fail-closed split** - enforcer-internal/transport errors fail
   open, invalid or missing PROCESS/REGISTRY STATE fails closed; (d) **Loop
   closure** - a claim (field set true with no artifact) cannot satisfy a step;
   (e) **Bypass accounting** - who can escape (owner only), counted, never silent;
   (f) **State/Delta separation** - requirements are State, work is Delta, plans
   cite specs, requirement changes are dated explicit amendments; (g) **Memory-free
   rounds** - every round decidable from current artifacts alone; (h) **Fast/full
   integrity** - the fast path skips ceremony, never registration; contract work
   requires the full path.
3. Output contract mirrors the family: `## Verdict`, `## Findings` worst-first
   (`[CRITICAL|HIGH|MEDIUM|LOW]`, the violated criterion, What/Trigger/Impact/Fix),
   `## Unenforced rules`, `## Missing artifacts`. The json fmt rides the existing
   `_JSON_INSTR` unchanged.
4. The console scan can include `.md`/`.json` process artifacts via the existing
   `scanner.scan(root, patterns)` pattern path (no CODE_EXT change for code scans).
5. Unknown modes still raise (existing `review_code` guard).

## Operational (substrate limits)

- Prompt constants only; no new dependency, no engine change outside the mode map.
- The template must `.format(rel=...)` cleanly - no literal braces besides `{rel}`.
- Static enrichers stay fail-soft on non-Python artifacts (existing try/except).

## Policy (invariants)

- One file per review unit (the G37 family law) - a process is reviewed
  artifact-by-artifact; cross-artifact loops are the reviewer's Verdict, not a new
  multi-file unit type.
- The prompts are in-repo IP like the other five; Langfuse/prompt-store migration
  is a separate owner decision, not v1.
- Default model/pricing ride the existing DEFAULTS; no per-mode model pin in v1.

## Definition of Done (independently checkable)

- [ ] MODES, _PROMPTS, MODE_CHOICES, docs/MODES.md carry `process`; keys mirror exactly
- [ ] `tests/test_process_mode.py` green (mirroring; prompt builds; unknown-mode raise;
      scanner patterns match .md)
- [ ] Existing tests still green
- [ ] ONE live end-to-end run on a real process artifact (the work-gate hook) with
      mode="process"; output archived under the work item
- [ ] Committed via the scoped gated driver
