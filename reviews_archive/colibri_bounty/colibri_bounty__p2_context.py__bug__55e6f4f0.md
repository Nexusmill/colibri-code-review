# Colibri review - colibri_bounty/p2_context.py (bug, external pass)

- source: colibri_bounty/p2_context.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 55e6f4f06c0792a0f09a30272d1af177384cebc28e3a6784fb05ad560bcda531
- date: 2026-10-24 17:57
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: module role (per-contest pack; leave-one-out priors; comment
  stripper reused by p2_units), invariants (caps 9k/6k, newline-preserving
  comment strip, exact-match exclusion by documented design), RSI-0001 + RSI-0007.

## Result - no findings (new: 0)

Traced: the leave-one-out exclusion (exact match, explicitly documented - prefix
slugs exclude only the named contest; case variants are a caller-contract issue),
cap accounting (all char-based, no byte/char mix), _strip_comments' newline-count
invariant, the `/*`-inside-`//` swallow construct (documented non-string-aware
limitation; removes map signal only), the three regexes' comment-stripped inputs,
_dep_root scoping, the section-fit loop's conservative `+1` accounting, priors_pack
skip disclosure, _cluster's empty-token guard. No defect with a concrete reachable
trigger. Empty pass recorded honestly per the colibri lock rule.

## Verification (local agent, current bytes)

- `focus_neighborhood(code_dir, focus)` (p2_context.py:235-263): `code_dir` is
  declared and NEVER used - only `focus` is read. The sole caller passes it
  through unchanged (p2_context.py:281). No broken behaviour today (a relative
  focus path would resolve against CWD and, on failure, the function returns ""
  fail-soft; test passes an absolute tmp path). Recorded as a LOW hardening
  note - dead parameter; not defect-level.
- Model-type 1 of 3 toward the three-model lock at this sha.
