# Colibri external bug hunt - colibri-bounty top-10 modules (mode: bug) - SYNTHESIS

- Dispatched by owner order, 2026-10-24; reviewer model qwen/qwen3.8-27b via
  OpenRouter (OFF the gate ladder by explicit owner call - recorded so the
  two-family separation rule stays auditable).
- Route: hy4-review CLI (one file per call), prompt colibri/bug@1 (cache;
  Langfuse offline - fail-open), default effort (the tool ran high; one
  auto-retry at medium, see Dispatch quality).
- Scope: the ten largest `colibri_bounty/` modules by LOC (core-first ranking).
  Tests rank below by the core-first order and were NOT in this batch; the four
  largest tests (test_p2_llm 517, test_strat4 508, test_p2_static 481,
  test_match_v3 480) are the natural follow-up batch.
- Metred cost: **$0.73** total (10 reviews + one burned retry attempt of
  $0.0934). Per-file costs are in `.colibri_reviews/_manifest.json`.
- Freshness (G36): every file was read at dispatch time by the CLI (its printed
  dispatch sha256 matches the sha recorded here and in the manifest).
- Verification (G37): every returned finding was adversarially re-checked
  against the current bytes; the three load-bearing claims were settled by
  EXECUTION (read-only probes in %TEMP%, no repo writes): the portfolio
  over-release, the s5 crash, and the p2_scanner filter refutation.

## Ranked result

| # | file | sha8 | verdict | new |
|---|------|------|---------|-----|
| 1 | s5.py | 071944c9 | 1 CONFIRMED MEDIUM (F1 fail-soft gap) + 1 hardening note | 2 |
| 2 | portfolio.py | e5e1386e | 1 CONFIRMED-mechanism RISK latent, EXECUTED + 2 CONFIRMED LOW | 3 |
| 3 | p2_scanner.py | 35eeed2d | 1 hardening note; 2 findings REFUTED and deleted | 1 |
| 4 | p2_context.py | 55e6f4f0 | CLEAR + 1 LOW note (dead parameter) | 0 |
| 5 | p2_llm.py | 6f60a900 | CLEAR (delta: prior fix verified present) | 0 |
| 6 | truth.py | 584f2e62 | CLEAR (delta: F1/F2/F4 fixes intact) | 0 |
| 7 | match.py | 2836d251 | CLEAR | 0 |
| 8 | p2_static.py | b65d6014 | CLEAR + 1 hardening note (comment-blind pragma) | 0 |
| 9 | solodit.py | fddfe9e9 | CLEAR | 0 |
| 10 | github_corpora.py | f629c3ce | CLEAR | 0 |

### The findings, ranked

1. **s5.py F1 [CONFIRMED][MEDIUM] - `load_tier` crashes on an existing-but-unreadable
   tier dump.** `json.loads(p.read_text())` with no guard (s5.py:30) while the
   sibling `load_tier_meta` guards the identical read (50-53). The producers write
   non-atomically (`replay_runner.py:90` `dump.write_text(json.dumps(...))`), so an
   interrupted/disk-full run leaves a truncated dump; `score_contest` then aborts
   the whole scoring render. EXECUTED: truncated dump -> JSONDecodeError; ZERO-BYTE
   dump -> `tier_state` calls it a legitimate "empty" state while `load_tier` raises
   on it (internal inconsistency reproduced). Caveat (verified): no in-package
   production caller yet - tests + the operator lane drive `score_contest`.
