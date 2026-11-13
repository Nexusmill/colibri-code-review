---
repo: phantom-man/colibri-bounty
file: colibri_bounty/truth.py
mode: review
sha256: e5ac18aed50ce3b346641c8d22823799a2da328a4c2f680225bf051822f78455
commit: 349caf31e246b089cbfefe287c08dff55c76edbf
reviewed_at: 2026-10-24 14:59
findings: {confirmed: 4, plausible: 0, refuted: 0, total: 4}
---

# colibri-review: bughunt of colibri_bounty/truth.py

Reviewer: in-session local agent (G37 reviewer = local agent; no external model used).
Review unit: `colibri_bounty/truth.py` (247 lines, the repo's most central file by
import count — 12 importers — and by symbol centrality: `JudgedFinding` is the
top PageRank symbol) plus its call sites (`replay_runner`, `p2_context.priors_pack`,
`scanner.OracleScanner`, `cli`, `select_contests`) and its verdict tests
(`tests/test_truth.py`, 15 tests).

Why this file: it defines the ground-truth denominator of the whole funnel —
which paid findings count as one root cause. Every precision/recall number in
`REPLAY_BASELINE.md` is a quotient over its output.

Method: jCodemunch context pack (importers, call sites, manifest, docs) before
code reading; sha256+commit recorded (bytes clean at 349caf3, worktree == HEAD);
every hypothesis verified by in-memory counterexample or by an empirical scan of
the live corpus (`E:/bounty-corpus/sherlock-issues`, 229 dumps, read-only probes
in %TEMP%, no repo files touched).

## Findings

### F1 [CONFIRMED][BUG] Link-union merges UNRELATED findings: `#<N>` in dup-labeled bodies matches code-line annotations and footnote links, not just issue cross-references
- **Where:** `colibri_bounty/truth.py:39-41` (`_duplicate_refs`), consumed by the
  union loop at `truth.py:148-159`
