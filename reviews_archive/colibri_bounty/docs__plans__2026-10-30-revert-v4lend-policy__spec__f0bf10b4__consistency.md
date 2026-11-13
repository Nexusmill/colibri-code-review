# Spec review — policy doc vs properties module + report module (consistency evaluation)

- Source: `docs/plans/2026-10-30-revert-v4lend-policy.md` (expectations unit)
- Cross-units: `colibri_bounty/events/revert-v4lend.yaml` · `colibri_bounty/event_profile.py` · `colibri_bounty/report_writer.py` · `event_triage.py` / `contest_run.py` / `hound_adapter.py` (enforcement context)
- Model: in-session GLM-5.3 (colibri-review skill, spec mode) · sha256(policy doc) = `f0bf10b4ba3c2e0cddd5c630659e0fd8aaa40bb1be55d48782d7aa3a581ce05d` · 2026-10-30
- Context pack: jCodemunch outlines + symbol sources (all units, current bytes, index refreshed 2026-10-30T01:34); consumer searches (`required_elements`, `mission_mode`, `max_reward` refs, adapter severity path); YAML + policy doc read in full.

## Verdict

The three artifacts are **substantively consistent on scope, facts, severities, PoC rule, and report shape** — but there is **one CONFIRMED policy-vs-pipeline contradiction (Critical-class findings are dropped while the policy expects them to ship)**, two CONFIRMED overstatements in the enforcement map, and a duplicated-source drift trap in the report gate. The pre-run in flight is unaffected by any of these except F1 (which only fires if hound emits a `critical`-class finding).

## Findings (worst first)

