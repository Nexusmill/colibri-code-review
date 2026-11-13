# BUG review: colibri_bounty\cli.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\cli.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:33
- tokens: in 5365 / out 24888
- est cost: $0.0155

---

## Verdict
Not safe to ship as-is. The single biggest risk is the unconditional `from . import live as _live` in `main()` (line 208), which makes every subcommand fail if the `live` module has any import-time error (e.g., a missing optional dependency). Path traversal via `--contest` and a NaN-based bypass of `--max-cost` are also serious.

## Bugs & vulnerabilities

**[HIGH] Unconditional `live` import breaks all subcommands** - `line 208`
- What: `from . import live as _live` runs before argument parsing, so any import-time failure in `live.py` (missing optional deps, syntax error) aborts every command, including `status`, `solodit`, `mirrors`.
- Trigger: Run any subcommand when `colibri_bounty.live` cannot be imported.
- Impact: Entire CLI unusable; unhandled `ImportError`.
- Fix: Move the import inside `cmd_live` or import lazily inside the `live` subparser setup (e.g., `v.set_defaults(fn=lambda a: __import__('colibri_bounty.live', fromlist=['cmd_live']).cmd_live(a))`).

**[HIGH] Path traversal / absolute path injection via `--contest`** - `lines 83-91, 119, 135`
- What: Contest names from `--contest` are interpolated directly into filesystem paths: `issues_dir / f"{c}-judging.json"` and `sherlock_dir / f"{c}.tar.gz"`. If `c` is absolute (`/etc/passwd`) or contains `..`, `Path` join escapes the intended directory.
- Trigger: `colibri-bounty replay --contest /etc/passwd` or `--contest ../../etc/passwd`.
- Impact: Reads arbitrary files as judging JSON and tarball; can be used for file-existence probing and feeding attacker-controlled data into the scanner (potentially leading to arbitrary file write if `run_replay` extracts the tarball unsafely).
- Fix: Validate contest names against a safe pattern (e.g., `^[A-Za-z0-9_.-]+$`) and reject absolute paths or any path separators. Use `Path(c).name` and ensure it equals `c`.

**[HIGH] Cost cap bypass with NaN** - `lines 116, 143-144`
- What: `--max-cost` is parsed as `float`, so `nan` is accepted. All comparisons with NaN are False: `spent >= max_cost` and `spent > max_cost` never trigger. Additionally, if a scanner reports `cost_usd = nan`, `spent` becomes NaN and comparisons remain False.
- Trigger: `colibri-bounty replay --max-cost nan` or a scanner returning `{"cost_usd": nan}`.
- Impact: The run-level LLM spend cap is completely bypassed; unlimited spend possible.
- Fix: Validate `max_cost` is finite and non-negative (`math.isfinite(max_cost) and max_cost >= 0`), and validate `cost_usd` is finite before adding to `spent`.

**[MEDIUM] Unconditional `P2Scanner` import breaks oracle/stub replay** - `line 106`
- What: `from .p2_scanner import P2Scanner` executes for every `replay` run, even when `--run` is `oracle` or `stub`. If `p2_scanner` has optional dependencies that are missing, the command fails before the run type is checked.
- Trigger: `colibri-bounty replay --run oracle` without `p2_scanner` dependencies installed.
- Impact: Basic replay functionality is broken; unhandled `ImportError`.
- Fix: Move the import inside the `elif args.run == "p2":` branch (and keep the `p2x` import inside its branch).

**[MEDIUM] Auto-selection does not validate code tarball existence** - `lines 95-99` (vs `85-91`)
- What: In the auto-selection branch, `missing` only checks for missing judging dumps. The explicit `--contest` branch checks both judging dumps and `.tar.gz` tarballs. An auto-selected contest with a judging dump but missing tarball proceeds to `run_replay`.
- Trigger: Corpus has a judging dump but the corresponding `sherlock/<name>.tar.gz` is missing.
- Impact: Unhandled exception during replay.
- Fix: Add the tarball check to the `missing` list: `if not (issues_dir / f"{n}-judging.json").is_file() or not (sherlock_dir / f"{n}.tar.gz").is_file()`.

**[MEDIUM] Reused `StubScanner` instance across contests** - `lines 105, 134`
- What: A single `stub = scannerm.StubScanner()` is created outside the loop and reused for every contest when `--run stub`. If `StubScanner` maintains cumulative `last_stats` or internal state, cost is double-counted and results may be wrong.
- Trigger: `--run stub` with multiple contests and a stateful stub implementation.
- Impact: Incorrect spend accounting, false budget cap triggers, incorrect metrics.
- Fix: Instantiate a new `StubScanner` per contest, or explicitly reset its state before each run.

