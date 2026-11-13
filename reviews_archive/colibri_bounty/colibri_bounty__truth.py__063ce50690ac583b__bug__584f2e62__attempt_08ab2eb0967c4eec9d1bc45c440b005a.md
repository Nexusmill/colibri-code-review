# BUG review: colibri_bounty\truth.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\truth.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:43
- tokens: in 6941 / out 39090
- est cost: $0.0242

---

## Verdict
Not safe to ship. The single biggest risk is that missing/duplicate issue numbers are mapped to `0` and then used as a dict key for duplicate-cluster resolution, so a malformed or incomplete dump can silently merge the wrong findings and change the collapsed denominator.

## Bugs & vulnerabilities

**[HIGH] Cross-reference resolution collapses on non-unique issue numbers** - `line 200-203`
- What: `by_issue` is keyed by `f.issue_number`, but `parse_judging_issues` maps absent/None numbers to `0` (line 127). Multiple findings can share the same number (especially `0`). When two different title groups both contain a finding with number `0`, `by_issue[0]` keeps only the last one. A `Has Duplicates` body citing `#0` then unions the citing group with an arbitrary, order-dependent group.
- Trigger: Two paid findings with missing `number` fields in different title groups; one has `has_duplicates=True` and its body cites `#0` (or a duplicated real issue number).
- Impact: Spurious or missed duplicate clusters, silently changing the collapsed denominator and the oracle’s perfect-score proof.
- Fix: Map issue numbers to a set of title keys and only union when the reference resolves to exactly one key; or skip refs to `0`/non-unique numbers; or assign unique synthetic issue numbers for missing values at parse time.

**[HIGH] `valid_findings` mutates and returns its input objects, corrupting earlier results** - `line 162-166`, `line 235-242`
- What: The function writes `also_reported_by`, `merge_kind`, `cluster_severities`, and `cluster_sponsors` directly onto the `JudgedFinding` instances in the caller’s `fs` list, then returns those same instances. A later call resets those fields on entry (lines 162-166), mutating objects that a previous call already returned.
- Trigger: `r1 = valid_findings(fs, paid=("High",)); r2 = valid_findings(fs, paid=("Medium",));` then inspect `r1[0].also_reported_by` — it has been reset to `()`.
- Impact: Any consumer computing truth under multiple policies gets corrupted disclosure data; `truth_digest` on the first result changes when the second call runs. Also not thread-safe.
- Fix: Do not mutate inputs. Build new `JudgedFinding` objects for representatives (e.g. `dataclasses.replace`) or deep-copy `fs` at the start.

**[HIGH] Missing issue numbers become `0`, so `valid_findings` can return duplicate truth IDs** - `line 127`, `line 231-244`
- What: `parse_judging_issues` silently converts missing/None issue numbers to `0`. `valid_findings` returns representatives whose `issue_number` is taken from the input. If two different paid findings both lack a number, the output contains two rows with `issue_number == 0`.
- Trigger: Two paid findings with different titles and missing `number` fields.
- Impact: Duplicate truth IDs break the matcher’s one-to-one contract and make `truth_digest` ordering unstable.
- Fix: Reject or skip findings without a positive issue number, or assign unique synthetic IDs (e.g. negative numbers) and disclose them.

**[MEDIUM] `truth_digest` omits cluster composition, so it can miss truth movement** - `line 254-255`
- What: The digest row is `(issue_number, severity, sorted(title_key(title)), sorted(also_reported_by))`. It does not include `cluster_severities`, `cluster_sponsors`, `merge_kind`, or the issue numbers/wardens of non-representative cluster members.
- Trigger: A multi-member cluster gains/loses a member with `warden=""` (so `also_reported_by` is unchanged), or a member’s severity changes while the representative’s severity is unchanged.
- Impact: The “truth moved or scanner moved” check silently passes when truth moved.
- Fix: Include `cluster_severities`, `cluster_sponsors`, `merge_kind`, and a sorted tuple of member signatures (at least `(issue_number, warden, severity)`) in the digest row.

