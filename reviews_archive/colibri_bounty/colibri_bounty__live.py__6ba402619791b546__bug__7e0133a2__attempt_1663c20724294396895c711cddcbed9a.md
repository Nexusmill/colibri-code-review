# BUG review: colibri_bounty\live.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\live.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:34
- tokens: in 3971 / out 30494
- est cost: $0.0187

---

## Verdict
Not safe to ship as-is: the program-wide spend check is a non-atomic read that can be bypassed by concurrent runs or stale ledger reads, and several CLI inputs (`--frontier-usd`, `--top`, empty `COLIBRI_PROGRAM_LEDGER`) crash with tracebacks or silently produce wrong packets. Biggest risk: the ceiling check can be defeated by a TOCTOU race, allowing spend past `CEILING_USD`.

## Bugs & vulnerabilities
**[HIGH] Non-atomic ceiling check and inconsistent ledger reads** - `line 164` (also 165, 167, 168, 177)
- What: `ledger.total()` is read five separate times. The refusal decision at line 164, the note at 165/167, the headroom at 168, and the packet field at 177 can all observe different values. The check is read-only and does not reserve, so two concurrent `--frontier` runs can both pass and then spend past `CEILING_USD`.
- Trigger: Concurrent live runs, or another process (including the frontier pass) writing the program ledger between reads.
- Impact: Program-wide spend ceiling can be exceeded; packet reports inconsistent spend/headroom.
- Fix: Read `total = ledger.total()` once and use it everywhere. If this is meant to enforce the ceiling, use an atomic reserve/commit API on `SpendLedger` or have the frontier pass perform the check-and-record atomically.

**[MEDIUM] Unhandled `float()` on `--frontier-usd`** - `line 157`
- What: `float(getattr(args, "frontier_usd", 1.0))` raises `ValueError` for non-numeric strings and `TypeError` for `None`/wrong types; the rest of the function uses clean `return 2` refusals.
- Trigger: `--frontier --frontier-usd abc`, or programmatic `args.frontier_usd = None`.
- Impact: Traceback and exit 1 instead of a loud refusal; no packet.
- Fix: Parse in a `try/except (TypeError, ValueError)` and print/return 2, or set `type=float` in argparse.

**[MEDIUM] `--top` negative slice / invalid conversion** - `line 174`
- What: `int(getattr(args, "top", 10))` can raise `ValueError`/`TypeError` for non-integer values, and negative values are silently accepted. `finalists[:-1]` returns all but the last finalist instead of top N or an error.
- Trigger: `--top -1`, `--top=-5`, `--top abc`, `args.top = None`.
- Impact: Packet silently contains the wrong finalists (drops the lowest-ranked ones) or crashes.
- Fix: Parse with `type=int` in argparse and validate `top >= 0`; return 2 for negative/non-integer.

**[MEDIUM] Unknown severity string silently scores 0.0** - `line 139`
- What: `weights.get(f.get("severity", ""), 0.0)` returns 0.0 for any string not in the weights map. The code already refuses non-string severity to avoid a silent 0.0 (lines 100-106), but misses unknown strings (typos, case mismatches, new severities).
- Trigger: A dump with `"severity": "HIGH"` while `pf.SEVERITY_WEIGHTS` keys are `"High"`, or a typo like `"Hihg"`.
- Impact: The finding gets score 0.0 and sorts to the bottom, potentially dropped from `--top`; silent false negative.
- Fix: Validate `severity` against `weights` (case-normalize if appropriate) and refuse loudly or warn if unknown.

**[MEDIUM] Direct `exec` confirmed can downgrade evidence** - `line 134` (and 135)
- What: When `f.get("exec") == "confirmed"`, `ev` is overwritten with `pf.evidence_score("exec")` instead of `max(ev, pf.evidence_score("exec"))`. The corroboration path at lines 137-138 uses `max`, so the direct path is inconsistent.
- Trigger: A finding whose owning tier has an evidence score higher than `evidence_score("exec")` and whose `exec` field is `"confirmed"`.
- Impact: Finalist score is understated, potentially changing ranking.
- Fix: Use `ev = max(ev, pf.evidence_score("exec"))` for the direct case too.

**[MEDIUM] Empty `COLIBRI_PROGRAM_LEDGER` resolves to current directory** - `line 40` (and 39-43)
- What: `os.environ.get("COLIBRI_PROGRAM_LEDGER", default)` returns `""` when the variable is set but empty. `Path("")` is `Path(".")`, so `pf.SpendLedger` receives a directory path instead of the default ledger file.
- Trigger: `COLIBRI_PROGRAM_LEDGER=` (empty) in the environment.
- Impact: `SpendLedger` likely raises `IsADirectoryError`/`OSError` when opening the ledger, crashing with a traceback; or it may write to an unexpected location.
- Fix: Treat empty env var as unset: `env = _os.environ.get("COLIBRI_PROGRAM_LEDGER"); ledger_path = Path(args.ledger) if getattr(args, "ledger", None) else Path(env) if env else default`. Also validate `ledger_path` is not a directory.

**[LOW] Unhandled output path errors and non-atomic write** - `line 32` and `line 185`
- What: `out_path.parent.mkdir(...)` and `out_path.write_text(...)` can raise `FileExistsError`, `PermissionError`, `IsADirectoryError`, `OSError` (disk full). None are caught. The write is also non-atomic.
- Trigger: `--out /tmp` (existing directory), parent path is a file, read-only directory, disk full.
- Impact: Traceback, no clean error; partial/truncated JSON packet if interrupted.
- Fix: Validate `out_path` is not a directory; wrap mkdir/write in `try/except OSError` and return 2 with a message; write to a temp file and `os.replace` for atomicity.

**[LOW] `json.dumps` can emit non-standard NaN/Infinity** - `line 185`
- What: `json.dumps` defaults to `allow_nan=True`, so if any float in the packet is NaN/Infinity (e.g., `ledger.total()` returns non-finite, or `frontier_headroom` is non-finite), the output contains `NaN`/`Infinity`, which is not valid JSON.
- Trigger: Corrupt/non-finite ledger total or headroom.
- Impact: Downstream JSON parsers reject the packet.
- Fix: Validate ledger totals are finite; use `allow_nan=False` and catch `ValueError` to fail loudly.

## Missing safeguards
- No validation that `s5.union_findings` returns a list and a dict; `info.get` at line 175 and `for f in union` at line 129 assume shapes.
- The `tier` and `exec` fields inside findings are not coerced/validated, unlike `title`/`severity`/`detail`/`path`; if `s5.union_findings` ever preserves a non-string `tier`, `pf.evidence_score` may crash.
- No check that `pf.evidence_score` and `weights.get` return numeric values before `round(ev * sev_w, 3)` at line 148.
- All-empty tier dumps produce a 0-finalist success packet, which can mask scanner failures; consider warning or failing if every dump is empty.
- No size limit on `p.read_text`/`json.loads` (memory DoS with huge dumps).
- No tests for concurrent ledger modification, negative `--top`, invalid `--frontier-usd`, unknown severity strings, empty `COLIBRI_PROGRAM_LEDGER`, and output path errors.
- `json.loads` rejects valid JSON files with a UTF-8 BOM; use `utf-8-sig` or strip BOM if scanners can emit it.