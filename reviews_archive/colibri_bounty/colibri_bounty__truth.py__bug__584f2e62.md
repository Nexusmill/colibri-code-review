# Colibri review - colibri_bounty/truth.py (bug, external pass; DELTA vs e5ac18ae)

- source: colibri_bounty/truth.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 584f2e620be4ebfd137599c072a84f054950ca346f9b5028a6890784722df3a2
- date: 2026-10-24 17:59
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- prior review: .colibri_reviews/colibri_bounty__truth.py__bug__e5ac18ae.md
  (sha e5ac18ae, the local bughunt whose F1/F2/F4 remediation and three gate
  rounds follow) - this pass reviewed the NEWER bytes against it and hunts only
  new material.
- context pack: oracle-denominator role; invariants (PAID bar, title_key token
  set, per-call policy purity, most-severe dual labels, disclosed fail-soft
  skips, deterministic selection); the ALREADY-FIXED list (F1 link-union filter,
  F2 disclosure reset, F4 most-severe; F3 adjudicated no-change); RSI pair.

## Fixed since last review (traced on current bytes)

- F1 (link-union over-merge): the hardened filter constants are present
  (truth.py:39-41 `_FENCE_RE` / `_LINK_RE` / `_REF_RE`) with the issue-shaped
  link rule and the same-line annotation guard - the reviewer re-traced the
  fence/link/annotation interactions and found no over- or under-exclusion on
  realistic corpus shapes.
- F2 (disclosure reset): "all four fields reset at the top of valid_findings -
  F2 fix intact" (reviewer trace).
- F4 (dual-severity most-severe): no regression reported on these bytes.
- F3 remains ADJUDICATED no-change (latent, corpus-screened) - not re-opened.

## Result - no findings (new: 0)

Traced and cleared: the NEW `_duplicate_refs` filter code itself (fence regex
non-greediness and multiple fences; `/issues/\d+` link gate vs code paths under
an issues/ directory; the `(?<![\w/])` lookbehind; the annotation guard shape
`[ \t]+\d+([ \t]+//.*)?$` in both its accepting and rejecting forms), the union
loop (self-refs, transitive chains via find(), by_issue uniqueness, representative
determinism by sorted issue_number), `counts["kept"]` (pre-merge) vs the post-merge
return (documented design, no consumer misreads it), `truth_digest` tuple
completeness/stability (merge metadata deliberately excluded), `select_contests`
window math (n_valid==0 first, inclusive [min_valid, max_valid], deterministic
round-robin termination), and disclosure-field completeness. Nothing new met the
bar.

## Verification protocol (local agent, current bytes)
- Filter constants re-read verbatim at truth.py:39-41; every claim above is the
  reviewer's trace against the current sha; the prior review remains the context
  of record (manifest keeps its pointer; this pass is recorded as lineage).
- Model-type 1 of 3 toward the three-model lock at this sha (the prior in-session
  pass is at an OLDER sha and does not count toward this sha's lock).
