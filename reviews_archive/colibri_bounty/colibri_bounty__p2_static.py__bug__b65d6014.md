# Colibri review - colibri_bounty/p2_static.py (bug, external pass)

- source: colibri_bounty/p2_static.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: b65d6014263b3a20cff3fa87029ab2de41b7708dee4ce4cab437029b7b14e1e9
- date: 2026-10-24 17:57
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: static tier role (solc-select + foundry pin resolution, fail-soft),
  invariants (compile errors skip the file; slither STDOUT JSON is truth, not the
  exit code; framework per FILE, autodetection never trusted; npm caret semantics;
  bare version = exact pin), RSI-0001/RSI-0007.

## Result - no findings (new: 0)

Traced and cleared: version-window arithmetic (_branch_window / _resolve_solc /
_resolve_solc_range / _vt) including the `>`/`<=` next-patch normalization and the
empty-window False sentinel; caret corner cases (^0.7.6, ^0.0.5, ^1.2.3); exact-pin
windows; remapping/pin parsing (multi-entry remaps, [profile.default] vs [profile.ci]
section tracking, the FORGE_KNOWN_PINS no-tag-format guard); empty-lib placeholder
clearing (iterdir-before-rmdir, serial by design); bounded-parallelism error
accounting (_scan_one's outer except; ex.map order preserved; per-call deltas local);
select_hits ranking/tie behavior (impact, then -file_bias, then confidence; unknown
labels sort last; min_impact floor skip on unknown labels). Empty pass recorded
honestly per the colibri lock rule.

## Reviewer-flagged item, kept as a HARDENING NOTE (not filed)
- `pragma_version` (p2_static.py:34-39) is comment-blind:
  `m = re.search(r"pragma\s+solidity\s+([^;]+);", source or "")` takes the FIRST
  match anywhere in the file, so a commented-out pragma with a different version
  appearing before the real one wins. Consequence direction: the wrong solc is
  chosen, the compile fails, and the file is skipped fail-soft (silent coverage
  loss, not a crash). The reviewer's own label (hardening note) is upheld - the
  trigger needs a specific file shape and no corpus instance was gathered.

## Verification protocol (local agent, current bytes)
- The flagged regex re-read verbatim at p2_static.py:35; reviewer's arithmetic
  claims cross-checked against the FUNNEL_LAYERS L4 invariants. No finding to
  adjudicate further.
- Model-type 1 of 3 toward the three-model lock at this sha.
