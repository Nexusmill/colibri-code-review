# bug - colibri_bounty/runops/collector.py (Phase-D debug + remediation record)

- model: in-session GLM-5.3 (account:zai-individual-coding-plan)
- sha256: 83291f00fde5c1f5b7ec69be14bc00e16b7b3db0791c1a9dd79fd3553d9a2f0d
- date: 2026-10-30 23:00
- mode: bug (Phase D debug - postrun RUN-INTEGRITY-FAILURE, caught twice)
- context pack: junk/or_research/v4lend_corrected/postrun_report.md
  (claimed 946/29/428/132 vs own-log recount 309/0/164/0);
  postrun.resolve_session_log + _bare_session_id (the reference pattern);
  health.evaluate window semantics (error_window_s=1800, starvation rule);
  tests/test_runops*.py fixture map; G35 remediation_manifest (no prior
  collector rows).
- posture: colibri/local-reviewer unresolved -> SKILL.md fail-open

## Verdict
Shippable after the fix: the one real defect (stale-log inflation) is
root-caused, fixed, RED-first-tested, and proven in parity against the
production data. Biggest residual risk: a future hound rename of the
debug-log naming convention makes the collector read nothing (fail-honest
zeros; postrun breaks identically on the shared pattern).

## Finding (CONFIRMED - executed)
- verbatim anchor: `for log_path in sorted(debug_dir.glob('*.log')):`
  (pre-fix, _scan_debug_logs; same shape in _scan_interactions)
- trigger: any fresh collector process over a project whose .debug/
  holds logs from prior sessions (offsets are in-memory only -> every
  *.log parsed from byte 0 on poll 1)
- producing caller: the run launcher (junk/or_research/launch_*.py)
  starts the collector before the run on the persistent hound project
- broken behavior: funnel counters = sum over ALL sessions' logs
  (corrected run: 946 analyst_steps / 29 formed claimed vs 309/0 real);
  stale error lines stamped with fresh time.time() into the 1800s
  window (false RED/auto-pause risk) and the formation-starvation alarm
  blinded (stale formed>0 masks a true 0)

## Fix (this commit)
_session_log_glob scopes BOTH scanners to the picked session's own
debug_agent_<id>*.log (no session -> read nothing); _reset_session_state
on picked-session identity change; first-sight non-empty log = history
(funnel + lifetime errors count, fresh window stamps do not). Real-data
parity: 10 accumulated logs in dir, funnel == postrun recount EXACTLY
(309/0/164/0), 0 fresh window events. Tests: 5 new RED-first tests;
suite 944/1 skipped.

## Sibling ledger
funnel glob APPLY; _parse_chunk window stamps APPLY (history flag);
_scan_interactions glob APPLY; _build_metrics advance baselines APPLY;
postrun.resolve_session_log ADJUDICATED no-change (reference); page.py
ADJUDICATED (never reads .debug); _scan_hypotheses ADJUDICATED (live
file count, not log-derived); taxonomy.classify ADJUDICATED (stateless).
