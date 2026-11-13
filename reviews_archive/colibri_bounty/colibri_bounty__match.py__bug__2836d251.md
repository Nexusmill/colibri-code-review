# Colibri review - colibri_bounty/match.py (bug, external pass)

- source: colibri_bounty/match.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 2836d25155bd240957903ea25b320f7e8f46d493bfbd321f2103b3db8ec4119d
- date: 2026-10-24 17:57
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: matcher v1/v2/v3 role (S5 funnel uses v3, replay baseline v1),
  design invariants (v2 structurally additive; mechanism channel needs >= 2 shared
  identifiers AND the title band; v3 band [0.10, 0.34), index-aligned, fail-closed),
  RSI-0001/RSI-0007.

## Result - no findings (new: 0)

Traced and cleared by the external pass: `_channel_scores` arithmetic reconstructed
independently in `explain_pair` (folded = max(base, folded); mechanism = max(base,
folded, band_floor+0.01); locus = max(base, folded, 0.11)) - no drift; `_fold_stems`
plural/both-stems handling on cases/status/boxes/processes/classes/watches; v1/v2/v3
greedy one-to-one and the v3 exec-claim split (dead/live partition, `zip` short-list
fail-closed); band/locus floor interplay and the exec sub-band rejection; counters
(band_eligible/capped/sent/promoted/fail_closed and the suppressed_promotions
ordering: twins, exec rejections, exec_claimed, capped, greedy); `severity_slice`
join semantics (unjoinable rows counted in "all", not per-severity); v1/v2
`count_duplicate_claims` (single count per finding via the `break`). Empty pass
recorded honestly per the colibri lock rule.

## Reviewer-dismissed item, verified dismissed
- "A `None` return from the adjudicator would crash `zip(band, None)` with
  TypeError" - the only in-repo producer, `match_llm.adjudicate_pairs`, is
  verified (symbol source) to return `list[bool]` (initialized `[False] * len(pairs)`
  and returned on every path); a `None` would be a foreign contract violation.
  Correctly not filed.

## Verification protocol (local agent, current bytes)
- Reviewer's cited arithmetic cross-checked against the FUNNEL_LAYERS L13
  invariants (no v2-additivity violation found); `adjudicate_pairs` source fetched
  and its return shape confirmed. No finding to adjudicate further.
- Model-type 1 of 3 toward the three-model lock at this sha.