**[MEDIUM] Non-string title raises unhandled `AttributeError` and aborts contest selection** - `line 122`, `line 286`
- What: `title = (i.get("title") or "").strip()` assumes a string. A non-string title (e.g. `123` or `["x"]`) raises `AttributeError`. `select_contests` only catches `(json.JSONDecodeError, OSError, ValueError, TypeError)`.
- Trigger: A judging JSON entry with `"title": 123`.
- Impact: One malformed contest crashes the entire selection process instead of recording an `unreadable-judging-json` skip.
- Fix: Coerce/validate the title (e.g. `str(i.get("title") or "").strip()`), or catch `AttributeError` in `select_contests`.

**[MEDIUM] `_duplicate_refs` only strips backtick fences; tilde-fenced code leaks refs** - `line 39`, `line 60`
- What: `_FENCE_RE` matches only triple-backtick fences. Markdown also supports `~~~` fences. A `Has Duplicates` body with a tilde-fenced block containing a bare `#123` (not caught by the annotation guard) is treated as an in-dump citation.
- Trigger: A body like `~~~\n#123\n~~~` inside a `Has Duplicates` finding.
- Impact: Spurious duplicate clusters, denominator collapse.
- Fix: Extend `_FENCE_RE` to handle `~~~` fences (and add tests for both fence styles).

**[MEDIUM] `select_contests` silently succeeds on a missing `issues_dir` and crashes on bad bounds** - `line 278`, `line 294-299`, `line 307`
- What: `Path(issues_dir).glob(...)` returns an empty iterator if the directory does not exist, so the function returns `([], [])` with no skips. Separately, `min_valid`, `max_valid`, and `want` are compared directly; passing `None` or a non-number raises `TypeError` outside the per-contest `try`.
- Trigger: `select_contests(dir, "missing_dir")` or `select_contests(dir, issues_dir, min_valid=None)`.
- Impact: Silent empty selection or unhandled crash, violating the “a skip must never render as an empty success” contract.
- Fix: Validate `issues_dir` exists and is a directory; validate `want`/`min_valid`/`max_valid` types (or default `None` explicitly) and raise a clear error or return a disclosed skip.

**[LOW] Non-string label names can crash `cluster_sponsors`** - `line 132-133`, `line 239-242`
- What: `names` can contain non-string values (e.g. a label dict with `"name": null` or a list). These flow into `sponsor_labels` and then into `sponsors.update(...)`; a non-hashable value raises `TypeError`, and a mix of `None` and strings makes `tuple(sorted(sponsors))` raise `TypeError`.
- Trigger: Malformed label `{"name": null}` or `{"name": ["x"]}`.
- Impact: `valid_findings` crashes; in `select_contests` it is caught as `unreadable-judging-json`, but direct callers crash and the contest is skipped for the wrong reason.
- Fix: Filter label names to `str` before using them (e.g. `n for n in names if isinstance(n, str)`).

## Missing safeguards
- No validation that `issues` is a list of dicts; a top-level dict or non-list silently yields empty truth.
- No validation that `title`/`body` are strings; non-string values raise `AttributeError`/`TypeError`.
- `load_truth` uses `utf-8` instead of `utf-8-sig`; a BOM makes a valid dump look unreadable.
- `select_contests` does not check that `issues_dir` exists or is a directory.
- `valid_findings` accepts one-shot iterators for `fs` and `paid`; `fs` is consumed by the reset loop, and `paid` is exhausted by membership tests.
- `_duplicate_refs` does not handle tilde fences or indented code blocks, and the annotation guard rejects trailing whitespace (`#1 325   ` survives as a ref).
- No tests for duplicate issue numbers, missing numbers, non-string fields, repeated `valid_findings` calls on the same list, or concurrent calls.