2. **portfolio.py F1 [CONFIRMED mechanism, EXECUTED][RISK - latent] - `release`'s
   in-memory clamp is dead code; the row-sum fallback over-releases.** `_held` is
   never populated (3 occurrences repo-wide: init + two reads in release), so
   `held` is always 0 and the guard the docstring promises ("a release can never
   drive the total negative or bypass the ceiling") never runs. EXECUTED: a second
   release with no outstanding hold drove `total_usd` to **-10.0**, and
   `check(105.0)` returned **True** against the $100 ceiling. Latent: release's
   only caller (`FrontierClient.chat`) pairs every release with a reserve, so no
   repo caller fires it today. Money-path, fail-open direction - fix in the next
   money tranche.
3. **portfolio.py F2 [CONFIRMED][LOW] - `release` silently drops on an untakeable
   lock.** No stale reap, no signal, where `record` reaps + raises and `reserve`
   reaps + refuses loudly. Direction fail-closed (headroom retained silently);
   trigger is a lock present >5 s at release time (narrow). F3 is the same shape
   in `stamp_overrun` (advisory flag not written).

Notes (not defect-level, recorded): s5 F2 (`tier_state` would AttributeError on a
non-object meta sidecar - no repo writer produces one); p2_scanner F1 (severity
not defensively normalized at the ScanFinding site - unreachable because
`review_unit` filters severity at the boundary, EXECUTED proof); p2_context
(`focus_neighborhood`'s `code_dir` is a dead parameter); p2_static
(`pragma_version` is comment-blind - a commented pragma can win the first match);
match (adjudicator-None note - the only producer returns `list[bool]`, verified).

## Cross-file synthesis (the one section)

- **The recurring class: a guard applied to one sibling but not its twin.** Four
  independent instances across four modules: s5 `load_tier` vs `load_tier_meta`
  (try/except), portfolio `release` vs `record`/`reserve` (stale reap + loud
  failure), p2_scanner severity vs title/detail (type coercion), p2_static
  pragma parse vs the comment-stripped parsers elsewhere in the same file. Three
  of the four were introduced/left by hardening rounds that fixed the sibling
  site (README-able pattern: "fix both sites or write why not" is what G41's
  sibling ledger exists for; these sites each predate that discipline or slipped
  it).
- **Fail-soft is enforced on the scan lane, thinner on the reporting lane.** The
  paid scanners catch per-unit; the scoring reader (s5) hard-fails on file
  corruption. The one MEDIUM finding is exactly this gap.
- **The money-path machinery is 3/4 hardened.** reserve/record carry the full
  token-verified lock protocol with stale reaping and loud refusals; release and
  stamp_overrun carry the protocol minus the reap and minus the signal. The
  ceiling logic itself (verify+record, wire-attempt caps) survived a targeted
  adversarial pass.
- **The paid-scanner validation chain held.** The p2_scanner/p2_llm boundary
  (severity filter, n-identity join, literal-true verdicts) survived an
  adversarial external pass with 2 of 3 claims refuted by execution - the
  fail-closed discipline there is doing real work.
- **What is NOT a problem (checked, cleared):** matcher channel arithmetic and
  v2 additivity; truth's post-gate-round filter and union loop; the static tier's
  version-window math; solodit's throttle/binding/resume; the sync lane's
  cursor/dry-run/atomic-rename; p2_context's leave-one-out and cap accounting.

## Verification ledger (what died, and why - honesty record)

- **REFUTED (deleted):** p2_scanner "anagram key collision" (`k` is a set of
  space-free tokens; the join is injective and equal keys are deduped earlier);
  p2_scanner "llm_calls undercounts on BudgetExceeded" (BudgetExceeded is raised
  pre-wire only, so nothing billed is ever uncounted).
- **DOWNGRADED to hardening notes:** p2_scanner severity (trigger blocked by the
  review_unit boundary filter - executed proof); s5 F2 (no producing writer);
  p2_static pragma (no corpus instance gathered).
- **REVIEWER PREMISE CORRECTED:** portfolio F1's stated trigger assumed
  `_held["X"] == 10.0` after reserve; the clamp is in fact never populated. The
  predicted outcome (total driven negative) was right and is now executed-proven
  through the always-taken fallback.

## Cache / lock bookkeeping

- Manifest: 8 new mode rows + 2 lineage records. For p2_llm.py and truth.py the
  prior review remains the mode's `output` pointer (BC: restoring that review
  loses nothing about the newer one) even though the file changed since its sha - the skill forbids overwriting the prior pointer, so
  the new-sha review is recorded as `pass2` (with the sha inside the pass entry,
  slightly richer than the documented shape) and each new artifact also cites its
  predecessor. Flagged for the owner: if the store's cache should key on the
  NEWEST review instead, the alternative is updating the mode row (see
  ledger.py) - one line either way.
- No three-model lock completed at any sha: each file has exactly ONE
  empty-or-findings pass at its current sha (qwen3.8-27b). The locks await two
  more distinct model families per file, per the skill.

## Dispatch quality (recorded for the next run)

- 9/10 reviews returned clean at the tool's high effort; 1 (github_corpora)
  returned an EMPTY response at high effort (reasoning consumed the completion
  ceiling; $0.0934 burned) and the tool's automatic medium retry produced the
  review. Cost implication: budget ~$0.07-0.15 per non-trivial module at high
  effort with a ~10% empty-response retry rate at this size; a future run could
  pass --effort medium explicitly for the money.
- The Langfuse prompt-store probe fails open to the cached `colibri/bug@1` on
  every call in this environment (local service offline) - the prompt version
  is still stamped, so the runs remain comparable.

## Artifacts (all in .colibri_reviews/)

- 10 per-file reviews: `colibri_bounty__<module>.py__bug__<sha8>.md`
- `_manifest.json` (rows + lineage)
- this synthesis: `_synthesis__top10__bug__20261024.md`