**[MEDIUM] `--want 0` silently becomes 10** - `line 70`
- What: `want = getattr(args, "want", None) or 10` treats `0` as falsy, so `--want 0` is ignored and defaults to 10.
- Trigger: `colibri-bounty replay --want 0`.
- Impact: User cannot request an empty selection; unexpected behavior.
- Fix: `want = args.want if getattr(args, "want", None) is not None else 10` and validate `want >= 0`.

**[MEDIUM] Missing mirror status treated as success** - `line 51`
- What: `all(v.get("status") != "error" for v in results.values())` treats a missing `"status"` key as success because `None != "error"` is True.
- Trigger: A receipt dict without a `"status"` key.
- Impact: Failed mirror sync silently reported as success; exit code 0.
- Fix: Check `v.get("status") == "ok"` or explicitly treat missing status as an error.

**[MEDIUM] p2/p2x guard ignores `BOUNTY_LLM_MODEL`** - `line 107`
- What: The guard only checks `OPENROUTER_API_KEY`, but the error message says `BOUNTY_LLM_MODEL` with its own key handling is sufficient. Users with `BOUNTY_LLM_MODEL` set but no `OPENROUTER_API_KEY` are blocked.
- Trigger: `--run p2` with `BOUNTY_LLM_MODEL` configured.
- Impact: p2/p2x cannot run with alternative model configuration.
- Fix: Allow `BOUNTY_LLM_MODEL` as an alternative, or remove the misleading message.

**[MEDIUM] TypeError in stats print when `files_skipped` is None** - `line 152`
- What: `st.get('files_analyzed', 0) + st.get('files_skipped', 0)` raises `TypeError` if `files_skipped` key exists with value `None`.
- Trigger: Scanner returns `last_stats` with `files_skipped: None`.
- Impact: Unhandled exception during replay.
- Fix: Use `(st.get('files_skipped') or 0)` and similarly for `files_analyzed`.

**[LOW] Database connections never closed** - `lines 26, 38, 56`
- What: `conn = _conn()` opens a SQLite connection that is never closed in any command.
- Trigger: Repeated calls to `main()` in a long-running process (tests, embedded).
- Impact: File handle/connection leak.
- Fix: Use `with contextlib.closing(_conn()) as conn:` or `try/finally: conn.close()`.

**[LOW] `cmd_status` does not create parent directory before writing** - `lines 59-60`
- What: `write_status_md` writes to `config.PROJECT_DIR / "docs" / "CORPORA_STATUS.md"` without ensuring the `docs` directory exists. `cmd_replay` does `out.parent.mkdir(...)`.
- Trigger: `status --write` when `docs` directory is missing.
- Impact: `FileNotFoundError`.
- Fix: Create parent dirs before writing, e.g., `(config.PROJECT_DIR / "docs").mkdir(parents=True, exist_ok=True)`.

**[LOW] `--out` allows arbitrary file write** - `lines 172-175`
- What: `--out` is user-controlled and passed to `Path.write_text` after creating parent dirs, with no restriction to the project directory.
- Trigger: `--out /etc/cron.d/evil` or `--out ../../outside.md`.
- Impact: Arbitrary file write if the CLI is run with elevated privileges or untrusted arguments.
- Fix: Restrict `--out` to a safe base directory, or validate it does not escape the intended output tree.

**[LOW] Silent cost omission when `last_stats` is empty** - `line 140`
- What: `if getattr(sc, "last_stats", None):` skips cost accounting when `last_stats` is an empty dict, even if the scanner incurred cost.
- Trigger: Scanner returns `last_stats = {}` despite spending.
- Impact: Budget overrun not detected; `spent` understated.
- Fix: Check `if getattr(sc, "last_stats", None) is not None:` or always attempt to read cost.

**[LOW] Negative numeric CLI arguments not validated** - `lines 186, 188, 198, 218`
- What: `--max-pages`, `--limit`, `--want`, `--top` accept negative integers with no validation.
- Trigger: `--max-pages -1`, `--limit -5`, `--want -1`, `--top -1`.
- Impact: Downstream undefined behavior (infinite loops, unexpected selection, errors).
- Fix: Add a non-negative integer type or validate after parsing.

## Missing safeguards
- No `try/except` around external calls (`solodit.sync_findings`, `github_corpora.sync_org`, `mirrors.sync_all`, `status.corpus_status`, `truth.select_contests`, `replay_runner.run_replay`). Any exception produces a raw traceback instead of a clean error message.
- No validation that `results` from `mirrors.sync_all` is a dict of dicts with a `"status"` key.
- No validation that `stats` from `github_corpora.sync_org` contains an `"errors"` key.
- No validation that `rep` from `solodit.sync_findings` has a `"status"` attribute.
- No validation that `selected` from `truth.select_contests` is a list of `(name, count)` tuples.
- No check that `sherlock_dir` and `issues_dir` exist before use.
- No tests for path traversal, NaN cost, empty `last_stats`, or missing tarballs.