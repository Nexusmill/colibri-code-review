# Colibri review - colibri_bounty/p2_llm.py (bug, external pass; DELTA vs ab621352)

- source: colibri_bounty/p2_llm.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 6f60a9008a041932a5be56405d4f61fd306e19b6654fcefb1e84c55d0fca0863
- date: 2026-10-24 17:57
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- prior review: .colibri_reviews/colibri_bounty__p2_llm.py__bug__ab621352.md
  (sha ab621352, the gate-BLOCK remediation cycle) - this pass reviewed the NEWER
  bytes against it and hunts only new material.
- context pack: module role + budget/identity invariants + the ALREADY-FIXED list
  (Retry-After HTTP-date ValueError; 200 non-object/choices-less body escapes),
  RSI-0001 + RSI-0007.

## Fixed since last review (verified on current bytes)

- [MEDIUM, prior pass] fail-soft escapes in `chat()` - PRESENT and guarded:
  the 429 path mirrors `retry_after_s` (p2_llm.py:251-258, with the gate comment)
  and the 200-parse failures convert ValueError/KeyError/IndexError/
  AttributeError/TypeError to the contract's RuntimeError with body-head
  diagnostics (p2_llm.py:259-285). Two additional hardenings landed since the
  prior review: the in-loop wire-attempt cap re-check (238-245) and the
  non-string `message.content` guard (265-274).
- No prior finding is still open on these bytes.

## Result - no findings (new: 0)

Traced: budget arithmetic and the calls_detail telescoping property, retry/cap
interaction (wire attempts bound exactly), transport exception taxonomy
(requests exceptions are OSError subclasses; JSONDecodeError is ValueError -
caught; RuntimeError raised outside the net by design), _scan_json_array
boundary cases (fenced/unclosed fences, nested arrays, '[' inside strings,
trailing garbage - raw_decode validates each candidate), verify_unit's ledger
flush paths, prompt-id stamping (template constant, per its measurement
purpose), and API-key hygiene (Authorization header only; only response-body
heads reach error text). Nothing new met the bar.

## Verification (local agent, current bytes)

The cited regions (p2_llm.py:221-286) were re-read fresh; the prior fix is in
place as described. No new claim to adjudicate. Model-type 1 of 3 toward the
three-model lock at this sha.
