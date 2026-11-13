# Colibri review — colibri_bounty/p2_llm.py (bug, remediation-of-gate-BLOCK)

- source: colibri_bounty/p2_llm.py
- model: in-session GLM (zcode, colibri-review skill)
- sha256: ab6213524d4e26956741216ab47dde324998e07a7550df2577555c75a8cf250d
- date: 2026-10-23 10:16
- mode: bug (remediation cycle; unit = the extraction tranche-A gate BLOCK)
- context pack: gate artifact .adversary/reviews/gate_20261023-100432.md (qwen
  tier-2 BLOCK, 1 MEDIUM); grep sibling ledger of every Retry-After/.json() site
  in the package (4 sites); solodit.retry_after_s bytes read (the proven parse);
  Nexusmill docs/remediation_manifest.json consulted (zero prior Retry-After
  rows = genuinely new finding); scanner catch clauses in p2_scanner.py read.

## Verdict

Shippable. The one CONFIRMED defect (the gate's MEDIUM) is fixed in these bytes;
three verdict-named tests pin it RED→GREEN (module 30/30, offline suite 437/1
skipped).

## Bugs & vulnerabilities

**[MEDIUM] fail-soft escape in OpenRouterClient.chat on spec-valid provider
responses** - fixed (was p2_llm.py:250,254-256 pre-fix)
- What: `float(Retry-After)` raised ValueError on the RFC 7231 HTTP-date form;
  the 200-parse raised AttributeError/KeyError/IndexError on non-object or
  choices-less bodies. None match the scanners' `except (RuntimeError, OSError)`
  net.
- Trigger: 429 with `Retry-After: Wed, 21 Oct 2026 07:28:00 GMT`, or 200 with
  `[]` / `{"id":"x"}` bodies (gateway envelope class).
- Producing caller: P2Scanner.scan / P2XScanner.scan calling review_unit /
  verify_unit mid-paid-loop.
- Broken behavior: the whole paid scan aborts AFTER billing - accumulated
  findings discarded, budget_stopped/units_remaining never stamped.
- Fix: mirror solodit.retry_after_s (handles both header forms) + convert the
  200-parse failures to the contract's RuntimeError with body-head diagnostics.
- Tests: test_chat_retry_after_http_date_does_not_escape,
  test_chat_200_non_object_body_converts_to_runtimeerror,
  test_chat_200_missing_choices_converts_to_runtimeerror (all RED pre-fix for
  the predicted classes, GREEN post-fix).

## Sibling ledger (G41, complete for this defect class)

- p2_llm.py 429 sleep — APPLY (this fix).
- p2_llm.py 200-parse — APPLY (this fix).
- solodit.py:120 retry_after_s — the proven pattern mirrored; no change.
- solodit.py:123 fetch_page r.json() — ADJUDICATED no-change: free-path corpus
  sync behind raise_for_status; a malformed 200 there aborts a retryable local
  sync, not a paid scan (different blast radius); candidate for a future
  hardening pass, out of this contract.