**[HIGH] F1 — Critical-class findings are silently dropped; policy Do #2 expects them to ship.**
- Policy clause (Do #2, lines 59-61): "Every **Critical**/High/Medium finding ships with a COMPILING coded PoC".
- Code path: `hound_adapter.py:31-36` SEVERITY_MAP anticipates raw `"critical"`; `hound_adapter.py:135` ships `severity_raw`; `contest_run.py:240-242` restores the RAW class onto `severity` right before `apply_event_triage`; `event_triage.py:104-107` drops anything `profile.rewarded(sev)` rejects; YAML `rewarded_severities: [High, Medium]` → raw `critical`/`Critical` is dropped pre-PoC with "severity not rewarded".
- Trigger: hound rates a finding `critical` (a class the adapter explicitly maps, so it is anticipated input).
- Impact: the highest-value finding class is discarded before PoC spend — directly contradicts the policy's expectation that Critical findings ship.
- Fix direction (smallest edit): at the restore site or in the profile, fold raw `critical` → `High` for this High/Medium-only event (judges grade substance anyway); or add `Critical` to `rewarded_severities` if the event page has a Critical tier (it does not per the live read). TDD: one red test feeding a `critical` raw finding through contest_run's gating step.

**[MEDIUM] F2 — The policy's "consumed by report_writer" claim is false; YAML `report:` and `severity_rewards` blocks are decorative.**
- Policy clause (Abstract, lines 8-10): the machine-bound subset "lives in `revert-v4lend.yaml` … consumed by `event_profile` / `event_triage` / `report_writer` / `contest_run`".
- Code: `required_elements` has ZERO code consumers (repo-wide search: only the YAML and the modules plan doc); `report_writer.py:43-44` hardcodes `_REQUIRED_FINDING_FIELDS`; `max_reward` has zero references, so `severity_rewards` (High: 10000 / Medium: 3000) is inert.
- Today the hardcoded list and the YAML list agree element-for-element (verified), so behavior is correct — but editing the YAML changes nothing: single-source-of-truth is claimed, not real. Drift trap (G45 parity class).
- Sub-note (PLAUSIBLE, needs the live page): `10000/3000` numerically echoes the 10/3 POINT system ×1000; the policy records no per-severity dollar caps. If it is a points conflation it is inert but misleading.

**[MEDIUM] F3 — Don't #4 (four AUDIT-ACCEPTED behaviors) has no functional machine gate; the enforcement map overstates.**
- Policy clause (enforcement map, line 120): "Invalid classes / caps (incl. the new MEV/centralization/**audit-accepted** markers) | `event_triage` substring gates"; Don't #4 (lines 83-90).
- Code: the `audit-accepted` marker (YAML:60) is a SUBSTRING matcher — it only drops findings whose own text contains "audit-accepted". A finding describing the behavior ("swaps have no amountOutMin floor…") matches nothing; the named markers and both prose behaviors ride `not_looking_for` (YAML:47-50) = mission prose only.
- Impact: all four classes pass triage; the real defenses are mission steering + the manual haiku/fusion stack. The map row is literally true, functionally overstated.

**[LOW] F4 — "off-chain" exclusion has no substring marker** (Don't #3): `invalid_classes` has `frontend` only; "off-chain" lives in `not_looking_for` prose (YAML:45).

**[LOW] F5 — Dup-scoring worked examples contradict the stated formula, in BOTH the policy doc and the YAML notes.**
- Both state `Points = Full / (1 + 0.8 × (n−1))` AND "2 dups = 4.5 pts each, 3 dups = 2.7 pts each (High)". The formula yields 5.56 and 3.85. Pure arithmetic. Informational (notes unconsumed) but the crowding economics line rests on it; one of formula/examples misquotes the judging page — re-verify live before relying on dup math.

**[LOW] F6 — PoC/local-fork rule exists twice:** hardcoded mission line (`event_profile.py:213-216`) vs `poc_rule.environment` data (YAML:95). Agree today; can drift.

## Verified consistent (no action)

- Scope: 49-in/9-out enumeration matches policy ↔ YAML exactly (incl. V4Oracle casing, strict vault scoping, vault/liquidation + interfaces exclusions, test/script/docs context-only).
- Event facts: URL, dates 10-06→11-03, commit f6d0fb4…, KYC, deposit, 4,091 findings — identical across doc/YAML (and clone verified this session).
- Rewarded severities High/Medium, $0 Low/Info: `rewarded_severities` + triage severity gate + adapter raw-restore ⇒ Low/Info findings dropped pre-PoC (Don't #6 enforced; the r5 F2 `low→Medium` burn is fixed by the raw-restore).
- Mandatory compiling PoC (rep < 80): `poc_mandatory` + `check_submission` compiled check (High/Medium half of Do #2).
- Detailed template + 10 required elements: render + gate cover exactly the YAML/policy element list (as hardcoded twins — see F2).
- Enforcement map rows 1 (mission default `profile`, `contest_run.py:140`), 2 (severity gate pre-PoC), 4 (hound_poc + check_submission), 5, 6, 7 (manual, honest).
- Don'ts 1/2/5/7 markers all present (`mev`, `frontrunning`/`front-running`, `gas griefing`, `centralization`, `trusted role`, `approval race`, `speculative future`, `previously reported`, `known issue`).
- Severity vocabulary identical across all modules (`Critical/High/Medium/Low/Informational`); adapter normalizes case upstream of triage.

## Commit note

Review artifacts written 2026-10-30; commit deferred until the in-flight 500k pre-run frees the OpenRouter key (gate ladder is paid-external; serialize rule).

## Resolution amendment (same session, post-verification)

- **F1 — REFUTED / verified-stale (G35).** The fix already existed in the
  reviewed bytes: `_raw_class` (contest_run.py:55-65, landed as gate
  round r9 F1 in d7a94f0) routes raw `critical` onto the event's TOP
  rewarded tier before triage. The original finding traced the restore
  site and the triage gate but not `_raw_class`'s internals — a review
  error, corrected here. No code change; regression cover already exists
  in the r9 tests.
- **F2 — FIXED.** `check_submission` now derives its element checks from
  `profile.report.required_elements` (replacement semantics; unknown
  element names fail loud); `severity_rewards` corrected to POINTS 10/3
  (live-verified 2026-10-30: points into a shared $50k pot, no
  per-severity dollars). Tests: 3 new in test_report_writer.py + pin in
  test_event_profile.py.
- **F3 — FIXED (partial by design).** Functional markers `amountoutmin`,
  `without automation` added for the two NAMED audit-accepted behaviors
  (live-verified wording); the two UNNAMED behaviors stay on mission
  steering + the manual validation stack, and the enforcement map now
  says exactly that.
- **F4 — FIXED.** `off-chain` / `offchain` markers added (live text:
  "Frontend or off-chain components").
- **F5 — RESOLVED AS SOURCE-FAITHFUL.** Playwright re-read 2026-10-30:
  Cantina's own judging page carries BOTH the formula and the 4.5/2.7
  examples verbatim. Doc + YAML now note the contradiction instead of
  "correcting" one side.
- **F6 — FIXED.** `mission_block` consumes `poc_rule.environment` with
  the built-in literal as fallback. Test added.
- Suite: 707 → 713 passed / 1 skipped. Playwright snapshots for the
  2026-10-30 re-verification: Nexusmill\.playwright-mcp\page-2026-10-30T08-*.yml.

## Gate round r12 (gate_20261030-023433, 2026-10-30)

Commit round 1 BLOCKed — 3 findings, ALL CONFIRMED against the bytes and
fixed TDD (red-first) in the same session; suite 713 → **715 passed /
1 skipped**:

1. **MEDIUM — non-dict `report:` crashes the gate** (introduced by this
   change: first-ever dereference of `profile.report`). Fixed two layers:
   `isinstance(report, dict)` guard in `_required_elements` AND scalar
   `report`/`poc_rule` blocks now coerce to `{}` in `_coerce_shapes`
   (unusable scalar == absent, same as caps). Test:
   `test_non_dict_report_block_never_crashes_the_gate` (from_dict AND
   direct construction).
2. **LOW — severity recognition narrowed by element replacement.** A
   profile omitting `severity` let garbage severities through submittable
   and disarmed `poc_mandatory`. Fixed: severity recognition is now
   UNCONDITIONAL (the mandatory-PoC rule cannot be element-opted-out);
   the `severity` element in a list is a recognized no-op. Test:
   `test_severity_recognition_survives_element_replacement`.
3. **LOW — test deception**: the ten-element pin read an inline literal
   while claiming to pin the YAML. Fixed: the test now loads the LIVE
   YAML (`test_live_yaml_required_elements_gate_clean_on_complete_inputs`)
   so YAML drift surfaces in-suite as an unknown-element problem.

## Gate round 13 (gate_20261030-025048 + 025412, 2026-10-30)

Round-2 commits BLOCKed — 5 findings across both repos, ALL CONFIRMED,
fixed RED-first; suite 715 → **717 passed / 1 skipped**:

1. **MEDIUM — element-gating removed the unconditional PoC-evidence
   checks** (regression from the tranche's own restructure): a profile
   omitting `poc_compiled_with_output`/`actual_vs_expected` plus empty
   output/actual/expected returned "submittable" while the render emits
   empty evidence — false-ready, Cantina disqualification class. Fixed:
   `test_file/branch/run_cmd/output` + actual-vs-expected presence is
   UNCONDITIONAL (the platform PoC-validity rule — compile AND
   demonstrate impact — cannot be element-opted-out); both elements are
   recognized no-ops in a list.
2. **LOW — scalar `required_elements` silently fell back to defaults.**
   Fixed: scalar coerces to the 1-item list → the unknown-element check
   fires loud.
3. Docket-side (colibri-code-review): EV-296 `refs` written as a string
   (sibling rows are arrays — the EV-117/EV-182 consumer-break class)
   and the append reserialized the whole file (EV-158/EV-230 noise
   class). Fixed: restored from HEAD, re-appended surgically — refs
   array, original indent convention, diff verified **+17/−0 (the row
   only)**. The stale-ref LOW on pre-existing EV-TBPLAYBOOK rows leaves
   the diff scope entirely once the reserialization is gone.

## Gate round 14 (gate_20261030-031152, 2026-10-30)

Round-3 bounty commit BLOCKed — 1 LOW finding, CONFIRMED and fixed
RED-first; suite 717 → **718 passed / 1 skipped** (the docket commit in
colibri-code-review CLEARED in the same round, d673e53):

- **LOW — scalar `poc_rule` crashes on direct construction.** The r12
  test made direct `EventProfile(...)` construction a supported path for
  scalar `report`, but `poc_mandatory()` / `mission_block()` /
  `check_submission`'s threshold line still hit unguarded `.get()` on a
  scalar `poc_rule` (only `from_dict` coerces). The author's first fix
  attempt guarded two of the three sites and the test stayed red —
  `poc_mandatory` then SURVIVED and the crash moved to the gate
  message's threshold lookup in report_writer. All three sites now
  degrade to the default PoC rule (mandatory ON). Test:
  `test_direct_construction_scalar_poc_rule_never_crashes`.
- Docket rows for the r13/r14 catches are OWED (batched with the
  standing r2-r11 row queue in colibri-code-review).

## Gate round 15 (gate_20261030-033632, 2026-10-30)

Round-4 bounty commit BLOCKed — 1 LOW, test-discrimination (no product
change):

- `test_profile_required_elements_drive_the_gate` did not discriminate
  the F2 replacement property: `_finding()` supplies every field, so
  both its assertions passed against the PRE-CHANGE bytes too (the
  mid-r12 rewrite was never re-proven red against pre-change behavior —
  exactly the gap). Rewritten: the key assertion is now
  `check_submission(_finding(likelihood=""), ...) == []` — an UNLISTED
  field's emptiness is fine under replacement semantics but gated
  pre-change. **Discrimination PROVEN by simulation** (monkeypatched
  `_required_elements` returning the defaults = pre-change behavior →
  the assertion's problems list contains `likelihood is missing or
  empty`; proof script + output preserved in
  Nexusmill/junk/or_research/prove_test_discrimination.py). Suite 718/1.
  Lesson: a test rewritten after its first green must re-prove its RED
  against the bytes it claims to discriminate.
