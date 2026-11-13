# Colibri review — repo_memory/colibri.py (bug)

- **Source:** `C:\Users\User\source\repos\repo-memory\repo_memory\colibri.py`
- **Model:** claude-fable-5 (in-session), gating grok-4.3 external finding
- **sha256:** `a4a2c1cfe0436a672ba61510f72162c0ee42a027c161bacda25a05cdd8db9548`
- **Date:** 2026-09-02
- **Mode:** bug
- **Context pack:** this is the `.colibri_reviews` archive PARSER that feeds recall; canonical manifest shape is the `entry["modes"]` contract (COLIBRI-ARCHIVE-SCHEMA remediation); silent record loss is the top severity class here. First review of this file (repo-memory had no `.colibri_reviews/` before this session).
- **Verification:** confirmed by reading `load_reviews` lines 277-290 directly.

## Verdict
One real silent-skip defect in the archive parser; downgraded from the external HIGH to MEDIUM because the underlying `.md` is not destroyed (transient for OSError, permanent only under genuine decode corruption).

## Bugs & vulnerabilities

**[MEDIUM] Unreadable/undecodable review `.md` is silently dropped from recall** — `load_reviews` line 289-290
- What: `except (OSError, UnicodeDecodeError): continue` swallows a failed `path.read_text(encoding="utf-8")` with no log, no counter, no stderr line.
- Trigger: any `.md` under `.colibri_reviews/` that is momentarily locked/permission-denied (OSError) or genuinely not-UTF-8 (UnicodeDecodeError).
- Impact: that review — and its findings — vanish from the recall index for the run, in both the target repo and any mirror, with no signal. For a durable-archive parser this is the invisibility class the schema remediation already fought; a decode-corrupt file becomes permanently invisible. The file itself survives on disk (not destroyed), hence MEDIUM not HIGH.
- Fix: log before continuing — `print(f"  WARNING: skipping unreadable review {path}: {type(exc).__name__}", file=sys.stderr)` — and consider `errors="replace"` for the decode so a partially-corrupt review still surfaces its readable findings rather than disappearing.

## Missing safeguards
- The oldest-first sort + last-writer-wins dedup (documented, lines 263-292) is a deliberate, correct design (newest review supersedes) — not a finding.
