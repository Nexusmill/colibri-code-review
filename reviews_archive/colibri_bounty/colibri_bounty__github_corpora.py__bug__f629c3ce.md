# Colibri review - colibri_bounty/github_corpora.py (bug, external pass)

- source: colibri_bounty/github_corpora.py
- model: qwen/qwen3.8-27b (OpenRouter, owner-dispatched external pass; off the gate
  ladder by explicit owner order)
- sha256: f629c3cea6f27f946851a03389d2844848c153b7442470b2f973ae291abff4bf
- date: 2026-10-24 18:00
- mode: bug
- prompt: colibri/bug@1 (cache; Langfuse offline - fail-open)
- DISPATCH NOTE (recorded honestly): the first attempt at the tool's default
  effort=high returned an EMPTY response (reasoning consumed the completion
  ceiling; $0.0934 burned, usage printed in the run log); the tool auto-retried
  once at effort=medium, which produced this review. The per-file cost below
  includes the burned attempt.
- context pack: P0 sync role (org repos -> tarballs + sherlock issues, resumable),
  invariants (concatenated gh JSON re-split; cursor skip only inside the FULLY
  recorded prefix; fetch_issues None-on-nothing; dry_run writes nothing),
  RSI-0001/RSI-0007.

## Result - no findings (new: 0)

Traced and cleared: `split_concat_json` (JSONDecoder.raw_decode handles braces
inside strings/escapes/nesting; empty input -> []); the cursor logic (`r.name >
start_after` -> process; recordedness check otherwise; last_attempted set on every
iteration so resume names the true boundary; no off-by-one); dry_run writes nothing
(plan + continue before any INSERT/UPDATE/fetch; SELECTs and is_file only);
partial tarball writes are `.part` + atomic `tmp.replace(dest)` (a crash leaves no
destination to mistake for complete); `fetch_issues` failure -> None + report error
+ failure_seen raise with NO github_repos row (retried next run, no silent skip);
report/counter consistency across fetched/skipped/errors/issues variants,
limited_out and plan_tail; path construction (API-constrained names, no traversal);
limit=0 semantics; ON CONFLICT upserts clear the alternate issues column
(no stale carry-over). Empty pass recorded honestly per the colibri lock rule.

## Verification protocol (local agent, current bytes)
- No finding to adjudicate; the review's structural claims (atomic rename, dry-run
  ordering, cursor variables) read consistently with the FUNNEL_LAYERS L1
  description of the sync lane.
- Model-type 1 of 3 toward the three-model lock at this sha.