- **Claim:** The G47R2 T3 extension unions two title groups when a Has-Duplicates
  body cites another row's issue number. `_duplicate_refs` extracts EVERY
  `#(\d+)` in the body. Real dump bodies contain `#N` sequences that are NOT
  issue references: line-numbered code annotations inside code blocks
  (`#1  325  // Calculate ...` — the warden's own snippet, line numbers 325/385/413…)
  and markdown footnote links (`[#2](https://github.com/.../BufferRouter.sol#L331)`).
  Each is treated as a same-bug link, so distinct judged findings collapse into
  one root cause.
- **Evidence (source data, corpus-verified 2026-10-24):**
  - 11 link-merged clusters (≥2 paid members, >1 title key) across 9 contests;
    28 paid truths lost to link merges (vs 189 lost to title merges, which are
    the intended v1 duplicate collapse).
  - `2022-10-illuminate`: 11 DISTINCT findings merged into ONE truth — safeTransferFrom
    (#1, Medium), Converter.sol .transfer (#2, High), unbounded mint (#4, High),
    fee-on-transfer deposits (#7, Medium), PT infinite supply (#8/#11, High), USDT
    market (#99, Medium), PT-mint (#108, High), redemption pause (#113, High),
    fee-on-transfer mint (#116, Medium), Sense redemption (#117, High). Contest
    denominator 225 → 214 via this one cluster.
  - `2022-11-buffer`: 7 findings → 1 (keeper manipulation, fee-on-transfer, ERC20
    result ignored, createFromRouter pause, LPTOKEN x2, subset support).
  - `2024-08-midas-minter-redeemer`: 5 → 1 (four legit "Corruptible Upgradability
    Pattern" dupes + one unrelated `redeemInstant` DoS).
  - Of the 28 link-lost truths, ~5 are legitimate (the #8/#11 pair, the three
    midas upgradability dupes, one borderline magicsea rebase-token pair); ~22-23
    are spurious merges of distinct judged bugs (AI judgment from titles +
    citation contexts).
  - Citation contexts (verified fact, printed verbatim from the corpus):
    `...Redeemer.sol : Redeemer.redeem()   #1  366  // Get the st...` (illuminate
    #117 citing "#1" = line annotation 366), `...BufferRouter.sol#L86), [#2](https://
    github.com/sherlock-...` (buffer #73 citing "#2" = footnote link text).
- **Disproof attempted:** checked each multi-ref dup row's actual match context —
  the `#N` tokens sit inside code fences with following line numbers (325, 385,
  413, 457, 485, 284, 443) or as `[#N](url)` footnote markers; none reads
  "dup of #N"/"see #N, same root cause" (the intended format the docstring and
  `test_crossreferenced_duplicates_union_across_titles` assume). Even under the
  most charitable reading, #113 (redemptions vs protocol pauses, High) cannot be
  the same root cause as #1 (safeTransferFrom, Medium) or #99 (USDT market,
  Medium) — the sponsor judged them as separate findings. Survives.
- **Severity rationale:** BUG (silent correctness defect in reachable, real data).
  Direction of distortion (per `metrics.py:8-10`): denominator `n_truth` shrinks
  → recall = distinct_truths/n_truth inflated, precision = matched/n_scan
  deflated (a merged truth matches at most one scanner finding, the other
  scanner findings go unmatched). The oracle stays self-consistent (one
  ScanFinding per collapsed truth, `scanner.py:70`) but emits 1 finding where 11
  distinct paid bugs exist — the oracle itself under-tests those contests.
  Scope note (verified): the PUBLISHED `docs/REPLAY_BASELINE.md`
  (2026-10-19, 10 contests) contains NONE of the 9 affected contests — no
  published number is tainted; the defect hits any run over those contests
  (and full-corpus runs). The `merge_kind="links"` + `cluster_severities`
  disclosure on the rep makes the spurious clusters VISIBLE in output, but
  nothing in the pipeline consumes it as a warning.

### F2 [CONFIRMED][RISK] `valid_findings` mutates its input objects; disclosure fields are never cleared, so a second call with a different policy leaves stale `merge_kind`/`also_reported_by`/`cluster_*` on now-unmerged findings
- **Where:** `colibri_bounty/truth.py:167-179` (representative mutation block)
- **Claim:** The rep's disclosure fields are set only when `len(members) > 1`
  / `others` non-empty — never reset. Objects are shared with the caller's list
  (no copy). Call twice on the same objects with different `paid=`/`sponsor_pred=`:
  the second run's singleton keeps the first run's merge disclosure.
- **Evidence (verified fact, counterexample executed in memory):**
  `fs` = {#1 alice "oracle manipulation" High, #2 bob "Oracle Manipulation" Medium
  + Has Duplicates, #3 carol "solo bug" High}.
  Call 1 `valid_findings(fs)` → rep #1 gets `merge_kind="title"`,
  `also_reported_by=("bob",)`, `cluster_severities=("High","Medium")`.
  Call 2 `valid_findings(fs, paid=("High",))` → bob dropped, #1 is a singleton,
  but the SAME object still carries `merge_kind="title"`,
  `also_reported_by=("bob",)`, `cluster_severities=("High","Medium")`.
  `truth_digest` (truth.py:189) reads `also_reported_by`, so the "stable
  identity" changes with call policy even though the denominator membership is
  unchanged.
- **Disproof attempted:** traced every production call site —
  `replay_runner.py:80-81` (load→valid), `replay_runner.py:199` (fresh),
  `p2_context.py:210` (fresh per contest file), `cli.py:121`→`scanner.py:70`
  (fresh load; repeated `scan()` on the same scanner is idempotent because the
  mutation never touches grouping keys: title/severity/has_duplicates/body are
  unchanged), `truth.py:221` (fresh). No live consumer reuses objects across
  policies → latent, not live. The function is public and the out-param `counts`
  API invites further policy variants, so the trap stays armed.
- **Severity rationale:** RISK (no current misbehavior; silent wrong disclosure +
  unstable digest for any future reuser).

### F3 [CONFIRMED mechanism][RISK] `norm_tokens` drops ≤2-char tokens, so the title key equates titles that differ ONLY in short tokens — wider than the disclosed "same title" approximation
- **Where:** `colibri_bounty/truth.py:30-32` (`len(t) > 2 and t not in STOP`)
- **Claim:** "RCE in v1.2" and "RCE in v3.4" normalize to the same key ({rce});
  "bug 1 in parser" ≡ "bug 2 in parser" ({bug, parser}); "SQLi in 2.4.1" ≡
  "SQLi in 3.0.2". The disclosed v1 approximation (docstring: "distinct bugs
  sharing a TITLE") is narrower than this equivalence: version-number/short-code
  distinctions are erased before comparison.
- **Evidence (verified fact, counterexamples executed):** all four synthetic
  pairs above collapse to one key. Corpus check: 63 paid title-merged clusters
  have casefold-DIFFERENT raw member titles — inspected all samples: every one
  is a legitimate punctuation/case/backtick/stopword variant of the same bug
  (safeTransferFrom family, latestRoundData family, "Since when a loan is
  cleared rollable=true…" x3 wardens, deprecated-latestAnswer x7 wardens, …).
  ZERO observed spurious title merges in this corpus — the 189 title-lost truths
  are the intended duplicate collapse.
- **Disproof attempted:** hunted corpus pairs where the only difference is a
  short token AND the findings are distinct bugs — none found (the short-token
  differences that do occur are within genuine duplicate reports).
- **Severity rationale:** RISK, latent on this corpus: the mechanism is live and
  would silently under-count the denominator (recall inflation) for any future
  contest with version-style titles. Recorded so a future corpus refresh is
  screened for it, not re-derived.

### F4 [CONFIRMED][RISK low] A row with two severity labels silently drops the second one; first-in-label-order wins with no disclosure
- **Where:** `colibri_bounty/truth.py:66-67` (`sev = next(...)`), second label
  excluded from `sponsor_labels` at `truth.py:78-79`
- **Claim:** `parse_judging_issues` takes the first severity-class label and
  discards any further one (it is filtered out of sponsor_labels because it is
  in SEVERITIES). If a future dump listed a non-paid severity first on a paid
  row, the row would silently leave the denominator.
- **Evidence (source data):** 21 dual-severity rows in the corpus (e.g.
  illuminate #159 [High, Low], bullvbear #132 [High, Low], knox #32
  [High, Informational]). In all 21 the paid severity is first — 0
  harmful-first rows, so no live distortion.
- **Disproof attempted:** checked all 21 for non-paid-first ordering — none.
- **Severity rationale:** RISK low (data-order dependent; silent today only
  because the corpus happens to order paid-first).

## Checked and cleared

- **Bridge-drop (dropped rows severing two paid rows that should merge):**
  structurally possible (severity filter runs before union; `by_issue` covers
  kept rows only, truth.py:136-139) — corrected identity-based detector found
  0 instances across all 229 dumps. (A first detector version false-positived;
  the corrected single-parse/identity version is the evidence.)
- **`by_issue` last-wins overwrite on shared issue numbers:** 0 contests contain
  duplicate issue numbers; non-numeric/missing numbers (→0) are the only
  collision source and no body cites `#0`.
- **`int(number)` float truncation (5.7 → 5, verified in memory):** 0
  non-integer `number` values in the corpus.
- **Warden/title `partition(" - ")` mis-parse (truth.py:70-72):** 12,150
  prefixed rows; only 4 rows have a non-username-like candidate warden, all the
  legitimate two-word warden "Rage Trade" (consistent across 4 rows); only 3
  contests mix prefixed/unprefixed rows; 189 unprefixed rows simply parse with
  warden="" (correct). Convention holds on this corpus.
- **Keyless-title empty-key collapse:** fixed 2026-10-23 (Crucible backport),
  pinned by `test_tokenless_titles_stay_distinct` (includes the two-rows-numbered-0
  case from gate catch 8a07c900).
- **Non-UTF-8 / non-numeric dump crashing the whole listing:** fixed
  2026-10-23, pinned by `test_non_utf8_judging_dump_is_a_disclosed_skip` and
  `test_non_numeric_issue_number_is_a_disclosed_skip` (UnicodeDecodeError ⊂
  ValueError caught at truth.py:220). 0 unreadable dumps in the corpus today.
- **`select_contests` determinism:** `sorted(glob)` (OS-order independent),
  year-sorted round-robin, stable pops; non-year names degrade gracefully
  (4-char prefix grouping). `n_valid` window uses the default PAID policy,
  consistent with the replay path.
- **`truth_digest` stability/sensitivity:** pinned by
  `test_truth_digest_stable_and_sensitive`; excluding cluster_* from the row
  tuple is correct (denominator identity = reps; cluster composition does not
  move the denominator).
- **`OracleScanner.scan()` re-run on the same truth list:** idempotent (F2's
  mutations don't touch any grouping key).
- **`counts["kept"]` is the pre-merge count while the return is post-merge:**
  no live consumer misreads it (tests only; p2_context uses `len()` of the
  returned list).
- **Union direction/chains:** dup rows cite originals that need no flag;
  transitive chains (A→B→C) union correctly via find(); self-refs skipped.
- **Representative determinism:** lowest issue_number, stable sorts; keyless
  rows (number 0) stay distinct and order-stable.

## Verdict

A well-engineered oracle: fail-soft per-contest skips that are disclosed not
swallowed, determinism pinned by verdict tests, and an unusually honest
disclosure surface (counts, merge_kind, cluster_*, keyless_kept, skips). One
confirmed live correctness bug (F1): the G47R2 T3 link-union is over-triggered
by `#N` tokens in real report bodies (code-line annotations, footnote links)
and silently collapsed 28 paid truths into 11 link clusters across 9 contests —
~22-23 of them spurious merges of distinct judged bugs, distorting
recall (up) / precision (down) for any run over those contests. The published
2026-10-19 baseline is unaffected (no overlapping contests — verified), but
full-corpus runs will carry the distortion until F1 is addressed. F2-F4 are
latent sharp edges (input mutation without reset, short-token title
equivalence, dual-severity first-wins), each verified and each currently
contained by the corpus's properties rather than by the code's. What is NOT a
problem: the title-merge approximation does its intended job on this corpus
(all 63 cross-raw-title merges inspected are genuine duplicates), and every
2026-10-23 Crucible backport fix is present and pinned.
