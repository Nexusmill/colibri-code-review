# Colibri review - colibri_bounty/solodit.py (bug, external pass)

- source: colibri_bounty/solodit.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order - recorded for the two-family separation rule)
- sha256: fddfe9e9397e1112bfb9a08e2d32c507e400ad52e13e79bf18cb9b3122feb0dd
- date: 2026-10-24 17:56
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open to the cached builtin)
- context pack: module role (dormant key-gated Solodit lane; retry_after_s is the
  proven both-header-forms parser mirrored by p2_llm), invariants (throttle
  20 req/60 s, id-keyed UPSERT, the adjudicated no-change note on fetch_page's
  r.json() behind raise_for_status), RSI-0001 + RSI-0007.

## Result - no findings (new: 0)

The external pass traced every public surface: retry_after_s edge cases (None,
negative, huge, malformed date, past date), _throttle window arithmetic across
page boundaries, fetch_page's two-attempt 429 path and the proactive-pace sleep,
upsert_findings' binding, sync_findings' cursor/fingerprint resume and exception
handler, reset_run, the parameterised SQL, contract_gaps' negative space (verified
non-vacuous), load_api_key hygiene. No defect with a concrete reachable trigger.
Empty pass recorded honestly per the colibri lock rule.

## Verification (local agent, current bytes)

- upsert_findings binding spot-checked against the bytes: UPSERT has 16 `?`
  placeholders and FIELDS(13) + _wardens + _tags + now = 16 values
  (solodit.py:38-48, 148-164). The reviewer's count is correct.
- Considered and NOT filed (not reachable from the documented contract): a
  duplicate id within one page would double-count the report's
  inserted/rewritten split (ids are the API's key; the corpus contains no
  intra-page duplicate). Noise, not a finding.
- Model-type 1 of 3 toward the three-model lock at this sha.
