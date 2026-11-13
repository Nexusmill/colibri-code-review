# Colibri review - colibri_bounty/p2_scanner.py (bug, external pass)

- source: colibri_bounty/p2_scanner.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: 35eeed2d8ea56a47655428ee4ca147ac9291fa8ba0437d3146b180fcbe53e053
- date: 2026-10-24 17:59
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- context pack: role (the two paid tier drivers), invariants (per-unit API errors
  fail-soft; only BudgetExceeded halts; dedup by truth.title_key; estimate() must
  enumerate the same units the scan would; basename join), RSI-0001/RSI-0007.

## Findings

### F1 [VERIFIED MECHANISM][HARDENING NOTE][LOW] `severity` is not defensively normalized at the `ScanFinding` construction site - unreachable today
- **Where:** p2_scanner.py:222-225 (P2Scanner) and 444-447 (P2XScanner):
  `severity=c.get("severity", "Medium")` while `title`/`detail` ARE coerced
  (214-217, 425-428). The shadow stash in the SAME loops coerces severity
  (`str(c.get("severity") or "Medium")`, 182/399) - a real asymmetry.
- **Trigger NOT producible via the production path:** the only producer of
  `kept` rows is `p2_llm.verify_unit`, whose input `verify_set` comes from
  `p2_llm.review_unit`, which filters `c.get("severity") in ("High", "Medium")`
  (p2_llm.py:321-322) - a null or numeric severity is dropped at the boundary.
- **Executed proof (probe C, %TEMP%, 2026-10-24):** a fake client returning one
  null-severity, one numeric-severity and one valid row yields exactly ONE row
  out of `review_unit` (the valid one). A non-str severity cannot reach the
  kept-loop through the real pipeline.
- **Kept as a note, not a defect:** coerce severity like title/detail so a
  future caller feeding candidates outside review_unit's filter (the
  `client_factory` seam) cannot carry a non-str severity; no broken behavior is
  reachable today.

## Refuted and deleted (per the skill: a deleted wrong finding is a success)

- **"`cluster_members` key collides on anagram titles" - REFUTED.** `k` is a
  frozenset of TOKENS (`norm_tokens` splits on `[^a-z0-9]+`, truth.py:30-32),
  so `sorted(k)` sorts token strings and `" ".join(sorted(k))` is an injective
  canonical form of the set (space-free tokens); identical keys are already
  deduped (219-221 / 429-432) before the stash line. No collision is
  constructible.
- **"`llm_calls` undercounts when `verify_unit` raises BudgetExceeded" -
  REFUTED.** `BudgetExceeded` is raised by `p2_llm.chat` ONLY pre-wire
  (p2_llm.py:225-245: attempts / output-token / input-token checks all run
  before `transport.post`), so no billed call is ever uncounted; a verify call
  that was never placed is correctly not counted.

## Verification protocol (local agent, current bytes)
- Bytes re-read fresh: p2_scanner.py:175-229, 395-448; truth.py:24-43;
  p2_llm.py:300-354, 395-448; the refutation of the severity claim EXECUTED
  (probe C).
- Model-type 1 of 3 toward the three-model lock at this sha.
