# BUG review: colibri_bounty\metrics.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\metrics.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:34
- tokens: in 2436 / out 20886
- est cost: $0.0128

---

## Verdict
Not safe to ship. The headline `dup_acc` is silently wrong by default, and `score_by_severity()` can report severity accuracy above `1.0`; both corrupt evaluation results in ways that look plausible.

## Bugs & vulnerabilities
**[HIGH] `dup_acc` uses the wrong denominator and trusts an unvalidated caller-supplied numerator** - `line 34`, `line 57`
- What: `dup_acc = 1 - dup_claims / n_scan` contradicts the documented definition at `line 6-7`: `1 - (matched scanner findings - distinct truths matched) / max(1, matched)`. The function also never derives `dup_claims` from `matches`; it defaults to `0`, so duplicate accuracy is `1.0` unless the caller passes it, even when `matched > distinct_truths`.
- Trigger: `score(scan, truths, matches, elapsed)` with duplicate matched claims and no `dup_claims`; or `score(..., dup_claims=matched-distinct_truths)` when `n_scan != matched`.
- Impact: `dup_acc` silently hides double-reporting or reports a wrong value; the `dup_claims` ledger entry can be arbitrary and inconsistent with the actual match data.
- Fix: derive `dup_claims = matched - distinct_truths` internally, or validate the caller value against that. Compute `dup_acc = 1.0 - (dup_claims / max(1, matched))` and reject `dup_claims < 0` or `dup_claims > matched`.

**[HIGH] `score_by_severity()` severity accuracy can exceed `1.0`** - `line 83-85`, with `line 80-81`
- What: `d["matched"]` is set to the number of distinct matched truths (`len(hits[sev])`), but `d["sev_ok"]` is incremented once per `MatchRecord`. `severity_acc = sev_ok / matched` therefore mixes a per-record numerator with a per-distinct-truth denominator.
- Trigger: two matches for the same truth and same severity, e.g. `truth 1 severity High`, matches `[(1, High), (1, High)]`. Then `matched=1`, `sev_ok=2`, and `severity_acc=2.0`. With one `High` and one `Low` match for the same truth, `severity_acc=1.0` even though only one of two pairs agrees.
- Impact: per-severity severity agreement is mathematically impossible and misleading.
- Fix: pick one semantic. For per-pair accuracy, add per-severity pair counts and compute `sev_ok_pairs / sev_pairs`. For distinct-truth accuracy, count distinct truth numbers where `m.scan_severity == sev` and divide by `len(hits[sev])`. Do not divide per-record `sev_ok` by distinct-truth `matched`.

**[MEDIUM] Precision/recall and unmatched counts can go out of range or negative** - `line 31`, `line 46-47`, `line 55-56`
- What: `matched = len(matches)` is assumed to be `<= len(scan)`, and `distinct_truths` counts truth numbers in `matches` even if they are not in `truth_paid`. There is no validation or dedupe by scan-finding id.
- Trigger: a match references an unknown `truth_number` (`recall > 1.0`, `unmatched_truths < 0`); or `matches` contains duplicate/multiple records for one scan finding (`precision > 1.0`, `unmatched_scan < 0`).
- Impact: headline precision/recall can exceed `1.0`, and the numerator ledger contains impossible negative counts.
- Fix: validate `0 <= matched <= n_scan` and every `m.truth_number in sev_by_truth`. If `MatchRecord` can represent multiple truths per scan finding, dedupe matched scan findings by scan id before computing precision and `unmatched_scan`. Raise `ValueError` on invalid data rather than silently computing.

**[MEDIUM] `None` severity/truth-number ambiguity skips or credits invalid matches** - `line 33`, `line 76-78`
- What: `sev_by_truth.get(m.truth_number)` returns `None` both for an unknown truth and for a known truth whose severity is `None`. In `score()`, an unknown truth with `scan_severity=None` compares equal to `None` and counts as a severity match. In `score_by_severity()`, `if sev is None: continue` skips known truths that legitimately have severity `None`.
- Trigger: `MatchRecord(truth_number=999, scan_severity=None)` with no truth `999`; or `truth_paid` containing a truth with `severity=None` and a match for it.
- Impact: severity accuracy is inflated by invalid matches, and per-severity metrics silently omit `None`-severity truths.
- Fix: use a sentinel or explicit membership test: `if m.truth_number not in sev_by_truth: continue` (or count as invalid). Only compare severities when both are present, and explicitly decide whether `None` is a valid severity category.

**[LOW] `score_by_severity()` consumes `truth_paid` twice; one-shot iterables crash or return empty** - `line 69`, `line 71`, `line 79`
- What: `truth_paid` is iterated at `line 69` to build `sev_by_truth` and again at `line 71` to build `out`. If it is a generator/iterator, the second loop sees nothing, so `out` and `hits` are empty. A later match with a known truth then hits `hits[sev]` and raises `KeyError`.
- Trigger: `score_by_severity((t for t in truths), matches)`.
- Impact: unhandled `KeyError` or silently empty per-severity metrics.
- Fix: materialize at entry: `truth_paid = list(truth_paid)` and `matches = list(matches)`.

**[LOW] Per-severity `severity_acc` reports undefined as measured `0.0`** - `line 85`
- What: when `d["matched"] == 0`, `severity_acc` is set to `0.0`. In `score()`, an undefined severity accuracy is flagged in `undefined`; here there is no flag, so an unmeasured ratio looks like a measured zero.
- Trigger: a judged severity exists in `truth_paid` but no match exists for any truth of that severity.
- Impact: consumers cannot distinguish “no matched pairs” from “all matched pairs disagreed”.
- Fix: return `None` for undefined per-severity ratios or include an `undefined` list per severity. Keep `0.0` only when `matched > 0`.

**[LOW] Duplicate `issue_number` in `truth_paid` corrupts severity maps and counts** - `line 32`, `line 69`, `line 73`
- What: `sev_by_truth` dict comprehension silently keeps the last severity for a duplicate `issue_number`, while `n_truth` / `out[...]["truths"]` count each duplicate entry. Matches for that issue number are attributed only to the last severity.
- Trigger: `truth_paid` contains two entries with the same `issue_number` and different severities.
- Impact: recall denominators are inflated, per-severity recall/severity are misattributed, and `severity_acc` uses the wrong judged severity.
- Fix: validate `issue_number` uniqueness at function entry and raise `ValueError`, or define and implement an explicit duplicate policy.

## Missing safeguards
- Validate that `scan`, `truth_paid`, and `matches` are non-`None` sequences/lists; materialize iterables at entry.
- Validate `elapsed_s` is a finite non-negative number.
- Validate `dup_claims` is an integer in `[0, matched]` and derive it from `matched - distinct_truths` instead of trusting the caller.
- Validate every `m.truth_number` belongs to `truth_paid`, and every `m.scan_severity` is a valid severity or explicitly handled `None`.
- Validate `matched <= n_scan`; dedupe by scan-finding id if `MatchRecord` can represent multiple truths per scan finding.
- Validate `truth_paid` issue numbers are unique.
- Add invariant tests/assertions: all ratios in `[0, 1]`; `unmatched_scan >= 0`; `unmatched_truths >= 0`; sum of per-severity distinct matched truths `<= distinct_truths`; `sev_ok <= matched` in both functions.
- Add tests for: empty scan with non-empty matches, empty truth set, no matches for a severity, duplicate matches for one truth, unknown truth in matches, `None` severity, generator input, and out-of-range `dup_claims`.