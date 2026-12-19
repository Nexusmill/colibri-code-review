# GATE_EVIDENCE_DOCKET.md - what the gate has caught (the running case)

> Owner order 2026-08-31: *"keep a manifest of everything the adversary catches and
> forces you to remediate as an evidence docket to further bolster the case for this
> gate and layered structure."* Machine-readable twin: `gate_evidence.json` (the row of
> record - this page is the readable summary). **Covenant: every catch that forces a
> remediation gets a row in the same working session as the catch. Rows are never
> deleted.** False rebuttals are the strongest evidence in the file: they prove the
> founding thesis - authors, AI agents included, defend invented claims about code
> they have not read.

## The scoreboard (as of 2026-09-16)

> **2026-11-12 count note:** the machine twin (`gate_evidence.json`) is the row of record and now
> carries **474 entries** (EV-001..EV-485 plus named rows); the per-row list below is the
> 2026-09-16 snapshot (95 rows) and is NOT the current count.

- **95 evidence rows**, one line each (the running summary from EV-020; the full rows, including
  EV-001 through EV-019, are in `gate_evidence.json`):
  - EV-020: a phase-2-sweep gate BLOCK caught two confident-wrong claims in the agent's OWN gated review deliverables — a dropped finding + a false "ten locations" count.
  - EV-021: while gating the sweep's OWN remediation, the gate CRASHED on a malformed-200 from OpenRouter — a documented-but-deferred MEDIUM in the gate's own `_call_one_model` — blocking its own commit until fixed; the fail-closed crash is what surfaced it.
  - EV-022: hardening the harness_guard residuals took **eight gate rounds** — a real agent-reachable forgery route into gate state (write-denylist gaps, first-word read-allowlist, process substitution, function-shadowing, PATH hijack) or an integrity defect (author overclaims, a staging mismatch) caught nearly every round; the final secure design blocks the whole state dir from Bash with no read exemption; round 8 was a gate regex-misread settled by a byte-cited rebuttal.
  - EV-023: the gate BLOCKed a commit that would have written **live plaintext network credentials** (two device admin credentials pasted into a tracked memory-archive file) into permanent git history; content review, not path/extension filtering, is what caught it.
  - EV-024: amending EV-023, the gate BLOCKed the author's confident-wrong claim that the creds “never left the machine” — false, since the gate's own review transmits the staged diff to a remote model, so the EV-023 catch itself sent them off-machine; accepted not rebutted, the owner reaffirmed no-rotation on a no-financial-exposure basis, and the exposed enforcement gap (the gate skipped docs-only commits AND transmitted secrets to review them) was addressed by a LOCAL secret pre-scan in the gate (Tools 89df736) that catches pattern-detectable secrets on every staged file without transmitting them (residual: a bare dictionary-word password in a docs-only prose commit is caught by neither the pattern scan nor the LLM, which only reviews code — documented, a separate owner call) — which the gate then reviewed across three rounds, BLOCKing itself twice first (incl. the removed-content exfiltration flow, and an escaping bug the author introduced fixing round 1) before CLEAR).
  - EV-025: committing the HOOK-JSON-CODEPAGE fix in Nexusmill (the SessionStart grounding hook emitted cp437-corrupted JSON that Claude Code 2.1.258 rejects, silently dropping the whole grounding context), the local secret pre-scan BLOCKed on a weeks-old AGENT_STATE line whose 'token = ...' value is a 21-character all-uppercase env-var NAME (no digits, no lowercase) - a `_looks_secret` false positive on the '20+ chars, two classes' branch. Accepted, not loosened: the doc line was reworded to what it is, the floor left untouched pending an owner ruling on rejecting identifier-shaped values (which would also exempt all-caps digit-free passphrases) and on full-blob vs added-lines scanning of large historical docs). RULED the same day: the floor now requires a digit class on the long two-class branch (Tools ad641bb, TDD 51->54), and the fixtures exposed a pre-existing fail-open (unquoted letter-led hex swallowed by the bare-identifier exemption), fixed in the same commit; the gate's first review of that fix BLOCKed on a claimed docstring self-trip that the bytes refuted. Second ruling the same session: the floor scans ADDED lines only, at new-file line numbers (Tools 623bb1a, 54->56); history is the auditor's problem, not the floor's. Honest limits recorded: binary and >25 MB blobs were never scanned by the floor and still are not (the guard predates the ruling and is retained); the gate's own review of the change caught a real `.gitattributes -diff` blind spot (fixed with --text, fixture 24c) and made a mid-merge combined-diff claim that the bytes refuted (fixture 24d).
  - EV-026: wiring the new G38 skill gate at repo level (so Cowork, which executes only repo-level hooks, is gated), the gate BLOCKed with three real findings, the first MEDIUM: the project-level instance decided whether to step aside for the user-level instance by a SUBSTRING test on ~/.claude/settings.json, so a user file carrying only a PreToolUse row - exactly the shape of the change's own selftest fixture - made it skip post/stop too, nothing was ever recorded, and G-POSTURE would have denied the first source edit forever in every CLI/VS Code session with partial wiring (the gate's own "a hook bug must never brick work" invariant, violated by its own wiring); plus the installer crashing (exit 1, indistinguishable from "rows missing") on structurally wrong settings instead of REFUSING, and a mixed foreign+gate row being clobbered. All three reproduced RED then fixed GREEN (per-event, per-subcommand row detection with any-doubt-runs; one REFUSED/exit-2 path; gate-owned = every hook in the row), selftests 63->66 and 19->25, round 2 CLEAR (Tools eb86adb). Then the per-repo reviews of the generated settings files (all eight BLOCKed) caught one more real gap - 3DPrinting registers desktop-commander as `desktop-commander-local`, which the exact-name matchers could never see - fixed test-first by prefix canonicalisation + regex matchers (Tools c2b1781, selftest 70/70); their other claims (`args` "not in the schema", absolute paths, Skill post-only, fail-open) were rebutted with the documented schema, the live G39-guard evidence and the design spec - and then 3DPrinting's round 2 turned the rebuttal's own "never a block" claim against it: bare `python.exe <path>` exits CPython status 2 when the script is missing, which IS the hook protocol's block code, so a moved Tools checkout would have hard-blocked every tool and the Stop hook in every repo with no in-agent recovery. Accepted over the author's rebuttal, fixed test-first with an inline bootstrap that exits 0 on a missing script - and the review of THAT fix caught the next one: plain `python -c` puts the hooked repo's directory first on sys.path, so a repo shipping `json.py` would have run inside the gate process; fixed with `-I` isolated mode + an explicit path insert + tracebacks to stderr, proven by a poisoned-cwd process test (installer selftest 30/30, user-level rows rewired too, Tools 512d35a); the same latent brick in the G39 harness_guard rows is flagged to the owner.
  - EV-027: gating the new G38 skill-census tool (Nexusmill ff4de0d0), round 1 BLOCKed on a MEDIUM that was a scope false positive - the reviewer, which is sent code-class files only, declared the staged census record "not staged" and the manifest row a same-commit contract break; rebutted with the staged name-status bytes and accepted - plus two real LOWs fixed test-first (output directories never created, so the docstring's own example crashed after the full walk; an absent store root silently produced a confident zero for the very metric G38 polices, now a stderr warning) and one speculative LOW declined on a full two-store walk + shape probe (the reviewer weighed the decline and accepted it: unguarded shapes fail loud, the safe direction). Same session, flagged not fixed: the skill gate itself mis-denied a mid-session edit as "first source edit" after a verification-before-completion run.
  - EV-028: closing the GUARD_PORTABILITY backlog in the G39 harness guard (`.git/hooks` protection, the `-mn` false positive, `$VAR commit -n`; Tools b4f5081), the gate BLOCKed the first cut on two HIGHs - `.git/./hooks`, `.git//hooks`, `.git./hooks` and `.git/info/../hooks` all resolve to the live hook dir and all passed both the Bash regex and the file-tool adjacency test, while the author's selftest comment claimed "any case, any separator" over a battery with no such row (the exact redundant-component class EV-022 closed for `.adversary`) - then BLOCKed the fix on a third HIGH: `\.?` tolerated one trailing dot where Windows trims any run, so `.git../hooks` still passed the Bash side while the file-tool side already denied it. Every finding reproduced by probe on the pre-fix bytes and fixed test-first (deny-on-doubt regex, canonicalised segments, drive-letter strip; guard_selftest 91 -> 128); the 8.3 short-name residual was declined with rationale and settled in round 3. A security control that would have shipped trivially evasible, twice, behind a green battery.
  - EV-029: gating the Caliper twin of that fix (tools/git-guard.mjs), the gate returned CLEAR having reviewed only the test file - `.mjs`/`.cjs`/`.mts`/`.cts` were not in the code-extension set, so an ES-module security guard was routed to the docs layer and would have landed with a clearance covering only its test; Caliper's two earlier git-guard commits were never notarized as code for the same reason. The reviewer said so in its own scope sentence; the author counted the files instead of trusting the verdict. Fixed test-first in both the gate and the vendored auditor (Tools c8262b8, gate_selftest 59 -> 61); the per-repo re-vendoring and the notes it will demand for old `.mjs` commits are the owner's sweep.
  - EV-030: with the `.mjs` finally in the payload, Caliper's reviewer found a one-line ordering bug in the EV-028 canonicaliser - the `..` test ran before the trailing dot/space strip, so a Windows-trimmed `.. ` parent segment later in the path was pushed as a literal name (and, in the harness_guard twin, silently dropped), and the quoted `.git\z\.. \hooks` also slipped the Bash token class; the harness guard had CLEARed its own round 3 with the identical order an hour earlier, and the docket review of the EV-028 row then named two more members of the class from the transcribed rule alone. All fixed test-first in both guards (strip first, then pop; a dot/space run admitted before a separator). The fix's own review then caught that a "starts with .." pop threw `.git` away on `.git/.../hooks` (final shape: every all-dot segment read both ways, either adjacency denies), and the review of THAT caught two more - the widened pop reading could delete the `.adversary`/`skill_gate` segment while membership checked only that reading (a forgery path flipped to allow), and the regex's overlapping alternatives backtracked exponentially on `./` x 40, which the author's first timing rows did not reproduce and the `./` construction did. Five rounds on one rule family: canonicalise before you compare, test every check against every reading, and a second reviewer reading a port catches what three rounds on the original did not.
  - EV-031: syncing the two-weeks-stale plugin copy of the gate into the marketplace put the WHOLE gate file in front of a reviewer, which found that the docs feed (the layer built after EV-024 to scan docs-only commits locally) lacked the `--no-color --no-ext-diff` its code-feed sibling carries - `color.diff=always` paints escapes so no line starts with `+` and the docs scan receives nothing and passes silently; an external diff driver crashes the gate. Reproduced RED in the gate selftest for both triggers, fixed with the two flags, plugin re-synced. EV-008's lesson again: a full-file re-read in a new context finds what diff-scoped reviews cannot.
  - EV-032: arming the gate on a fresh repo (Blink) put the arming commit in front of a reviewer, which BLOCKed with three findings against the vendored auditor itself: HIGH - the tripwire's baseline anchor is attacker-writable repo content (a bypassing committer moves `.githooks/adversary_baseline` onto their dirty commit, the walk goes empty, false 'clean'; layer-4 CI reads the pushed baseline so it does not close the hole), proving the auditor's 'no local trick escapes' docstring overclaims the playbook's own detection-not-prevention contract; LOW x2 - malformed-but-valid-JSON notes and a non-UTF-8 filename both crash the audit at exit 1, colliding with the violations code (loud, never silent). Owner ruled rebuttal-only: the arming cleared via a factual `--context` (byte-identical vendoring contract; canonical fixes belong in Tools), with all items logged flagged-not-fixed for a Tools-side test-first pass, plus a reviewer-raised gate-side question (does `record` bind clearances to the commit tree across rebase/cherry-pick?).
  - EV-033: moving the netdiag toolkit byte-identical into Tools, the gate BLOCKed on the ARRIVING bytes: four of eight diagnostics never import `os` (dead on arrival since 2026-08-09, in the origin repo too) and the toolkit's own self-check hardcoded the old path - "byte-identical, no behaviour change" was true of the diff and no defence of the code; fixed test-first (static probe RED 4 -> GREEN 0, verify.py ALL CLEAN), CLEAR round 2; the docket gate then caught this row's own drafts twice (034227: an uncited CLEAR; 035628: that catch itself unrecorded), which pushed the probe into `Tools/netdiag/verify.py` for good (654588e).
  - EV-034: the paired 3DPrinting deletion commit BLOCKed round 1 on two scope false positives (the staged README pointer and the deleted `_reports/.gitignore` are non-code, so the reviewer never saw them) - the SECOND occurrence of the EV-027 class; rebutted with `git diff --cached --name-status`, CLEAR round 2 with the reviewer independently corroborating EV-033's missing-import defect in the deleted bytes. This row's own first draft then claimed a THIRD occurrence citing EV-023 (the credentials catch) - the docket gate BLOCKed that invented prior instance; corrected.
  - EV-035: the FIRST history rewrite of an armed repo (3DPrinting's owner-run purge) hit the push guard: main audited clean, but the guard's non-forced notes push was non-fast-forward against the remote's pre-rewrite notes, so the whole push was refused - correct - while its printed recovery (`notes merge -s cat_sort_uniq`) was WRONG for a rewrite (it re-imports notes naming commits that no longer exist); recovered live by force-pushing the rebuilt notes ref FIRST, hint fixed in Tools 491235d. The same CLEARed runbook showed FOUR live-only defects that day (dirty gitlink at preflight; a filter-repo stdin prompt hidden behind captured stdout for 2h47m; the gated-prefix baseline commit, cleared by an agent gate run before the owner reached it; this push order) - a fresh-clone rehearsal was the wrong test double for all four; runbook fixed in 3DPrinting 0bf78c9. This row's own first draft was then BLOCKed by the docket gate (124456) for claiming CLEARs it did not cite - the EV-033 class, repeated by the same author the same day.
  - EV-036: the two commits that landed the post-gate audit's 24 Phase-3-gated review records (jcodemunch-mcp e6d8eb0, deepagents-quickstarts 407cab3) each BLOCKed round 1 on the SAME scope false positive - "only the manifest is staged, every review record it indexes is missing" - while `git diff --cached --name-only` listed 39 and 11 staged paths; the reviewer receives code-class files only, so the .md records were invisible to it. THIRD occurrence of the EV-027 class (after EV-034), twice in seven minutes; rebutted with the verbatim staged list, CLEAR round 2 on identical bytes (220915, 220944). The class is now predictable enough that the author front-loads the staged path list into round 1's --context for any index-shaped commit; the EV-034 observation (feed the reviewer the staged NAME LIST of non-code paths) now has three data points.
  - EV-037: remediation item 3 in jcodemunch-mcp (index_folder branch-delta mode had never been reachable) BLOCKed twice on the author's fix being INCOMPLETE - round 1 found the warm-cache rebuild (`_patch_index_from_delta`) dropped the freshly persisted branch, so the fix held only until the first watcher event; round 2 audited the machinery the fix switched ON and found the deferred-summarizer thread and `_record_coverage` still writing branch state into the base, plus a branch-blind content dir (MEDIUM, confirmed, left open and documented). All accepted, none rebutted, three fixed RED-first, CLEAR round 3 (fe2afe5). Lesson: a fix that activates dormant code makes that code the review unit.
  - EV-038: remediation item 8 in repo-memory BLOCKed round 1 on the author's stale-row fix purging an UNCHANGED sibling's rows through a stem-keyed source (`README.md` and `docs/README.md` share `docs/README/section`); reproducing it RED showed the collision predated the fix (`replace_all` purges the whole shared source on any rebuild or delete of one file of the pair), so the repair became a stem-group rebuild; CLEAR round 2 (28846a2, local-only repo). Lesson: when a fix touches a keyed store, test the KEY's collisions - the feature fixture used distinct keys and could not see the purge.
  - EV-039: remediation item 9 in Tools BLOCKed round 1 because the author's new owner_setup selftest was VACUOUS - every Part B scenario used a missing GITEXE and died at the fix's own up-front guard, so the gh-missing / scope re-verify / per-repo-row paths it claimed to lock never ran, and one check matched the section header's word `workflow`; the reviewer also caught `http.client.HTTPException` still escaping the 'never traceback after billing' handler. All accepted; selftest rewritten to drive each path (12/12, every scenario traced by the round-2 reviewer), CLEAR round 2 (5a372a0). Lesson: when a fix adds an early return, prove every test scenario gets past it - a green count is not evidence the new code ran.
  - EV-040: the jcodemunch-mcp branch-scoped content tranche (0fe7c3a + 505d365) BLOCKed round 1 on BOTH commits - the second on two MEDIUMs in the author's own DESIGN, which the author, the advisor and the owner's ruling had all approved: the spec's "rmtree the branch dir before the walk" made a mid-walk failure STICKY (the delta rows are only replaced at the end of the walk, so the surviving rows pointed at deleted bodies and the next incremental run, seeing matching hashes, never rewrote them), and a subdirectory walk on a branch would have dropped the branch's delta rows outside the walked prefix; the wipe was deleted (the store's own `replace_all` dropped-bodies pass, required by the same reviewer in the store commit's round 1, already covered stale bodies) and the subdir case is refused explicitly - both RED-first; the store round also caught two real LOWs (stale bodies after `replace_all`, an unlocked rmtree racing the locked save) and raised one HIGH (legacy-delta migration) that the author refuted with a live probe (33 indexes, 0 branch_meta rows) and the reviewer accepted as proof. Lesson: failure ORDERING is its own review unit - write the crash-between-steps test before choosing the order.
  - EV-041: the OWNER caught a residual accepted on a false premise - 'per-clone arming is a git limitation' - while provisioning Codex checkouts; a machine-global hook path arms fresh init/clone/worktree with no per-clone action (probed), and worse, worktrees of ARMED repos on pre-vendoring branches were committing ungated (a dangling relative value: two live cases). The fix (Tools 1332bff + cde796d: dispatcher hook dir, absolute pin, rules epoch, census, guard covenant, Codex adapter) went through FIFTEEN blocked rounds - six on commit A, nine on commit B - every one a real defect of the author's, every one fixed RED-first with the reviewer's own trigger as the row: the tree that could not pass its own selftest, reclassified history, an absolute pin to a missing dir printing ARMED, partial dispatcher loss, unverified dispatcher content, unisolated fixture commits, tab/NBSP and quote-adjacent and quote-glued suffixes, agent-writable dispatchers, substitution and redirection riding inside the arming exemption, 8.3 aliases, literal-free global config writes, adapter shapes that fell open, a warn-only verify, a quadratic scan, quote-pair token splitting. Lesson: a text guard's allowlist is judged by what the SHELL hands git, not by what the regex sees - every spelling class the live-hook-dir rule had ever pinned applied to the new covenant, and the reviewer walked them one per round.
  - EV-042: the canonical shims (Tools/adversary-gate/pre-commit etc., the single source of every vendored shim) had NEVER been gated code - the classifier knew only .githooks/ and extensions - found from the gate's own status line in round 1 of the same tranche; HOOK_NAMES closed it and the per-repo rules epoch keeps the two historical un-reviewed shim commits from becoming permanent violations (verified: violations before the epoch, clean after).
  - EV-043: the machine-wide dispatcher self-check false-fired "dispatcher MODIFIED ... failing CLOSED" on a byte-clean dispatcher for EVERY partial commit (`git commit -- <paths>`) from an armed repo - a partial commit exports an absolute GIT_INDEX_FILE that re-targeted the self-check's `git -C "$SUITE"` onto the committing repo's index; found landing these gate docs under the stage-explicit-paths discipline. The fix (a clean-git-context helper; the in-band SELF exception REMOVED as strictly fail-closed) was itself BLOCKed by the gate TWICE - the reviewer caught that round 1 let an untracked dispatcher pass and round 2 let a staged edit ride a partial commit of other paths while the modified hook executed and was notarized clean - before CLEAR on round 3 (Tools 7ba0e3b). The author believed each of the first two fixes was complete and was wrong both times.
  - EV-044: migrating seven jcodemunch-mcp retrieval tools to the new `content_path` resolver deleted a local `content_dir` but left one bare-name read alive in get_symbol.py's `content_cache_missing` error message - a NameError on exactly the path meant to explain a missing body; 127 targeted tests were green because nothing exercises that path. Caught by the reviewer's per-variable trace in round 1; the author's own scan had matched the call spelling and missed the bare name. Round 2 BLOCKed again on a FALSE CLAIM: the author's context asserted every getsize/exists caller was guarded, but the same file's token-savings `getsize(file_full_path)` was not - the variable had become Optional and the old `except OSError` no longer covered it, so one missing body killed the whole batch response. Fixed round 3.
  - EV-045 (CLOSED the same day - see the row's tail): the machine-wide `core.hooksPath` arming gates EVERY `git commit` on the machine, including throwaway pytest fixture repos under %TEMP% - a probe showed a .txt commit running the docscan model (3.9 s) and a two-line .py commit running a PAID external review to CLEAR (18.9 s) inside a temp repo. jcodemunch-mcp alone has 327 git-fixture tests in 21 files; an acceptance run took 15 min with 11/12 failing in the fixture (false RED), and a full suite ran 35+ min spending a review per fixture commit before it was killed. No temp-dir or unarmed-repo exemption exists. The author's first proposal (dispatcher skips repos under the OS temp dir, "narrow, push-side still catches it") was REFUTED by the docket gate reviewing this very row: pre-push is the same dispatcher, so the skip exempts the push guard too, and every temp locator reads committer-controlled environment (`TMPDIR=<parent of a real repo>` reclassifies a real checkout) - the env-override class EV-041 just hardened against. Withdrawn; candidates with their holes stated are in the JSON row (A' env-free temp path, pre-commit only; H conftest-scoped empty GIT_CONFIG_GLOBAL as gated repo code; I accept the cost). Owner ruling pending.
  - EV-046 (CLOSED the same day - see the row's tail): the local secret pre-scan blocked jcm B2 part 2 on a pre-existing docstring in assemble_task_context.py:178 - a hyphenated Capitalised phrase after a parameter-name colon scores three classes and trips the 12-char password rule (the literal is not reproduced here; quoting it trips the floor in every doc). Lower-casing clears the blob, but the transmit payload includes the diff's REMOVED lines by design, so the old line trips it again: a floor false positive can never be remediated by edit through the gate. Options in the row (owner OVERRIDE for the commit; a floor refinement for hyphenated alpha-only phrases with a selftest pin; removed-line exclusion rejected). CLOSED the same day by the owner's third way: warn at commit, scrub the payload, refuse at push (Tools 8245433 + ad484fa). EV-045 likewise CLOSED the same day (Tools 1f287bb: fixture repos under the profile Temp skip the review, never the push guard; cause amended - the paid review per fixture commit needed the same morning's auto-review commit 9597241 as well).
  - EV-047: the gate reviewing its OWN scrub and push guard BLOCKed eight of ten rounds (six on the scrub, two on the push guard), every finding real except one reviewer sub-claim refuted by probe: six exfiltration paths in the scrub (second value on a line, private-key body, the 32-match cap, an unterminated BEGIN gutting the payload fail-open, key material on the header line, exotic separators hiding a value behind the 4096 gate), a silent no-scan at push under diff.noprefix, a header desync, replace-ref probes, tutorial-idiom false refusals, shallow/new-remote mis-scans, an OVERRIDE dead-end - plus three honesty catches (a message promising code not yet written; the suite's own fixture literals tripping the floor and voiding the no-self-trip row; a scrubbed fixture reading as a broken test). Two author claims were confidently wrong; one reviewer claim was refuted by probe. All landed with pinned rows; gate selftest 66 -> 89.
  - EV-048: the push guard's docs re-run refused three evaluation REPORTS on its first docs-heavy push - the local docs model read security INVENTORIES as secrets and, after a first calibration, quoted env-var NAMES as the 'value'; fixed by prompt (Tools 724d095: inventories, shapes and names are not values; 0 FN kept), with the honest note that the block was whole-chunk emergent and the selftest cannot carry it.
  - EV-049: B2 part 2 (retrieval follows the checkout) BLOCKed twice - the composed view was HALF-WIRED (17 internal content reads still served BASE bytes on a branch checkout), the default git-diff baseline became branch_head..HEAD = EMPTY (get_pr_risk_profile answered 0.0 silently), and result caches served feature-branch results after `git checkout main`; round 2 caught the cache fix's missing guard, a stashed transient failure and the new baseline helper's own error path. Round 4 then caught a reader hiding behind the _utils allowlist (resolve_fqn) and summarize_repo PERSISTING branch symbols into the base index (reproduced on the fixture). All eight confirmed; five rounds to CLEAR (jcm 78a76ed).
  - EV-050: landing the state branch on main, the push guard's docs re-run caught a REAL quoted value (the GCP project id + Hub handle in a report); after the commit was rewritten the model quoted NAMES as values on two more chunks; the fix - a deterministic evidence gate on the model's own REASON line - was itself BLOCKed by the gate for accepting all-caps values (an AWS key id) as names; fixed with fixtures (Tools f2fdfd4). Both PRs then landed by fast-forward (owner_ff_merge.py).
  - EV-051: carrying the DeepAgents runtime into the new fleet repo (A1 core, round 1) the reviewer found a Postgres password FALLBACK default in the carried settings - scrubbed to env-only at carry; the verbatim-carry contract clears secrets and tenant ids, nothing else.
  - EV-052: the fleet's A2 carry (round 1) held the real GCP project id as a code default - scrubbed to env-only; the same id in the carried AGENT_PROTOCOL.md was scrubbed by hand (the reviewer never sees .md), and the attic's INDEX now lists every remaining occurrence (59 files) for the owner's Phase 1 scrub.
  - EV-053: the attic's first chain (21 commits) was REFUSED by a probe push for five floor literals in history and rebuilt from birth; the second build was reset when the F5b review READ a live Postgres password in keyword arguments (the assignment heuristic never sees kwargs), a widened scan then FALSE-POSITIVED on the env-var name Q2_SSH_PASSWORD and the E1b re-review caught the author's wrong scrub; a digit-free DSN default forced a third build. Owner ruling 2026-09-08: no rotation (Moltbook service gone; Postgres local, no external face).
  - EV-054: the fleet's probe push was refused three times on PLACEHOLDERS the local docs model quoted as values - 'yourpassword', then the DSN role word 'pw', then the elided prefix 'lsv2_sk_...' (the two docs-only close-out commits shifted the chunk boundaries and re-opened refusals on unchanged text); fixed at the root in Tools 14d1f09 / fb0d9a6 / d9876ff, and the gate BLOCKed the author's first cut of the third fix as a fail-open ('makerbase...' would have been withdrawn). Probe after EVERY commit.
  - EV-055: the ARMED-AT-BIRTH change BLOCKed three rounds running, each on the author's previous fix - an unborn-HEAD crash, then a fix that let a BROKEN clone audit clean (any rev-list failure read as 'no commits yet'), then a corrupt ref file fooling the rev-parse discriminator - and both re-anchor commits BLOCKed until the epoch flip was proven by enumerating history rather than by an audit run under the old epoch (Tools 9e46976, four rounds; fleet 203e843 / attic 428eeb5).
  - EV-056: the arm_repo cp1252 fix pinned the child's stdio and left the PARENT decoding the same pipe with the console codepage (mojibake by construction, a crash under a stricter console) - and the selftest harness carried the identical bug, so the round-trip row failed on the harness first (Tools a0683c3, two rounds).
  - EV-057: the commit that added EV-055/056 and made the owner script derive its ids from the rows LEFT three strings still saying 'five rows' / EV-054 - including the gate context the owner's step-4 review would read - and round 2 named the `--skip-docket` fail-open that deletes the evidence file on a false premise (Nexusmill c30db949 + follow-up).
  - EV-058: the docket append ITSELF was BLOCKed for the docket's own class - rounds claimed without artifacts (EV-054 amendments, EV-055/056 'round 2 CLEAR') and a '-era' filename that exists nowhere: the author had typed review filenames from memory; every ref re-read from the review directories (colibri worktree gate_20260909-073612, r1).
  - EV-059: the docket append was BLOCKed AGAIN, this time on the author context: it claimed the scoreboard .md edit while the reviewer's payload (code-class files only) held just the JSON - the .md was staged, the context never said it was outside the payload; the script now builds its context from git diff --cached --numstat and names what the reviewer cannot see (colibri worktree gate_20260909-075333, r1).
  - EV-060: the OWNER found that Tools 8245433 (09-07) removed _scan_text_secrets while the Codex reviewed-write broker still called it - the gate had CLEARed it because the caller was not staged (a reviewer cannot see an unstaged caller); every reviewed write since had crashed; fixed with the wrapper restored AND a deterministic in-gate refusal of any symbol removal with a live caller in the frozen index, whose own round 1 BLOCKed on a cwd-scoped listing that would have left the guard inert from a subdirectory (Tools de3f953, two rounds; this row's own append round 1 caught its selftest arithmetic).
  - EV-061: the push guard REFUSED a four-commit Nexusmill docs branch on a doc published two days earlier: a NEW ref excluded only the baseline and re-fed 124 published commits to the docs model, whose REASON glued an elided `AIza` prefix to the next word so the classifier held it; fixed in FIVE rounds, each on the author's own cut - unvalidated tips, a sha list on argv, then the exclusion narrowing the security barrier itself (restructured to the docs feed only), then a context claiming 113/113 against a log saying 111/112 (Tools 6d24c55).
  - EV-062: the archive-mirror commit of three scanned repos' review records was BLOCKed on three caliper rows whose recorded sha was the post-fix bytes while the review file hashed the pre-fix bytes, with no note (every other such row had one); the author's first bytes check read the archive schema one level too shallow and reported zero mismatches; fixed at the source (Caliper 874b2ea) and re-mirrored, colibri 0ea3f50
  - EV-065: the sweep's own fix for a stuck paid-button guard registered its release timer non-persistent - Blender purges it on the very file load that triggers the defect; caught in round 1, persistent=True + a battery assertion, the battery had been green on a fix that did not work for its headline path
  - EV-066: the full re-audit batch's own busy-guard fix dropped the old `finally`, so a Ctrl+C mid-bake re-opened the stuck-busy class on a narrower path, and two of its nineteen new batteries were bound to the author's machine (PowerShell, a ROCm venv) with no SKIP; caught in round 1 on a 73-file tranche whose 26 fixes all held
  - EV-067: the style-reference relocation took THREE gate rounds: round 1 caught the missed picker enumerator, the orphaned default-path installs and eight double-amended registry rows; round 2 caught the author's own adoption fix (it required the new folder to be absent, which the app's own mkdir makes false) plus a stale count and a machine-dependent probe check; all six real, none rebutted
  - EV-068: a website copy scrub (owner order: no visible dollar figures) replaced '$0.30 per 100 textures' with 'a small fraction of a cent' - false by 30x against the per-texture rate the same change was deleting - and left the in-app guide contradicting the privacy page on where the API key lives, though the guide was in the same staged set; both caught in round 1, both accepted
  - EV-069: a review-manifest row carried a 12-char sha because the persist script trusted a truncated digest in the sub-agent's audit summary and only checked the prefix; caught in round 1 against the 27 full-length sibling rows; the full digest was reconstructed from the HEAD blob with the file's CRLF newlines and verified against the prefix, and the writers now assert the length
  - EV-070: the docket commit carrying EV-068/069 was itself BLOCKed - as first staged both rows claimed a round-2 CLEAR while citing only their round-1 files (the EV-058 class, re-introduced beside EV-058's lesson); corrected before landing, so 10772dd carries the fixed rows and the catch survives only in the round-1 artifact - which is why this row exists; its own first draft was BLOCKed for narrating the pre-correction bytes as committed
  - EV-071: a char-to-byte offset sweep in jcodemunch-mcp's AL extractor retyped the function's line table to character units and converted Passes 1-13, leaving Pass 14 (~800 lines below the last hunk, unseen by the reviewer) storing the raw character index as byte_offset - the very defect class the commit claimed to close; the reviewer reasoned it from the retyped shared state, the author had counted hunks; fixed at the root with a RED-first test, round 2 CLEAR (gate_20260913-141605.md), landed 857a4d5
  - EV-072: the redact tranche in jcodemunch-mcp taught redact_dict to walk tuples while the depth-cap guard three branches above still enumerated (str, dict, list) - a tuple past depth 20 was returned raw with its strings unscanned, against the cap's own 'never return raw data past the cap' invariant (F10); accepted, one-token fix, and the first regression test written for it passed on the broken bytes (tuple nested in lists) before being corrected to reach the named branch; settled in round 2 (gate_20260913-143014.md), tranche CLEAR in round 3 (gate_20260913-144119.md), landed fd1069c
  - EV-073: the same tranche's whole-block private-key rule (`.*?` to the END banner) had been cleared by the author's own refuted-list as 'linear, no nested repetition' - the gate pointed out linear per ATTEMPT is not linear per sub(): every unterminated BEGIN banner walked to end of text (5.4 s for 224 KB of banners, minutes for 1 MB, per tool call) and a banner quoted in prose swallowed 200 legitimate lines up to the next real key; accepted on measurement, fixed with a tempered span that stops at the next `-----` (1 MB in 0.09 s, large real keys still redacted whole; a size cap was rejected because exceeding it would leak the key), the refuted-list amended in place; round 3 CLEAR (gate_20260913-144119.md), landed fd1069c
  - EV-074: the assemble_task_context tranche in jcodemunch-mcp closed 'a stage listed in stages_run with no entry and no flag' for the dispatch loop, and the same diff touched the cross-repo layer that runs after the loop without holding it to the new contract - with cross_repo=True and the budget spent it was listed unflagged, breaking the invariant the staged battery encoded but never drove through that branch; accepted, fixed, RED-first test at the invariant assertion; round 2 CLEAR (gate_20260913-145957.md), landed c5a6f7e
  - EV-075: the credentials tranche's new test battery left credentials._resolution_source populated (the keyring-diagnostics global, written outside monkeypatch's reach) with no isolation fixture - green only by collection order; on reading the sibling test file that DOES isolate it, the author found it guards a second copy of the module (`src.jcodemunch_mcp` import), so nothing had ever isolated the real one; accepted, fixture added on the right module; round 2 CLEAR (gate_20260913-165331.md), landed 1aefece
  - EV-076: the get_file_tree tranche in jcodemunch-mcp normalised the path prefix for the filter and left _build_tree slicing by the raw prefix - 'src//' cut one character too many off every relative path and silently merged colliding files where the old bytes returned an empty tree; the author's pins missed the very shape the normalisation exists for; accepted, the helper normalises too, RED-first collision test; round 2 CLEAR (gate_20260913-173408.md), landed ad9f01c
  - EV-077: the import-scip tranche in jcodemunch-mcp moved _bounded_gunzip to security.py and kept the old name bound (an import alias, then a module-level assignment) - the removed-symbol pre-check REFUSED both rounds before any review because it compares definitions and saw unstaged callers; a false refusal recorded as data about the layer, resolved by staging the caller re-pointed; round 4 CLEAR (gate_20260913-201642.md), landed d9f2521
  - EV-078: the same tranche's context claimed the review ledger gained two rows while the staged manifest carried four - two belonged to an uncommitted later tranche the driver re-staged by accident; the reviewer counted the staged blob; manifest rebuilt from HEAD; round 4 CLEAR (gate_20260913-201642.md), landed d9f2521
  - EV-079: the same tranche's corrupt-gzip test sliced a few-hundred-byte blob at byte 2000, never truncating it, and passed through the wrong ValueError; the fixture now halves the blob and asserts the wrapper's message; round 4 CLEAR (gate_20260913-201642.md), landed d9f2521
  - EV-080: the EV-077..079 docket commit itself cited Tools 8245433 as the commit that closed the unstaged-caller hole - per EV-060 it is the incident and de3f953 the fix; the reviewer reconciled the new row against EV-060 in the same file; corrected in place; round 2 CLEAR (gate_20260913-210200.md), landed 7b86439
  - EV-081: the refresh slice lock (tail batch 5) heartbeated only between batches, so one long batch went silent past budget + grace and a second run broke a LIVE lock; and release unlinked without an owner check, deleting the next run's lock (ABA) - a token, an in-batch heartbeat thread, owner-only touch/release and a lock-lost refusal that never writes the cursor; three tests RED on the round-1 bytes; round 2 CLEAR (gate_20260913-234116.md), landed 17e5a44
  - EV-082: get_changed_symbols' sibling pair-off (tail batch 5) keyed on (name, kind, body) and hid a byte-identical A.f -> B.f move, and caught only boundary renumbering so deleting the first of three read as 1 removed + 2 spurious modified - the author's 'exactly one removal' claim tested at N=2 only; group alignment on the ordinal-stripped id; four tests RED on the round-1 bytes; round 2 CLEAR (gate_20260913-234116.md), landed 17e5a44
  - EV-083: pushing the marketplace 0.3.0 re-vendor, the push guard's docs lane (the local docscan model) refused the branch because the README named the default reviewer by its OpenRouter model id and the 4B model quoted that id as 'the secret value' (3/3 on-machine, captured); _evidence_is_name holds any slash/digit/dot token as a value, so a FALSE POSITIVE stood. Owner ruling: reword (models named in prose, ids left to DEFAULT_MODEL) + docket; the reworded text was pre-tested with docscan before re-gating; the two unpushed commits were rebuilt, re-gated CLEAR (gate_20260914-171625 / -173319) and re-notarized. OWED in Tools: teach the heuristic that a provider-slash-model slug names no value (TDD, gated), then re-vendor docscan.py.
  - EV-084: the first EV-083 row claimed the rebuilt commits' CLEARs while citing the superseded branch's review artifacts, and its run claims (3/3 repro, bisect, pre-test, refusal) had no captures - the docket's own gate reconciled verdicts against refs (EV-058/EV-070 class) and BLOCKed; refs re-derived per sha, every claim pointed at its capture. Lesson: placeholder-sha rows must have their refs re-derived when filled.
  - EV-085: the Tools docs-release commit (install_gate.py's printed NEXT steps rewritten to the auto-review contract) BLOCKed round 1: the file's own module docstring still taught 'attempt the commit (EXPECT refusal)' - REAL, fixed in the tranche (a selftest checks flags, not prose); and the deleted 'ALSO push the notes' step was called the file's 'own prior testimony' that the shim does not push refs/notes/adversary - FALSE by scope (the mechanism lives in pre-push + cmd_check_push, outside the staged set), rebutted with the lines and the same-day live notes ref; round 2 CLEAR. The reviewer-scope class again (EV-027/034/036/059 and the marketplace 0.3.0 round 1 under EV-083): cite the out-of-set mechanism in the FIRST --context.
  - EV-086: the OWNER's fast-forward of this PR (14 commits to main) was refused by the push guard's docs lane - chunk 3 of the 14-commit feed (the 4fbab93 docs release) drew 'needs `OPENROUTER_API_KEY`' 3/3, and the verb 'needs' was not in the vocabulary, so the name-only withdrawal never fired; the same lines had passed when pushed to the branch in smaller pieces (chunk boundaries elsewhere), and a known remote tip re-feeds even published, already-scanned commits. Root cause fixed in Tools 51ba4b3 (TDD 13/14 -> 14/14; the EV-083 slug rule landed in the same tranche, bounded to known providers and model-id shapes); the exact refused feed re-run 3/3 clear; the owner re-runs the same command. Follow-up: extend the tracking-ref exclusion to the known-remote path.
  - EV-087: the gate CRASHED on its own transport while gating fleet unit 2 - the primary model's chunked body broke mid-stream, `r.read()` raised `http.client.IncompleteRead`, and both transport handlers caught `OSError` only (IncompleteRead is an HTTPException), so the exception escaped the chain handler: raw traceback, no failover, no verdict. The retry cleared through the KNOWN empty-response path, which proved nothing about the unknown family. Fixed in Tools 26280c7 (TDD: two new CHECKS, 4/6 -> 6/6; gate CLEAR r1): both handlers catch `(OSError, http.client.HTTPException)` - the OpenRouter side advances the chain, the xAI backup fails closed cleanly. Third transport family found live (EV-018 empty, EV-021 non-JSON 200, now a truncated 200). Tools main is local-only on this fix; the hooks run the working tree, so it is live.
  - EV-088: the gate's deterministic removed-symbol guard REFUSED the fleet's whole-package deletion (atlas/, 73 files) - sixteen 'callers' were modules' own `def main`, a `from fleet.cli import main`, and one dead import of an uninstalled package; names were matched unqualified and the documented escape cannot apply to a module's own definition. The fix took SIX review rounds in Tools: five successive drafts each kept one fail-open branch ('source not found -> external -> vouch') and the reviewer caught TWO false verification claims by the agent (r1: RED/GREEN numbers the chain never produced - its commit had died in the armed fixture; r4: '119/119' while check 47 measured RED). Landed as Tools ca686ed: a bystander's own def/class shadows, `from X import name` shadows only on index-proven, unique, root-file evidence, a plain import never shadows, everything unprovable refuses (checks 43-51, 121/123 -> 123/123 measured). The deletion then cleared on its first run (fleet 8767694); the dead import was deleted with the package, not excused.
  - EV-089: the docs lane refused the fleet repository's first push (19 commits, 35 chunks) on chunk 11, 3/3, REASON `"k"` - the implementation plan's embedded test code sets the provider key to a one-letter fake, and _evidence_is_name held a single character as a value. Fixed in Tools c33a704 (TDD 13/14 -> 14/14): a one-character alphanumeric literal names no value; two characters and up hold. The identical push then passed with the withdrawal line printed. Third precision gap in that function in two days (EV-083, EV-086).
  - EV-090: re-vendoring the six-round-reviewed guard fix (ca686ed) byte-for-byte into the marketplace plugin put the SAME bytes in front of a second repository's gate, which found three holes in three rounds: a def the vouch target later re-binds still vouched (an under-report; Tools 7935480), `def keep` + `from lib import *` vouched with nobody named (a genuine fail-open; Tools 8b4e40c), and a `global keep` inside a class body re-bound at import unseen (Tools b0de7ab). Tools' own gate took two more rounds on the fix (`case {**rest}`, default-argument walruses; class bases/keywords, return annotations, the `ast.Match*` floor). Check 54 pins twenty-three module-scope binding shapes; gate_selftest 126. Marketplace 0.3.3 cleared on the fourth round as 6621ab2 (PR #5; main is protected there now). The mechanism is the lesson: a second armed repo reviewing identical code is a second independent reviewer for one gate call.
  - EV-091: the round-table build's Task 1 was committed with '1 failed' in its own suite line - the gate read the new isolation test against the staged bytes and named the failure (TableConfig's default_factory shared the SAME Seat instances across tables; fleet gate_20260916-001703); fixed as fresh Seats per table (ad002e5), and the build chain was rewritten that hour to stage only on an all-pass line - every later commit of the build went through it.
  - EV-092: eight BLOCK rounds on Tasks 0-9 of the round-table build (doctor, protocol, voices, knowledge, genesis): a dead-table lottery that told an excused seat to speak, two non-terminating genesis loops, a queue-jump the author's own test had canonised, an interrupted knowledge write left permanently 'done', the ScrapingDog api key re-raised inside httpx error text (secret hygiene), CRT '100' graded as '10', a duplicate persona name silently clobbering another seat's Hub prompt - all real, all fixed test-first (fleet e820041, 388f70c, a4bfc16, 058c7f9, 16b8661).
  - EV-093: seven BLOCK rounds on Tasks 10-13 (skeptic, avatars, render): a 'docs.' host PREFIX that made any attacker domain a tier-1 source, follow_redirects past the provider allowlist, a REFUND after a paid image generation that the author's own test asserted, a blocklist that admitted plurals and hyphen compounds, a frame test that compared different tiles so a disabled pulse still passed, and an ffmpeg pipe that masked its exit code - all real, all fixed test-first (fleet e8e058b, 651b487, c878861).
  - EV-094: the session runner (Task 14) took nine rounds: a pass re-entered the unconditional speaker fork and DOUBLED credibility deltas; the contest guessed its ruling by position; a shared usage drain billed tokens to the wrong seat; a silent (TTS-failed) turn had its unspoken claims REVIEWED and remembered; a pass handed the floor straight back to the last speaker. GLM returned no content on three rounds and the gate's fallback reviewer (xai:grok-4.6) found three of the defects; two author rebuttals with bytes were verified and accepted. Commit eed13a4; the CLI that wires the per-model usage handler is d8d8ea0.
  - EV-095: the CLI round (Task 15) - genesis build would have sent a SILENT placeholder turn ('[<seat> silent: SpeechError]') to the image model as the avatar prompt (two billed generations, the 'no prompt spoken' guidance never firing in the case it was written for), and the battery demanded the search key and built the TTS pipeline it never uses; round 2 claimed render_video's `store` keyword hallucinated - FALSE on render.py 240-249 (committed in c878861), rebutted with the lines, while its coverage half was real and got the missing re-render test. Commit d8d8ea0.
  - EV-096: the round-table follow-ups after the owner's first live meeting took one BLOCK round each: record.json attributed a seat's FAILED intro/speak to the next seat's turn (a pass appends no turn) and recorded three failure paths as 'ok' (9ecfd39); the deepseek fallback order contradicted the owner's own reliability-first rule in the same comment (2566b83); the generation-record lookup let one malformed 200 void a session's provider attribution, ran unbounded between notes.txt and state.json, and lost its failure note (18093fb). All real, all fixed test-first, second rounds CLEAR.
  - EV-097: the ADVISOR layer caught the reviewer benchmark behind the gate's own chain recommendation counting MENTIONS as catches - the doc said 'read against the text', the script had a regex; re-read, GLM's '4/4 in 5/5' was 3/3 of the unambiguous plants, V4.1 Flash's '4/4 in 3/5' was 2/3, and the fourth plant was weak. The recommendation survived; the table, the state entry and the memory were corrected (fleet 6cf24ee) and the honest scorer shipped with the probes (Tools 3165db8).
  - EV-098: the Tools gate, reviewing the probes' move into Tools with their evidence JSONs, proved from the evidence that probe_endpoints read a `stats` field no endpoint carries - the step-1 table had printed 0 in its throughput and latency columns on every run (real, fixed test-first). Round 2 then claimed, as HIGH, that the usage handler's field is a list in every langchain-core release, so the pins probe would crash after paying for its calls - FALSE: the installed 1.6.3 declares a dict at usage.py line 40, the fleet CLI reads it the same way, and the committed rows carry the token counts; rebutted with the line via --context and pinned by a selftest check against the installed handler. Round 3 CLEAR; selftest 17/17 (Tools 3165db8).
  - EV-099: pre-testing the FULL Tools main-push docs feed (EV-086 discipline) drew a BLOCK 3/3 on a reviewer response quoting a fixture's `timeout_s: float = 30.0` - REASON `30.0`, which _evidence_is_name held as a value; the same chunk cleared alone. A decimal float is a quantity, never a credential: rule bounded to digits.digits (six each side, optional sign), integers/PINs and glued forms still hold; 13/14 -> 14/14, the identical feed 3/3 clear, the push went through (Tools c003d06). Fourth precision gap in that function in three days (EV-083, EV-086, EV-089).
  - EV-100: the AUDITOR caught a rebase of PR #21 gluing two notarization notes into one - the installer set notes.rewriteRef but never notes.rewriteMode, so git's default CONCATENATE copied the original note onto a replayed commit the post-commit notary had just notarized afresh ('note is not valid JSON'). Fixed test-first in Tools dcbacaa (the installer pins `ignore` - its own gate round showed overwrite would destroy a fresh notarization of rewritten content - verifies it, the census counts its absence as stale; install 77/77 with a rebase-replay proof; all 23 checkouts re-armed); the branch was rebased again from its original commits under the pinned mode and audited clean - no note hand-edited.
  - EV-101: the gate's round one on the fleet names tranche (the first live genesis build's crash fix) caught two real LOWs in an otherwise-passed diff - a genesis introduction whose name was refused was accounted 'ok' and so attributed to whoever spoke next (the reconstruction record wrong, money and state untouched), and the new `rt genesis rename` recovery command died with a raw traceback and unbilled calls on the very provider outage it exists for. Both fixed in the hour (outcome 'refused' stays unattributed; billing in a finally; every exception reported with exit 2), tested, round two CLEAR; landed as fleet 76dc7e8.
  - EV-102: the gate's round one on the fleet thrones tranche caught the one paid generation the renderer opened unguarded - the new backdrop image was written and billed without a decode check while every render opened it with none, so one bad provider payload would brick the table's video until a hand-delete; the author had hit the same failure that hour through a test fake and closed only that door. Fixed: decode before write (written off, nothing written), guarded open (warn, token ground); thrones reports counts and never claims a replacement that did not happen. Round two CLEAR, landed as fleet 62140a3.
  - EV-103: the push guard's docs lane refused a one-PNG brand commit as 'secret material in outgoing documentation' - `--text` (pinned so a -diff attribute cannot blind the scan) forces a diff of a binary, only NUL-carrying lines were dropped, and 28,881 NUL-free deflate lines went to the docs model; chunk-boundary roulette had let a sibling PNG through minutes earlier. Fixed test-first in Tools e51909c (the push audit applies the staged scanner's 8 KB NUL rule per path; selftest 130/130); the push then went through.
  - EV-104: two round-one catches on the fleet scale-and-clipping tranches, both retry paths that would have rebuilt the same failure - a throne choice recorded before its brief was screened would have cached a refusal for every retry (6eb2b83), and a candidate that recorded its prompt but not its canvas sent the operator to a regen that would have redrawn the throne square, reproducing the cut-off and replacing the good tall batch (ede2f7e). Both fixed in the hour with tests; round two CLEAR on each.
  - EV-105: the owner's local avatar review page - the gate caught that its API parsed any POST as JSON with no Host or content-type check, so any other open tab could fire a cross-origin text/plain POST at 127.0.0.1 and run a paid generation or rewrite the review state (MEDIUM), plus two traceback exits on the owner's likeliest mistakes (a busy port, a port out of range); then a reload that would have re-billed the old prompt, a rebound read past the POST-only Host check, and a Regenerate on the wrong canvas. Fixed with tests across five rounds; the busy-port test itself exposed HTTPServer's address reuse sharing the port on Windows. Landed as fleet 20c7137.
  - EV-106: the parallel knowledge backfill - the gate caught that a pool exit would have swallowed the owner's Ctrl+C for a whole seat (~2 h of paid searches behind a frozen terminal, MEDIUM); the fix's own GREEN run then showed that on Windows a main thread blocked in Future.result() sees no SIGINT until the wait returns, so the main thread polls. Real-signal test. Landed as fleet 7aa1053.
  - EV-107: the Store's first vacuum (a Lance table of 21,782 versions and 17 GB behind 14,781 rows) - the gate caught that its periodic prune was ungated while LanceDB's default read consistency leaves every other process on the version it opened: the review page or the Agent Server would have failed after ten idle minutes, a paid run would have aborted on the row-count guard, and the first optimize on the bloated store would have frozen a live run for ten minutes (HIGH). Fixed with strong read consistency (a two-connection test), a strict guard on the offline command only, and a bloated-store refusal in `rt backfill`. Landed as fleet d8fb038.
- **A false-green test-coverage construction caught before it landed** (EV-019): the
  new PS-LIB battery's run-integrity guards each failed only one of its two rows, so
  a missing Blender, a pre-check crash, or the packaged add-on failing to enable -
  the exact regression class the battery exists to catch - left the other row PASS
  with zero checks executed. The reviewer traced all four trigger paths from the
  staged bytes; the fix (both-row LIBRUN_ guards + own-evidence-required grading)
  was verified by trace in the re-review.
- **The gate blocked its own model promotion, three times** (EV-018): the change that
  made deepseek the primary reviewer was BLOCKed by deepseek itself on its first
  official runs (two findings BLOCKs plus one fail-closed BLOCK on its own empty
  response) - a reachable crash behind a false 'unreachable' comment, a dead
  fallback on the canonical transport failure, and a security comment
  contradicting the code; the final CLEAR arrived through the new fallback path
  exercising itself live.
- **An incomplete truth-pass caught inside a CLEAR** (EV-017): a registry
  correction fixed one occurrence of a stale count and declared victory; the
  reviewer's clearance notes pointed at the second occurrence three rows away,
  and the re-edit invalidated the clearance exactly as designed.
- **A remediation itself caught destroying data** (EV-016): the fix for the archive
  schema drift silently discarded two real review records on a mode collision; the
  reviewer traced the deletion out of the staged diff and the BLOCK stopped it from
  landing - the corpora were restored and re-normalized loss-free. Remediations get
  reviewed like any change; that is why.
- **~24 covenant violations by past sessions surfaced in one sweep** the first time the
  post-gate audit ran the features critic (EV-015): stale testers masking stronger code,
  an overruled design still asserted as the contract, thirteen orphaned green batteries,
  nine never-tested rows - the harness's verdicts had quietly stopped meaning anything
  for a fifth of the registry until a detection layer was made to look.
- **3 false rebuttals by the authoring agent, caught by the reviewer reading the actual
  bytes** (EV-001, EV-002, EV-010) - including one made the same day the author wrote
  the docket row about the previous two.
- **1 CRITICAL total-disarm caught before it shipped anywhere POSIX** (EV-003: mode
  100644 = the entire gate a silent no-op on Linux/macOS clones, present in all three
  originally-armed repos).
- **1 CRITICAL silent-bypass class caught at design time** (EV-005: forging
  clearance.json - invisible to every other layer; now denied machine-wide).
- **1 layer that caught its own production bug on first live use** (EV-006: the push
  guard's --not toggle) and **1 fail-closed design that proved itself live** (EV-004:
  a 50-minute empty model response BLOCKed instead of clearing).
- **3 real defects found in code that had ALREADY passed review** when it was re-read
  in a new context (EV-008: the distributed plugin bundle) - "reviewed" is a property
  of a diff in a repo, not of bytes.
- **2 governance-data diseases surfaced only because the gate forces manifest reads**
  (EV-011 duplicate keys, EV-014 misfiled dockets making open work invisible).
- **1 backwards security decision reversed** (EV-009: the rebase-only merge fallback
  that would have let unaudited shas onto protected branches), with the follow-up
  round also catching the overstated docstring.
- **The guard held against its own author twice within an hour of going live**
  (EV-012) - reworded, never weakened.
  - EV-108: the PatternSkin test-surface tranche - the gate caught that the runner rebuilt to never exit 0 on failure still exited 0 on a signal-killed child (max() over a negative code), that the harness tester's stale-results clear sat after the add-on import it was meant to guard, that a scipy-less 'skip' still failed, and that five manifest rows cited 23 checks for a 22-check battery; all four fixed before round two (Nexusmill 23f9598c, rebuilt on main from 7c490e8f).
  - EV-109: the harness run-artifacts tranche - the gate caught that the new mtime freshness gate could be defeated by the runner's own run_download.py merge (a stale results file re-stamped fresh on the very no-Blender profile the fix targeted) and a locked-file crash in the runner; two of its four rounds were a lane-filter false positive (the reviewer never sees .gitignore/.txt/.stl hunks), rebutted with the staged name-status list both times - an OPEN Tools observation (Nexusmill 0435eaef, PR #24).
  - EV-110: a stash pop left four conflict blocks inside the Caliper review-manifest mirror and the agent staged it blind; the gate caught an unparseable ledger, resolved to the live store's bytes (sha256-identical) with the known source-side token mismatches recorded, not edited (colibri abe8045, PR #22).
  - EV-111: the Blink song-archive tranche - the gate caught that a best-effort archive guarded only its copy step (plan.json/index.html write failures would abort enrichment after the songs were paid for), that corrupt hand-edited plan.json rows crashed the page build, and that a same-name re-run silently overwrote a previously archived paid mp3; all fixed with tests before the CLEAR (Blink 67240b6).
  - EV-112: the Blink online-songs tranche - the gate caught that http.client.IncompleteRead (an HTTPException) escaped the publish path's (EnrichError, OSError, ValueError) funnel, bypassing the retry and failing the whole enrichment after the paid songs existed, leaving uploads orphaned from a stale manifest; the caught class joined the tuple with a regression test before the CLEAR (Blink acf8d3d). [EV-111 lands via the feat/agent-error-rates branch - the repo switched to main mid-session 2026-09-21.]
  - EV-113: the KokoroBookReader adoption tranche - the gate caught the data-migration call sitting outside app.py's try (its authored failure message unreachable as a dialog), suspend_for_analysis raising analysis_busy before a confirmed kill (permanent narration wedge on a kill timeout), and style_scan wedging forever on one corrupt cache file; all three fixed before the CLEAR, and a fourth finding claiming setup.ps1 was unrunnable for missing staged files was factually rebutted via --context (the reviewer payload scrubs to code files; requirements.lock and launch.cmd were staged all along) and upheld on re-verification (Nexusmill 1a713344).
  - EV-114: the scan_queue first-LIVE-drain tranche - the autoland plan's queued verification step finally ran and caught the batch transport dead twice over (a raw dict as POST data crashing http.client's chunked encoder, and an OpenAI file-upload shape OpenRouter rejects in favor of an inline requests array), with the live API's own validation errors dictating the real contract; the round-1 review also hallucinated a dispositive SyntaxError that fell to byte evidence (staged==disk, py_compile clean on both, module had executed live) - the strongest false-finding class the docket tracks (Tools 3567c91; the M2 unit then submitted first-try on z-ai/glm-5.3:batch).
  - EV-115: the scan_queue manifest trilogy - three gate rounds on one defect class: the writer shipping a wrapper-array + string-mode shape into the canonical colibri flat manifest (caught in the Nexusmill gate), then a fix that never healed the damaged data, then a self-heal loop that shadowed its own parameter and re-injected the broken shape while dropping the caller's paid row - the author's own new selftest check failing 11/12 predicted round 3's catch; final shape flat/canonical/self-healing (Tools 2fb3128).
  - EV-116: gating the KokoroBookReader voice-path self-heal (Nexusmill 6e886b7a), round 1 BLOCKed on the loop's own safety claim - unguarded Path(recorded).is_file() in the constructor meant a corrupt voices value (TypeError) or a non-ENOENT OSError (deny-ACL / quarantined file / disconnected volume, which Path.is_file propagates) aborted the ENTIRE library load, while the remediation row claimed 'an OSError never aborts startup' around save() only; fixed test-first with an isinstance(str) guard + per-entry except (OSError, ValueError), the PermissionError case proven via a Path subclass, suite 151/151.
  - EV-117: the PR-25 replay rounds - the gate caught worktree double-counting in the error-rate ledger (directory-name identity vs shared notary refs), the EV-116 row's missing refs, a 4-row dangling blink mirror, the archive-name fallback double-count, unguarded git probes, and the silent loss of v2's dangling-manifest surfacing; plus a stale-number rebuttal from the author - all fixed across three rounds (colibri 127f155+).
  - EV-118: strengthening a false-coverage test (itself batch-scan remediation), the edit deleted the identical-content rerun that was the only proof of cache reuse - leaving a trivial cold-call count annotated as cache reuse, while the remediation row claimed reuse was asserted; the gate BLOCKed the fix for reintroducing the exact defect class it was fixing. One line restored (identical rerun before the changed run); suite 156/156, CLEAR round 2 (Nexusmill 4533b887).
  - EV-119: the displaced-ids style-scan fix (owner's stuck-at-168) - the gate caught the new recovery recursion sitting OUTSIDE the ValueError fallback (a failing displaced re-ask aborted the whole section, discarding collected answers, where the old code half-split and recovered) and burning the shared _depth<3 split budget; fixed with except ValueError -> retry_split and budget-free same-depth recursion whose termination is structural. Round 2 then caught the amended manifest row keeping both the pre-gate 168/168 and post-gate 169/169 claims in one verification field; rewritten as one sequence, round 3 CLEAR (Nexusmill 614ce62d; reviews gate_20260922-232504/-234844/-235936).
  - EV-120: the autoland T1.2 wiring rounds - eleven gate rounds caught dead-on-arrival claim argv on the production path, un-sandboxed tests writing the owner's live front, a self-lockout occupied verdict for compacted sessions, payload-budget and surrogate-split hazards, and interpreter drift; one round's findings were all false and rebutted with live evidence, its follow-up real (Nexusmill 115e5ac1).

## Why this docket exists

Every row is a defect, bypass, or false claim that the ordinary workflow - the same
agent writing, reviewing, and committing - had already missed or would have shipped.
The layered gate did not make the authors better; it made their errors LOUD before
they landed. That is the whole argument, and it is also the argument for a
harness-native version of the same mechanism
([anthropics/claude-code#90887](https://github.com/anthropics/claude-code/issues/90887)):
the rows in the `advisor`/`design` layers and the accepted-false-positive frictions
show what userland cannot close cleanly.

## Reading the rows

See `gate_evidence.json`. Fields: `layer` names which enforcement layer made the
catch (gate-review BLOCK, pre-commit wall, post-commit notary, push guard, auditor,
harness guard, CI, advisor second-reviewer); `author_initially` records whether the
author disputed the finding - the false-rebuttal rows quote what was claimed and how
it was disproven; `resolution` links the fix and its regression coverage.


## 2026-09-09 ROOT history audit catches (EV-063 / EV-064)

- **EV-063 (HIGH):** Deleting the current branch ref made a ROOT-baseline repository with remaining commits read clean. Tools 3c1243aff8de now requires successful object enumeration with no commits; four regressions caught the old behavior,47/47 passed after repair. Independent prewrite and automatic Git CLEAR; notarized blobs verified.
- **EV-064 (MEDIUM):** Blink gate_20260909-212210 caught the ROOT epoch shortcut skipping the shallow-history probe. A real shallow clone with valid notes returned clean. The shortcut now follows the probe; three failing-first regressions pass and the full suite is50/50. Tools/Blink copies match, Blink is ARMED. Automatic Git CLEAR and committed: Tools 70835b6448da (gate_20260909-224351), Blink a9f9fe6ee214 (gate_20260909-224734).

## 2026-09-23 mimosa L3 false BLOCK (EV-124)

- **EV-124 (false BLOCK, EV-109 class):** The mimosa ZCode plugin's git-gate (PreToolUse on Bash, project-wide scan of the session repo on any `git commit`) pinned EVERY commit from ZCode sessions in this repo on 12 HIGH findings. All 12 adjudicated refuted or verified-stale on current bytes under the colibri-review skill's Phase 3: `store.py:116` is the path sanitizer itself (`_safe_name` flattens both separators to `__` before any join), `store.py:72/165` write fixed filenames under the operator-chosen base, `agent_error_rates.py:569/658` cite lines past the 555-line EOF (the scan snapshotted a mid-edit file), `analyzer.py:93` and `app.py:21` are the designed OpenRouter catalogue lookups (operator-configured / hardcoded-literal URL - no steerable input), `static_context.py:148` writes `os.path.basename(rel)` into a fresh `mkdtemp`, and the four test hits are mkdtemp + literal-name fixtures. Zero CONFIRMED, zero PLAUSIBLE; no code changed. The plugin ships no acknowledgment path (sealed hook, no allowlist in its contracts), so the release is an owner ruling on its scope - recorded here so the adjudication does not have to be re-derived while it stands. Owner-requested deep scan 2026-09-24 (seal sha256:cd19ef4e): 11 findings = the same seven + the two past-EOF staleness repeats + three `legacy/` flattening-pattern hits, all refuted identically - and a fifth commit denial immediately after the scan proves the git-gate does not read the deep-scan artifacts (its finding set still carried the four test-file hits the scan never made): the plugin's fix-and-rescan remedy loop cannot release itself. Denials 6-7 (2026-09-24): the owner's mid-session Settings disable changed nothing - hooks register at session start, so a disable can only apply to a NEXT session. Denial 8 (2026-09-24, fresh session after the owner's mandated restart) exposed the root cause: the Settings disable never persisted - `~/.zcode/cli/config.json` still read `mimosa@zcode-plugins-official: true`, so the restart dutifully re-loaded the plugin and its gate and fired byte-identically again. Enacting the owner's standing disable + landing order, the agent flipped the persisted flag to false (user settings, not repo code); one more restart yields a gate-free session for the landing.


## 2026-09-25 perfection-R2 plan-gate catch (EV-127)

- **EV-127 (plan-gate BLOCK, real catch):** gate_20260925-193002 on the Nexusmill perfection-R2 wave (PatternSkin/ai_parts.py paid-cache mirror fallback) refuted the Fix-Contract's mirror-byte-identity invariant - the mirror refresh is best-effort (the 2026-09-10 ALWAYS-REFRESHED fix exists because mirrors go stale), so a valid-but-refused lineage primary can coexist with a resumable signature mirror. Amended per the verdict: every candidate judged independently (refusals continue) across the five readers; verdict-named test RED->GREEN (overrun done=99 primary -> mirror done=1 quoted; wrong-count primary -> mirror hit). Re-gate CLEAR gate_20260925-194717 - mimo-v2.6-pro@xiaomi delivered the verdict after a deepseek incomplete response, the pinned-chain fallthrough working as designed. The wave's staged blobs were swept into the parallel session's docs-titled commit daad6682 by the shared-checkout index race (fbb02cd1 class); HEAD bytes verified identical to the gated working tree.

## 2026-09-26 KBR duplicate-guard input-space catch (EV-134)

- **EV-134 (gate-review BLOCK, real catch):** gate_20260926-023019 (mimo-v2.6-pro, after a deepseek 402) on the KBR Kindle duplicate-import guard flagged that (title, author) equality alone merges distinct books - read_epub defaults missing OPF title to path.stem and missing creator to '' - so a second metadata-less/same-stem import would silently return a foreign id before the source copy; and the new per-row json.loads(payload) was unguarded, letting one corrupt row block all imports. Both confirmed at the bytes and fixed: identity now requires non-empty title AND author plus identical sentence-text sequences (revised editions import separately; the re-conversion test reworked to two same-text/different-timestamp EPUBs with asserted-different ids) and per-row try/except skips corrupt rows. RED->GREEN both boundary tests; suite 195/195.

## 2026-09-26 governance-JSON encoding catch (EV-135)

- **EV-135 (gate-review BLOCK, split verdict):** gate_20260926-023803 on the EV-134 docket commit. CONFIRMED and fixed: the docket JSON was rewritten with a BOM it never had plus LF/no-trailing-newline on a CRLF file (per-file governance-JSON conventions, the round-55 lesson). REFUTED with byte evidence: the same verdict's HIGH claim that reviews_archive/nexusmill/_manifest.json was corrupted/invalid JSON - json.loads succeeds, schema intact; the whole-file diff was background-daemon re-serialization, restored and left unstaged. Landed as b6d0b7b (after a stale-_commit_msg.txt amend - the printf for the correct message died inside a gate-denied Bash chain, the pre-execution-deny pattern).
## 2026-09-26 perfection wave-4 retry guard-class catch (EV-136)

- **EV-136 (gate-review BLOCK, real catch + rebutted edges):** gate_20260926-092200 (deepseek-v4-pro-0813, 20 findings) on the bounded-transient-retry commit in the perfection(analyzer.py) run. CONFIRMED and remediated same session: _transient assumed APIStatusError.status_code always exists (an attribute-less instance would raise AttributeError inside the retry's except-handler, defeating the retry); _call_retry with retry_max_attempts<=0 returned None via an empty range (cryptic AttributeError at resp.choices[0]); retry_backoff_base unguarded against negative (ValueError in sleep) and huge (hours-long hang) values; no direct _transient unit tests. Fixes: getattr + None-guard predicate, max_attempts clamped >=1 at both call sites, base clamped >=0 with per-sleep cap 60s, direct unit tests including the attribute-less subclass. REBUTTED with reasons via run --context: string status_code (#4, SDK types it int), backoff jitter (#10, deliberate determinism - the net pins the sleep shape), excluding 501/505 from the 5xx class (#19/#20, blanket-5xx is standard and the attempt budget bounds cost). Escape-rate: 20 findings / 6 accepted / all in prior-round (wave-4-touched) code / catch stage: commit-gate - the plan gates (3 grok rounds) had cleared the design but never the zero/negative config partition.
## 2026-09-26 perfection wave-8 finish-signal dispute catch (EV-137)

- **EV-137 (gate-review BLOCK, additive resolution):** gate_20260926-102147 (deepseek-v4-pro) on the cold-pass remediation commit. The wave-8 fix that updated usage[finish] to the corrective retry's finish_reason unconditionally discarded the first attempt's truncation signal - and the wave-8 test pinned that loss (finding 3, correctly). A genuine semantic dispute with the COLD-pass finding that motivated the change (stale finish misread complete reviews as truncated). RESOLVED ADDITIVELY same session: finish tracks the response whose content shipped; the first attempt's finish is preserved as usage[first_finish] when a retry ships; test asserts both. The gate's F2 (plan-prior wording nuance) was judged cosmetic/not-blocking by the gate itself. Also this round: the commit message's shell quoting mangled a code span (backticks inside double quotes executed) - message-only defect, the gate had already reviewed the staged bytes; re-commit uses single-quoted messages.

## 2026-09-27 remediation and alignment supplement

[EV-138 through EV-145](gate_evidence_20260927.json) record the upheld semantic-refusal rebuttal, corrected queue-estimate regression, pre-write adjudication for remediation commit 73313cf, and the staged-blob memory regression caught during Tools-to-marketplace synchronization. The machine-readable supplement preserves the original docket while keeping each new reviewed document within the broker size limit.

The alignment supplement also records fail-closed evidence persistence, bounded large-document review, array-shaped references, routing-fixture isolation, and factual rebuttals.

All entries through EV-151 are now included in [the canonical machine-readable docket](gate_evidence.json). The bounded broker repair permits the full central document to be reviewed again. EV-146 records forced text diffs for oversized source marked binary; EV-147 records production parser regression coverage. The earlier supplement is retained as a historical snapshot.

EV-148 records preservation of corrupt append-only evidence across all three metadata writers. EV-149 records numeric same-second artifact selection in the test helper. Both were reproduced before repair and their targeted regressions passed afterward; details and individual artifact references are in the canonical JSON docket.

EV-150 records the age-only lock stealing catch: existing locks are no longer removed based on age. Two new regressions and the full 203-case gate suite pass; operator verification and cleanup are required for abandoned locks.

EV-151 records reversible explicit caller encoding after a multiword name corrupted per-file attribution. The integrated production header/adjudication regression reproduces the old failure and passes after repair.


EV-152 (Blink, 2026-09-27) records the nine-round BLOCK of the first birdcam/cards.py commit - a paid 920-image title-card generator whose initial version carried 14 distinct latent failure-path defects (16 raw findings; two round-2 reports were stale re-reports of already-fixed code) (paid-range misflags, non-atomic writes accepting partial cards/fonts, force-regeneration destroying archived cards, billed-retry undercounting, overlapping-run manifest clobber, timestamp-lock races, lockless index overwrites, date.max overflow, malformed-manifest crash). Every finding was reproduced RED-first (test file grew 14 to 33 cases; full suite 217 OK) before commit c2ae400 earned CLEAR. Structural remedies: atomic temp+validate+replace chokepoints, an OS-level msvcrt/fcntl lock, merge-on-write manifest saves, and honest billed-versus-archived cost reporting.


EV-153 (Blink, 2026-09-27) records the static title-card-video wiring catch: the pre-commit proving run showed an UNCAPPED video-concat encode running to 7215s because Blink containers carry lying stream timestamps (80s stream inside a 1191s container) - the stills path's -t cap is load-bearing; and the gate's P2 showed container-duration audio padding outrunning a card's visual track. Fixed with the -t cap restored, a stream-vs-container honesty check on card MP4s, and a painted fallback; six new tests (suite 223 OK) plus a real-file 1199.2s 1080p30 assembly verified before commit c1eb108 earned CLEAR.

EV-154 (fleet, 2026-09-27) records the 41-round BLOCK arc of the round-table config page commit: stored XSS via insertAdjacentHTML, a backfill --yes that pre-authorized spend before the owner read the CLI estimate, store_optimize violating the EV-107 offline vacuum contract, resume clearing the halt under a live job or crashed-page orphan, shutdown leaving paid children, the review page's paid generation unserialized with pipeline jobs, Windows LockFile side-handle blindness (twice), and a string of orphan-detection holes. The lock schemes the author proposed first (Store write-then-reread, O_EXCL file, replace+grace) each admitted two winners and were rejected before the OS byte-lock design landed. All fixed with verdict-named tests (suite 412 to 466) before commit a9c4f2c earned CLEAR; one rebuttal accepted - the owner-self-spoof residual is the honesty clause's own class.

EV-155 (fleet, 2026-09-27) records the 22-round arc behind the owner's live Draft-topics failure: EV-154's "proven" parent delegation could never work in a real child because os.getppid() on Windows is not the spawner's pid (the in-process test rig shared one pid and masked it), and separately seats.slugify() validates 2-24 chars so a real 68-character search title killed the topics draw with BadTable. Withdrawn in favor of child-claims-itself (page holds the slot only for the spawn instant; children retry-claim), a full orphan/leftover lifecycle with the owner's Resume as the all-clear, an unvalidated slugify_name plus stem+index topic ids, and the page-UX fixes (dismissible log, every finish spoken with its exit code). Verified live on the owner's own field: 4 topics drafted, exit 0, visible in the topics box (suite 466 to 470; commits 6fb629c7 + b17db828).
## 2026-09-28 laser generator input-space saga (EV-163..EV-167)

- **EV-163 (validate-before-build):** gate_20260928-223907 (gpt-6-luna-pro) on the first staging of the new laser/generate_baroque_cover.py - no commit existed at BLOCK time; the fully remediated wave landed later as Nexusmill b79dfd38. build() ran before validate(), so --holes 1 divided by zero in hole_ys() and --holes 0 indexed an empty list - the advertised n_holes>=4 check was bypassed with a traceback. RED proven on both inputs; validate_config() now runs before build(), validate_bounds() stays post-build. The G38 skill gate also forced systematic-debugging before the fix edit - the process layered correctly.
- **EV-164 (input-space guard family, 3x P2 in one review):** gate_20260928-224357. (a) --spine 60 --hole-d 40 passed the spine-gap check while 20mm-radius holes overshoot the insets; (b) --cover-height 20 put hole rows outside the cover; (c) --hole-d nan defeats '<=' comparisons (NaN compares False) and wrote nan path coordinates. All three reproduced RED; guards: hole_d within 2*(min_inset-2), 2*hole_end_margin+hole_d within cover_h, and 'not (v>0) or not isfinite(v)' per dimension key.
- **EV-165 (engrave-piece containment):** gate_20260928-224817. --cover-height 100 passed every check because validate_bounds() only proved drawings stay on the 300mm SHEET; the fixed-size cartouche engraved ~6mm past the cover edge. Fixed structurally, not with a size constant: each piece draws into its own Canvas with engrave-only bounds; validate_pieces() proves engraving stays inside its piece rectangle at ANY parameter combination.
- **EV-166 (hole pitch vs hole diameter):** gate_20260928-225553. --holes 100 passed count/margin/containment checks - no check related pitch (~1.9mm) to hole diameter (4mm); adjacent holes merge into slots. Guard: pitch >= hole_d + 2mm. The first guard version itself divided by zero at --holes 1 and was caught by the agent's own regression battery before the next commit - the guard needed a guard; that near-miss is the strongest row of the batch.
- **EV-167 (inner-first cut order in the file):** gate_20260928-225921 (BLOCK) -> gate_20260928-230255 (CLEAR, sha 7330d7fb). Every red cut path emitted the outer rectangle BEFORE its lace holes; Bambu Studio's Inner Shape First defaults on, but the FILE ordered outer-first, so any subpath-order-honoring tool releases the piece before its holes are cut. cover() and spine() now emit all hole ellipses first, rectangle last - verified on the emitted SVGs (cover cut path = 7 M-subpaths, holes first, 3-L rect last). Notarized on Nexusmill b79dfd38.

All five rounds: same file, one landing commit (Nexusmill b79dfd38), every finding reproduced RED before its fix and every fix regression-batteried (10 adversarial inputs exit 2, default + variants exit 0). The saga is a clean demonstration of the input-space guard-class: four of five catches were parameter combinations no single check covered.

## 2026-09-30 .lac packager tranche (EV-175)

**EV-175 (Nexusmill, 2026-09-30)** records the 21-round arc behind the
Bambu .lac packager commit d1f74dd6 (media/laser/chest.lac - the owner-
ordered deliverable): a broken path anchor from the junk->laser source
move; the fa.generate (url, metrics) contract violated twice (heightmap
branch, then the --look branch the round after); rotated-part rasters
axis-aligned (transposed art on assembled faces) and bbox rasters
burning wood the cut removes (now masked even-odd to the part outline);
the input-space family (px_per_mm 0/neg/inf/overflow -> band [1,32],
NaN map coordinates -> load-time refusal); the truth-in-the-map family
(duplicate rows, truncated maps, swapped art assignments - all now
refused against the generator's mirrored part->art mapping); and the
doc-drift family (the plan sheet's corner detail redrawn twice - the
crossed-slot fiction, then parallel strips - before the true
perpendicular L; budget arithmetic 3-vs-4 sheets). Round 20 is the
transport-artifact lesson: the payload masker rewrites dotted-quad
version strings as IP literals, so the FileVersion rebuttal could never
stick across dispatches - resolved by building the value at runtime from
parts, bytes identical. The commit-time large-file guard also forced the
7.7 MB .lac out of laser/output/ into media/ without touching
--no-verify. Same session, systematic-debugging (read-only-file probe)
caught a pre-existing battery bug outside the gate's sight:
test_two_drawer_config_builds ran the generator CLI without --outdir,
so every full-suite run silently overwrote the committed 3-drawer
map/SVGs with a 2-drawer layout - the .lac work surfaced it as
mysterious map drift. Suite 77 -> 95, all verdict-named.

## 2026-09-30 Local-rung replay harness landing (EV-176, EV-177)

**EV-176 (Tools, 2026-09-30)** — three BLOCK rounds on `replay_local.py` (landing
`5a9a30d`) alleged: `_call_model` does not exist (with a proposed fix that would have
404'd on double prefix-handling), an `invert_guard` regex that "corrupts diffs", and a
dict-entry API cited to lines that do not exist in the file. All three disproven with
byte-level evidence (5-case execution transcript for the regex; live round-trip for the
call path); root cause: the reviewer audits calls into UNSTAGED `adversary_gate.py` and
invents its API. Kernels adopted: four new battery rows (run_round end-to-end behind a
fake transport; invert_guard coverage) and the upstream contract now documented in the
staged docstring. Mitigation for reviewers: when the call target is unstaged, treat
`--context` verbatim quotes as ground truth; never fabricate the hidden signature.

**EV-177 (Tools, 2026-09-30)** — the strongest row of the saga: round 4 caught a REAL
defect in the AUTHOR'S REBUTTAL EVIDENCE. The round-4 context quoted `_call_model` as a
bare 4-tuple passthrough while the code 3-unpacks it; the live file reads
`return _call_model_ex(model, user_content, timeout, attempts=attempts)[:3]` — the slice
was dropped because the quote came from the jCodemunch index cache, not the file. The
code was right; the "verbatim" quote was not. Lesson banked (G36-adjacent): byte-exact
quotes used as review evidence are re-read from the live file at dispatch time. An index
cache is not a source of record.

## 2026-09-30 Replay cap-fix saga (EV-178)

**EV-178 (Tools, 2026-09-30)** — kimi-k2.7-code went 3-for-3 on REAL measurement-integrity
defects in `replay_local.py` (landing `6fe0161`): byte-identical no-op "buggy" rounds
deflating the catch rate; never-sent pseudo-rows polluting rounds/malformed-rate/median;
and the author's first fix counting the skip bucket after filtering it (caught by the
author's own battery before review). All adopted with pinning rows. Fleet signal: kimi
clean single-verdict formats throughout, while coder-next rolls on the same payloads
produced one degenerate repetition loop and two duplicate-verdict markers — live evidence
for kimi as the rebuttal tier.

## 2026-09-30 Chain-reorder saga (EV-178)

**EV-178 (Tools, 2026-09-30)** — two BLOCK rounds on the reliability-tilted chain
reorder (`019b890`). r1 alleged the bare-ladder/pinned-chain split was newly introduced
(disproven: documented design, prior ladder equally bare, parity row strips pins by
intent). r2 was a new failure class: a SELF-REFUTING BLOCK — the artifact's body
concluded "The finding is wrong. The change is correct." and still emitted
`VERDICT: BLOCK`. Kernel adopted: ladder comments now say "endpoint pins live in
DEFAULT_CHAIN" instead of "(reliability-pinned)" on bare entries. Lesson: when the body
agrees with the rebuttal but the verdict line contradicts it, address any surviving
kernel and re-run with an addendum — never argue the verdict line.

## 2026-10-03 Prospective text activation (EV-187)

**EV-187 (Tools)** — the xAI backup gate caught a real retroactive `.txt`
classification error: commit `3165db811249` legitimately lacked two text
evidence keys under the old rule. The owner selected an anchored prospective
boundary. Commit `625d4c586456` adds a separate immutable text marker,
preserves existing baselines and notes, and keeps all staged text reviewed.
The final Tools audit walks 142 commits with no violations or overrides.
All three destination migrations passed their own exact-byte xAI gates.
Missing, malformed, moved and shallow markers apply the rule everywhere;
nine disposable Git regressions cover the boundary. Installation and fresh
source isolation passed; the running native Codex binding needs quit/reopen.
## 2026-10-10 Experiment-10 transfer landing (EV-195)

The semantic-delta payload + BLOCK-finding adjudication tranche (owner order
2026-10-10, local-gate experiment #10) drew one BLOCK on its first round:
hy4-preview flagged that finding_adjudicator.py was missing from
runtime_loader.CATALOG, so the certified enforcement runtime would not
ship it and the gate's deferred import would fail silently in production
while every working-tree test stayed green. Remediated in-session with
the CATALOG entry plus an AST-based catalog guard test. The finding is
itself the transfer's thesis: verbatim anchor, concrete trigger, producing
caller, broken behavior - the anchor quad the layer now enforces.
## 2026-10-10 Experiment-10 transfer deployment (EV-196)

A second BLOCK caught a real deadlock: the CATALOG addition makes the
immutable active installer emit old-catalog manifests the new loader
rejects. The bootstrap activation escaped it - and then exposed a deeper
collision (write_generation validates a new-catalog manifest against a
generation directory the failed attempt wrote under the old catalog).
Unblocked by removing the poisoned derived generation dir; runtime now
pins 2f90fae (20 files). Epoch-handling for write_generation is the open
follow-up.
## 2026-10-10 EV-196 resolved (0ac7e77)

write_generation now self-heals stale-era generation directories for the
same commit under a digest proof (generation bytes are a deterministic
function of commit+catalog); foreign bytes and the ACTIVE commit's
directory are hard refusals. The landing validated the normal activation
path end-to-end - post-commit auto-activation installed 0ac7e770 with no
manual bootstrap. Row amended in place with refs.
## 2026-10-10 T1 notary guard catch (EV-197)

The merge-predecessor BLOCK: the window guard hashed head^ while the HMAC
chain binds to the most recent mac-carrying ANCESTOR (second parent for
merges). Factored the shared selection walk; dated-merge regression test;
WARN-round LOWs (SystemExit leak, weak assert) fixed in the same session.
## 2026-10-11 T3 config-hooks saga (EV-198)

Eight BLOCK rounds on the config-hooks arming module - stacking orders,
rollback restore bugs, foreign-launcher substring matches, shell write
forms (flag, key-value, key=value), boundary evasion - plus the pilot
round's repo-wide notarization and push breakage from guessed args.
All fixed with the exact shim invocations after empirical argv/stdin
probes; landed ef40e25 THROUGH the new config hooks as the pilot.
## 2026-10-11 Plugin 0.3.7 refresh catches (EV-199)

Two BLOCK rounds on the adversary-gate marketplace refresh: flattened
shim layout broke the installer and self-check; a bare timeout=60 in
the vendored _run_git (fixed at Tools source); and transplanting the
certified-runtime modules whose paths assume the source suite. Plugin
rebuilt to its own architecture; landed b7db336.
## 2026-10-11 Certified-runtime layout port (EV-200)

The runtime trio is now layout-derived (GATE_DIR, discovered generation
segment, existence-derived catalog) - the SAME BYTES run at the author
suite and ship in plugin 0.3.8. Two BLOCK rounds caught the three
paths the port missed and a runbook that would have dead-ended a plugin
operator; one finding was rebutted by the author's own render test.


## 2026-10-11 OpenRouter observability pipeline, round 1 (EV-201)

**BLOCK, 1 MEDIUM** (gate_20261011-153637): `control.py` spawned the poller with
Windows-only Popen `creationflags` unconditionally — a `TypeError` on POSIX after
`docker compose up`, poller never starts — and `cmd_stop` could only force-kill via
Windows `taskkill`. The whole control plane had been live-verified on Windows only.
Fixed, not rebutted: `_popen_creationflags`/`terminate_pid` platform splits + 4
branch-forcing tests. Notable: the remediation itself re-committed the same class once
(`signal.SIGKILL` at call time, absent on Windows) and the author's own RED-first
platform-forcing test caught it before re-review — the T1 invariant-test pattern paying
for itself inside one cycle.


## 2026-10-12 Observability backfill, round 3 (EV-202)

**BLOCK, 1 MEDIUM + 2 LOW** (gate_20261011-215739): `day_windows` treated
`--end` as an exclusive midnight — single-day backfills enumerated nothing and
every run silently skipped the end day's generations (the author's live test
only passed because it ran after UTC midnight). Plus an IndexError on a bare
`sk-or-v1-` prefix and the new command missing from the usage text. Fixed with
inclusive-end/exclusive-boundary windows + 6 new tests (suite 30); landed in
Tools 89d6633. Lesson: boundary semantics escape authors who test only the
happy middle — the reviewer reads the arithmetic, not the live-run luck.

## EV-203 - 2026-10-12 - Tools 3544504 - the new tier-2 ladder reviews its own replacement

**Rounds:** gate_20261012-122708 (BLOCK, 4 findings) -> 130726 (WARN/3) -> 131547 (WARN/2) -> 132223 (WARN/1) -> 132752 (CLEAR).

**Catch:** deepseek-v4.1-flash effort high (the newly pinned tier-2) reviewed the ladder swap that installed it. Headline: `BatchReviewPending` SUBCLASSES `SystemExit`, so the new audit-fallback's inner `except SystemExit` swallowed the pending-resume signal and would have paid a second batch alongside the live one (HIGH, fixed by clause order + delist-gated fallback). Plus: fleet `GATE_LADDER` left mirroring retired hy4/kimi (MEDIUM, parity restored); audit rows misattributing the serving model (LOW); pre-write path losing the tier-2 effort/budget via the compat API (LOW); non-hermetic test (LOW); money-safety comment corrected to the adjudicated sunk-receipt semantics (LOW); batch scan_queue not forwarding the documented effort + stale docstring (LOW); `or "high"` resurrecting the documented empty-disable (LOW); pending-test not arming the fallback (LOW); manual `--model` overrides inheriting forced effort/budget against the verbatim-override doctrine (LOW).

**Lesson:** when a fallback wraps an exception that SUBCLASSES the pending signal, clause order is the money-safety invariant - and a moved call seam (compat -> new API) must sweep every consumer in the same diff: fleet mirror, pre-write caller, batch transport, tests.

## EV-204 - 2026-10-12 - DEFERRED: two unadjudicated evaluation findings (owner order: docket for later consideration)

**(1) Epoch rollback** (`_current_rules_epoch` reads the working tree; `.githooks/` stays editable; gate reviews staged-only): unstaged epoch writeback defeats stale-clearance expiry. Premises verified in live code; flagged independently by flash-high and unanimously by the fusion council. Originally hy4-CLEAR (suspected false negative). **(2) Chain-mac re-anchoring** (audit-time GENESIS walk vs write-time prior; note-authored exemption fields): later-arriving notarized ancestors can flag valid notes as tampered. PLAUSIBLE (multi-clone path not executed). Also originally hy4-CLEAR.

Both deferred for a later adjudication round; refs in the machine-readable row.


## EV-205 - 2026-10-13 - Tools 517f28c - the daily-docket ship gate, 19 rounds (13 carrying findings)

**Rounds:** 021017..052126 (18 BLOCK/WARN + WARN-land). The deepest review battle in the gate's history - over a push-gate refinement, not new surface area.

**Catches (headline):** every escape hatch in the author's own first drafts: unresolvable BLOCK rows (no fix-forward path, ever); REJECTED-as-resolved (a 4xx submission storm silently disarming the barrier); notarization-exemption dead branch (every outgoing commit is notarized by construction); stale-ROW poisoning of all future commits touching the same files; partial-staging subset escape from tree-equality keying; spanning-rounds bypass of single-entry matching; a HIGH union matcher that permanently refused ALL tier-2/gate-suite pushes; POSIX killpg on an inherited group killing the stop command itself.

**Meta-lesson (the docket's strongest row yet):** three of the author's own remediations were broken by the NEXT round - each fix addressed the reported trigger and opened a different hole (self-resolution -> dead branch; REJECTED-resolves -> laundering; single-entry union -> spanning bypass). Consecutive adversarial rounds on the SAME diff are the only thing that caught them; single-round review would have shipped all three.

**Resolution:** Tools 517f28c - time-scoped file-coverage matching throughout; 2 LOWs landed recorded (mixed-tier commit gap, per-checkout audit state).
## EV-206 - 2026-10-13 - Tools 4cedc53/158d6b8 - prompt-layer consumer matrix

- **Catch (LOW):** round gate_20261013-114935 found a dead, divergent duplicate of the
  _builtin_instructions/_resolve_instructions pair in hy4_review.py - the 2b insert
  anchored at def review() landed a second pair after _feed while the tranche-2 pair
  (without the expectation-audit branch) stayed above it. Runtime was correct (Python
  rebinds to the later pair; 10/10 tests green) but a future edit at the first grep hit
  would have been silently inert on the fail-open path (F811-class).
- **Author initially:** shipped the WARN inside the landing commit, duplicate unnoticed
  and invisible to the passing tests.
- **Resolution:** same-session remediation 158d6b8 deleted the earlier EA-less pair;
  batteries green, py_compile clean; the follow-up round took VERDICT: CLEAR with no
  findings (artifact gate_20261013-115326.md).
- **Refs:** Tools 4cedc53, 158d6b8; .adversary/reviews/gate_20261013-114935.md (WARN
  round); Tools .adversary/reviews/gate_20261013-115326.md (CLEAR round).
## EV-210 - 2026-10-14 - Blink afbf650 - planner budget raised, deadline forgotten

- **Catch (LOW):** round gate_20261014-135109.md reviewed the PLANNER_MAX_TOKENS
  16000->65536 fix for the multi-song starvation outage and caught what the author's
  own live proof recorded but the author never reasoned about: the successful 8-song
  probe took 123s while call_openrouter still rode the shared HTTP_TIMEOUT_SECONDS=90.
  The reviewer tied the finding to the diff's own remediation row ("the new budget is
  the first configuration that can sit past it"), traced the TimeoutError path to both
  LLM_ATTEMPTS failing -> plain-video posting (the exact outage the fix claims closed),
  priced the paid-for-and-discarded completion risk, and named the one-call verification.
- **Author initially:** treated the 123s probe as proof, not noticing it exceeded the
  90s constant it ran under - it survived on per-socket-op semantics (server delivery
  luck), not on a deadline the code guaranteed.
- **Resolution:** same-session PLANNER_HTTP_TIMEOUT_SECONDS=300 via a default-preserving
  _http_json(timeout=...) param; default/override threading pinned by tests; round 3
  CLEAR (gate_20261014-135957.md). Blink afbf650.
- **Refs:** Blink afbf650; Blink .adversary/reviews/gate_20261014-135109.md;
  birdcam/enricher.py PLANNER_HTTP_TIMEOUT_SECONDS.

## EV-211 - 2026-10-14 - Blink afbf650 - the offline-contract test that did live DNS

- **Catch (LOW):** round gate_20261014-135713.md caught a defect IN the round-2
  remediation itself: the new test_http_json_timeout_default_and_override patched only
  _open_url, so _guard_url ran a live socket.getaddrinfo('replicate.com') - the suite
  would error on any offline box, contradicting the test file's own module contract
  ("Offline unit tests ... no network, no ffmpeg"). The reviewer verified the positive
  too (assertion shapes match the real call) before clearing the fix itself.
- **Author initially:** wrote the no-network test with a network dependency - the exact
  class the file's existing guard tests had already solved by pinning getaddrinfo.
- **Resolution:** same-session fix pinned enricher.socket.getaddrinfo like its siblings;
  battery 256 OK; round 3 CLEAR (gate_20261014-135957.md). Blink afbf650.
- **Refs:** Blink afbf650; Blink .adversary/reviews/gate_20261014-135713.md;
  tests/test_enricher.py test_http_json_timeout_default_and_override.
## 2026-10-16 colibri-bounty P0 landing rounds (EV-223)

- **EV-223 (gate-review BLOCK x4 + WARN, tier-1 deepseek-v4.1-flash with one qwen3.8-omni-flash failover):** 
  five dispatch rounds on the Nexusmill colibri-bounty P0 sync-layer landing (6adaa1c6). 
  Ten findings across six review rounds, none disputed, every code remediation RED-first (offline suite 19 -> 27): r1 - a failed sherlock 
  issues fetch persisted has_issues_dump=0 WITH the repo's pushed_at, so the skip guard blocked every retry 
  forever while status/CLI reported success (+2 LOW: null warden/tag joins; wrong-premise default-root test); 
  r2 - --max-pages bounded against the cumulative checkpoint counter (bounded runs on advanced checkpoints 
  fetched ZERO pages, exited 0); r3 - `if limit:` conflated 0 with None (--limit 0 from a budget counter 
  triggered the MOST expensive full sync) and negatives tail-sliced; r4 - the pushed_at skip guard applied 
  uniformly, but sherlock findings publish as ISSUES with NO git push: pre-publication syncs kept empty dumps 
  forever, silently; r5 WARN 3 LOW - --max-pages 0/-1 silent zero-page ok, wrong-shape-but-valid-JSON 
  config.json crashed every CLI path, skip guard ignored tarball existence; r6 WARN - a comment-wording LOW on the F1 raise's rationale (comment-only, not re-raised on the final CLEAR). The r4 fix triggered a live 
  corpus heal (460/460 issue dumps re-fetched, tarballs skipped, zero errors). Final dispatch one-round CLEAR. 
  Full row with refs: gate_evidence.json EV-223-P0-LANDING-ROUNDS.

## 2026-10-17 3DPrinting arming: pre-gate biome stdin false-block (EV-224)

- **EV-224 (pre-commit local pre-gate, deterministic layer; biome 2.5.15):** the pre-gate refused the
  3DPrinting zcode-arming commit with `biome-parse tools/zcode_stop_gate.mjs` on a file with NO parse error
  - a byte-identical vendored copy of the gate-cleared Nexusmill twin (e5995de1). Reproduced live with a
  captured transcript: biome 2.5.15 `check` exits 1 "The contents aren't fixed" on canonical minimal input
  (P1: `const x = 1;`) and on the format-canonical + shebang-stripped twin (P3; P4: the not-fixed exit is not
  even stdin-specific) - the disable flags do not prevent it - so the pre-gate fires on any non-zero exit whose
  output matches /pars/i, and the match lands on `JSON.parse` inside the source biome echoes (P2). Any staged
  .js/.mjs containing "pars" false-blocks; content-preserving fixes do not clear it. EV-124 "deterministic
  layers never false-block" class: tool-version drift re-evaluating under broken exit semantics. Remediation:
  local .mjs left uncommitted (junk/), Stop hook wired to the committed Nexusmill twin by absolute path; the
  arming commit landed CLEAR (3DPrinting b425415, artifact cited in refs); real regex/invocation fix is
  owner-ordered work on adversary_gate.py `_pregate_check_one`. Full row with artifact refs:
  gate_evidence.json EV-224-PREGATE-BIOME-STDIN-PARS-FALSEBLOCK.

## EV-225 - the EV-224 fix session: three WARN-round catches and the runtime refusing to install WARN-cleared engines (2026-10-17)

Owner option (a): a SEPARATE session fixed the biome pre-gate (the session whose
commit was blocked did not edit the gate). The remediation itself was policed:
round 1 WARNed that the temp-cwd probe dropped repo biome.json authority; round 2
WARNed that _repo_root()/_run_git fails via SystemExit (degrade path would hard-
abort) and that the check logic changed twice under one _PREGATE_LOGIC_VERSION;
and post-commit activation REFUSED to certify either WARN round as installed
enforcement - the machine kept executing the old engine until round 3 landed
CLEAR (d18b0af). validate_generation also caught a -B-less snapshot import
dropping __pycache__ into the generation package (cleaned same session). The
blocked universal-tools 1.2.0 tranche then landed UNCHANGED through the fixed
engine (bea1a55, tier-2 CLEAR). Full row with artifact refs:
gate_evidence.json EV-225-PREGATE-BIOME-FIX-3-ROUND-ACTIVATION-GATEKEEPING.


## 2026-10-17 Tools zcode arming twin: nine BLOCK rounds on agent-authored guard code (EV-226)

- **EV-226 (gate-review BLOCK, nine rounds, Tools 65eb0c7):** the repo-by-repo zcode twin
  port (owner order: "the port is to be completed by you for you, its repo by repo") put
  five hook scripts + a health helper + a project .zcode/config.json through the gate, and
  the external reviewer caught nine real defect classes the author's own 21-test suite sat
  green over: the G42 fail-arm denying its own recovery command; the suite able to burn the
  owner's one-shot escape; a stale-index re-commit reviewed against pre-fix bytes; payload
  caps summing past the 10000-char budget so the snapshot was silently dropped (the
  blank-slate condition the hook exists to prevent); subprocess latency unbounded inside
  the 45s hook window; the mid-FAIL apparatus lock covering only 3 of 6 mounts and omitting
  the git metadata dir (one silent Write could defang the stop gate or the commit gate);
  fail-triggers with no in-band remediation; locale-codepage stdout silently losing G44
  ingestion for non-ANSI summaries while tests passed on the shared failure prefix; and a
  mkdir remediation arm first admitting traversal, then rejecting split-residue whitespace.
  Every fix landed test-first (23 decision-level cases); one rebuttal - the shared one-shot
  escape as the mjs gate family's cross-gate contract - was filed and ACCEPTED by the
  reviewer (round 8 explicitly did not re-raise it). The pattern this row evidences: the
  gate's value on the agent's OWN enforcement code, where self-review is weakest. Full row
  with artifact refs: gate_evidence.json EV-226-ZCODE-TWIN-9-ROUND-PORT.


## EV-229 - the tier-2 catch on the colibri-code-review twin port (2026-10-18)

The first repo-by-repo port of the arming twin INTO colibri-code-review (from the Tools
twin) was BLOCKed by its own tier-2 review with two real defects the port had carried
in verbatim from its sources: the G6 guard's one-shot OVERRIDE escape failed OPEN on a
directory or undeletable OVERRIDE (Test-Path is true for directories; Remove-Item
without -Force silently no-ops; the guard then allowed without burning - the exact M2
class the co-shipped stop gate had already fixed in mjs), and the G43 one-shot unlock
flag was bound by a 15-bit path hash whose stored content was never read back, so a
colliding path could ride another target's unlock. Both were fixed red-first with
verdict-named tests (27/27); the same unfixed OVERRIDE shape remains exposed in the
Nexusmill and Tools G6 guards until those repos take the fix. The pattern this row
evidences: porting reviewed code re-imports its review debt - every port needs its own
gate round. Full row with artifact refs: gate_evidence.json EV-229-TWIN-PORT-TIER2-CATCHES.


## EV-230 - the later rounds on the twin port: read-side codec, test hygiene, serialization (2026-10-18)

Rounds 2-3 of the colibri twin port's own gate kept earning their keep: the G44 ingest
reader rode the locale codec instead of the UTF-8 the memory server emits (latent on
this UTF-8-locale host, live on any cp1252 machine - the read side of the silent-loss
class the file's own comment claimed fixed), the burn-positive override test could
strand a REAL machine-global one-shot escape with no cleanup (an interleaving this
session's own parallel gate rounds demonstrated live), the same test was order-dependent
on a missing parent dir (the Tools round's WARN), and the docket JSON itself was
reserialized at the wrong indent - the EV-158 class, a one-row addition dressed as a
7,400-line diff. All fixed with a stub-server contract test; suite 28/28; the sibling
Nexusmill and Tools guards took the EV-229 fix the same session. Full row with artifact
refs: gate_evidence.json EV-230-INGEST-READ-CODEC.
## EV-231 - the jcodemunch-mcp arming port gauntlet: nine rounds, two MEDIUMs, and the near-false rebuttal (2026-10-18)

Fully arming a fourth repo for zcode (grounding twin, guards, repo_health suite, gate
driver) took the gate nine rounds. The port's own hole: the two newly wired hook scripts
sat in none of the three apparatus enumerations, so mid-FAIL the G6 guard itself was
defangable (the r64 class). The deeper catch: the shared-ledger outage rows wrote
current=null, which the guard's own-name test can never honor - G42 disarmed exactly in
the fail-closed state it exists for; the ledger now self-identifies via its own location.
Round 6 is the row's cautionary core: a rebuttal claiming a staged .gitignore rule the
reviewer could not see was ONE VERIFY STEP from shipping false - the rule's patch had
silently never applied (a failed earlier script aborted before reaching it); the
check-ignore probe caught it and converted the rebuttal into a fix. Six LOW classes
fixed besides (notary signalling, foreign-verdict ownership, skip/dirty display,
recovery-path marker, fallback-name asymmetry, budget-era drift); the master-side
backlog (sticky tamper per-repo keying, add -A gating) is reported to the owner. Full
row with artifact refs: gate_evidence.json EV-231-JCM-PORT-GATE-GAUNTLET.

## EV-232 - the RSI corpus library's own birth gauntlet: four rounds, six census defects, one unprovable rebuttal (2026-10-18)

The recursive-self-improvement program's very first tranche - the library that mines every colibri review into root causes - went through four BLOCK rounds and a WARN. The catches: append-mutated ledgers duplicated wholesale on every collect, edited sources left phantom findings behind, distinct review records (base vs __r2 files, same-sha re-audit segments) collided and deleted each other, manifest modes collapsed to the last row, the certain-skip tier was unreachable dead code, and the rollback test proved nothing. A clean rebuild after the fixes recovered 33 reviews and 143 manifest rows the defects had silently destroyed. The cautionary core is round 1's rebuttal: the fixtures WERE staged, but .md files never reach the code-review payload, so the reviewer correctly refused out-of-band citations - upheld-as-unprovable, then fixed structurally by inlining the fixtures as code. Suite 19 -> 30; landed e8b01231. Full row with artifact refs: gate_evidence.json EV-232-RSI-T1-GATE-ROUNDS.

## EV-233 - the RSI trend instrument's own honesty claims: two rounds, both about the baseline comparison (2026-10-18)

T5 - the measurement tranche of the same RSI program - drew two BLOCKs on the honesty
instrument's own honesty. Round 1: with no snapshot denominator, the renderer still
printed "at or below baseline" - a directional claim nothing measured, two sections under
a headline that said n/a. Round 2 (tier-2 after a provider error): the headline summed
every agent and compared the aggregate against a single-author baseline - agent-mix
drift alone could read as improvement; proven live on the real corpus, where the pre-fix
83.7 aggregate was the owner's rows diluting phantom-man's true 86.2 into a false
below-baseline read. Both fixed RED-first (verdict-named regressions; suite 79 -> 85): a
missing denominator now renders an explicit no-comparison statement, and the headline is
matched to the baseline's own author population with per-author rows as never-compared
context. Landed c82015de round-3 CLEAR. Full row with artifact refs: gate_evidence.json
EV-233-RSI-T5-HONESTY-INSTRUMENT.
Round-3 CLEAR artifact: Nexusmill .adversary/reviews/gate_20261018-144707.md.

## EV-234 - the context-pack tranche: three WARN findings, one visible in the author's own smoke (2026-10-19)

The RSI-inverted priors module drew two WARN rounds on the quality of the context it
hands the reviewer: commented-out contracts polluted the protocol surface; a big code
map could silently push the priors section - the reason the change exists - out of the
pack; and bare import segments were counted as external dependencies. The third is
the lesson: the napier live smoke had PRINTED the bogus "src (5x)" dependency line and
it went unexamined until the reviewer quoted the generating code. All three fixed
RED-first (comment stripping; priors-reserved budget; only @scope/pkg counts).
Landed 8509d25f round-3 CLEAR. Full row with artifact refs: gate_evidence.json
EV-234-BOUNTY-T2-CONTEXT-PACK.

## EV-235 - the forge-path tranche: two BLOCK rounds, one reintroducing the tranche's own failure class (2026-10-19)

The foundry wiring drew two BLOCK rounds with the same core catches: the dep-prep root
walk used an exclusive boundary while framework choice used an inclusive one, so a
foundry.toml AT the code root silently no-op-ed dependency preparation while the runner
forced the foundry platform - every file would skip silently, the exact class the
tranche exists to kill. The author's live napier verification had passed only because
napier's projects are nested, and the tests dodged the boundary the same way. Also:
unguarded forge invocation (abort-the-contest, breaking fail-soft) and failed installs
recorded as installed. Fixed RED-first with a single shared _foundry_root helper,
fail-soft prepare, and rc-checked installs recorded in stats. Landed 33383e72 round-3
CLEAR. Full row: gate_evidence.json EV-235-BOUNTY-T3-FORGE-PATH.

### EV-242-BOUNTY-P2FOUNDRY-BATCHAUDIT - 2026-10-20 - Nexusmill
**Layer:** tier-2 batch audit (deepseek-v4.1-flash:batch) BLOCK on landed tree 771ad9 (p2_scanner/p2_static/test_p2_foundry), surfaced by the W3 docs commit's audit drain

**Caught:** (LOW) _remapping_pins re.search took only the first remapping per line so one-line remappings arrays under-installed deps; (LOW) default_runner forces the foundry framework for any file under a foundry.toml with no forge-presence guard, skipping every file when forge is absent; (LOW) adding 'lib' to SKIP_DIRS excludes any contest source living under a path component named lib from static AND llm review.

**Severity:** LOW x3 (fail-soft bounded; reviewer-bounded premises)

**Author initially:** Verified against CURRENT on-disk source per G35 before any re-fix: F1 verified-stale - _remapping_pins now uses re.finditer with the EV-237-F1 docstring ('ALL entries per line'), fixed by the W5 wave (dedb6722) AFTER the audited tree; F2+F3 adjudicated as documented design trades, not open defects - in-source comments state the deliberate choices (autodetection never trusted: fail-loud foundry prep errors beat the silent-skip; lib/ = foundry deps, never scan units) and both residuals are premise-bounded (forge installed per P2.1-T3 premise; no pack contest ships source under lib/).

**Resolution:** No re-fix shipped: one finding verified-stale (fixed in a later landed tranche), two adjudicated-by-design with residuals on the record. The audit_findings BLOCK row stands as the catch; this row is the same-session record. Residual watch: if a future contest tarball ships source under lib/ or forge goes missing on the host, revisit SKIP_DIRS/framework forcing.

### EV-243-G6V2-SKILL-ENFORCEMENT - 2026-10-20 - Nexusmill
**Layer:** gate-review BLOCK x2 during the G6 v2 build (owner order 2026-10-20: jcodemunch as hook-enforced skill after the second grep drift)

**Caught:** (MEDIUM) the v2 inRepo blob widening matched PATTERN tokens - 'zcat app.log | grep nexusmill' from an outside cwd false-denied, contradicting the v2 contract and risking a wasted one-shot OVERRIDE; (LOW) POSIX-token comments claimed a nexusmill-substring collapse test the code no longer performed; (HIGH) the Claude-guard reason-block rewrite collapsed the here-string terminator onto the next statement ('"@    $out = @{') - a PowerShell parse error that silently disabled the Claude-mount G6 guard, and the zcode-only test suite structurally could not see it.

**Severity:** HIGH x1 + MEDIUM x1 + LOW x1 across the arc

**Author initially:** All accepted, fixed RED-first: blob terms gated on $sawTarget (cwd-only commands with no path-like targets cannot deny); comments rewritten to the actual v2 rule with the bare-/nexusmill spelling documented as the r8-F2 residual class; terminator newline restored + PARSE_OK verified; two permanent tests added (PSParser tokenize of both Claude twins + empty-payload fail-open).

**Resolution:** Landed across b11bc87c + 43ca69fb + 7de50ff2 (all gate CLEAR + notarized) and the final Tools backport 97292ce (twins byte-identical each round). Suite 80/80 final (observed sequence 72/75/77/78/80 across the arc, each a fresh full-suite run). AMENDED 2026-10-20 (rounds 3-4): the arc ran FOUR gate rounds with FIVE real catches and zero rebuttals - 'rg -e VAL <repopath>' outside-cwd allow (round 3, fixed via the flagPattern discriminator after the naive fall-through broke the r9-F1 decoy tests), 'cd <repo> && rg' outside-cwd escape + the cross-repo mark-header claim (round 4, fixed via the cd-operand pre-pass + an accurate header). The arc is the enforcement loop working as designed: the gate caught defects in the guard that enforces the rules, including one class (cross-twin parse rot) the existing suite was blind to.

### EV-244-GIT-DO-ONLY-DRIVER - 2026-10-20 - Nexusmill
**Layer:** gate-review BLOCK/WARN x6 rounds on tools/git_do_only.py + tests (the parallel-session scoped-commit driver, owner order after the git-2.56 --only tip verification)

**Caught:** (MEDIUM x5 r1) glob metacharacter re-interpretation of expanded names; core.quotePath C-escaping corrupting non-ASCII round-trips; notary failure hidden from the exit code; check-to-commit TOCTOU in a disarmed clone; the driver's log committable by a broad pathspec. (MEDIUM x2 + LOW r2) test helper decoding git output with the locale codec (cp1252 mojibake); print() crashing on non-cp1252 filenames AFTER a successful commit; droppings test that proved nothing. (MEDIUM r3) basename matching silently dropped same-named files at depth. (MEDIUM x2 + LOW r4) deep in-repo msg files riding broad pathspecs; tree-mismatch fallthrough still notarizing unverified bytes; a test comment contradicting its assertion. (HIGH r5) THE BASE-REV RACE: a parallel commit landing during the gate check made the driver's commit PARENT the new HEAD while carrying a tree built from the old base - silently reverting the other session's landed work, with the tree guard giving a false all-clear. (LOW x2 r5) UTF-16 msg-file decode crash; glob test not exercising the input-pathspec case.

**Severity:** HIGH x1 + MEDIUM x10 + LOW x4 across five finding rounds (r1-r5) plus the CLEAR landing round (r6); the r4 WARN+BLOCK pair reviewed the same diff

**Author initially:** All accepted, fixed RED-first each round: the frozen-index commit construction (the commit consumes the reviewed scratch index - the TOCTOU closes by construction, not detection); ls-files -z everywhere; notary rc flips exit; reserved-paths semantics settled over three rounds (exact repo-relative path for the log filename + this run's msg file at any depth - a named lockfile reservation, everything else commits); pre-commit HEAD re-check + post-commit parent verification closing the base-rev race; stdout/logfile UTF-8 hardening; every catch carries a regression test (suite grew 6 -> 11).

**Resolution:** Landed 58db4452 - the driver's own dogfood commit, made BY the driver through the real armed gate (gate CLEAR + notarized, exit 0): the ultimate integration proof. Live verification of the underlying git behavior precedes the build (junk/verify_only_commit.py + GIT_TRACE: --only fires the config pre-commit hook against git's private next-index; anti-sweep, correct review bytes, notarization all proven on 2026-10-20). Six rounds, ~16 findings, zero rebuttals - the budgeted arc for a concurrency-critical tool.


### EV-245-MATCHER-V3-ROUNDS-1-2 - 2026-10-20 - Nexusmill
**Layer:** gate-review BLOCK x2 rounds on the matcher v3 tranche (colibri-bounty match_llm.py + match.py::match_findings_v3 + s5 adjudicator passthrough + the p2_llm slug-pin repair)

**Caught:** (MEDIUM) match_llm.adjudicate_pairs: bool('false') is True - a stringified same_bug NO verdict promoted as YES, violating the fail-closed contract the module's own docstring states; the accompanying unit test even ASSERTED the buggy truthiness ('definitely' -> True). (LOW) match_findings_v3: title-equality used_s marked every same-title twin of a v2-matched title used, so an unmatched twin could never be adjudicated - a recall gap in the new channel. (LOW) stats['promoted'] counted YES verdicts, not landed promotions (the greedy drops conflicting pairs) - misleading channel-health accounting.

**Severity:** MEDIUM x1 + LOW x2, one round

**Author initially:** All accepted, fixed RED-first: a literal JSON true is the only YES (the test rewritten to the strict contract: 'false'/'0'/'no'/None/absent -> NO); multiset Counter used_s so exactly K twins of a K-matched title are marked used; the stat renamed yes_verdicts with an honest-name test. Suite 162 -> 164.

**Round 2 (BLOCK, both accepted):** the r1 multiset used_s fix was itself defective - v2 matching the LATER same-title twin left the already-consumed twin eligible (double-match); REVERSED to v2's conservative title-equality (the funnel's title_key dedup makes duplicate titles unreachable - the r1 'recall gap' could not occur in practice while its fix opened a real defect). int(2.5)/int(True) pair numbers coerced to valid indices; now only real JSON integers count. Suite 162 -> 165.

**Resolution:** Landing commit follows this row in the same session (git_do_only scoped tranche); the round's artifact is .adversary/reviews/gate_20261020-211455.md.

### EV-246-GROK47-DOCKET-SCHEMA (2026-10-21, Nexusmill)

**Layer:** gate-review WARN x2 rounds on the grok-4.7 feature-run artifacts commit (3 JSON ledgers; Nexusmill 0dd80699).

**Severity:** LOW x2, two rounds

**Caught:** 6 new manifest rows appended as ROOT KEYS outside `entries[]` (invisible to live-queue consumers); deferred rows used `reason`/`unblock` instead of the array's established `why_deferred`/`unblocks`.

**Author initially:** Rows placed at manifest root + wrong field names - schema taken from the `_convention` docstring, not the live rows.

**Resolution:** Both fixed in Nexusmill 0dd80699 (relocation + renames; adjudication 'fixed': 3). Lesson: convention docstrings drift; the bytes are the contract.

### EV-247-AUDIT-BLOCK-771AD9D9-ADJUDICATED (2026-10-21, Nexusmill)

**Layer:** tier-1 sampled batch-audit BLOCK (2026-10-19, tree 771ad9d9bb, p2_static.py foundry wiring) - driver-check warning on every commit since; adjudicated same session as the GROK47 run.

**Severity:** LOW x3 (adjudicated: 1 fixed / 1 premise-excluded / 1 deliberate)

**Caught:** (F1) `_remapping_pins` first-match-per-line only; (F2) forced-foundry skips all files when forge absent; (F3) `lib` in SKIP_DIRS excludes contest source under lib/.

**Author initially:** None - adjudication row; no new code touched.

**Resolution:** F1 FIXED on current bytes (finditer - the P2 session's EV-237 F1); F2 premise-excluded (forge installed is the P2.1-T3 premise; fail-soft records skip_reasons); F3 DELIBERATE (P2.1-T3 comment: lib/ = foundry deps, never scan units; lib/-sourced-contest edge risk accepted). No new remediation owed.

### EV-248-GROK47-T1-LEDGER-RECONCILIATION (2026-10-21, Nexusmill)

**Layer:** adversary gate tier-2 BLOCK (gate_20261021-033617, qwen3.8-omni-flash) on the GROK47 T1 p2_llm calls_detail ledger

**Caught:** Claimed the reconciliation test fails deterministically because per-row rounded costs cannot sum to the rounded cumulative. The arithmetic was wrong (round(0.000078, 4) is 0.0001, not 0.0 - the suite passed twice), but the underlying class was real: an independently rounded per-call cost diverges from the rounded cumulative for arbitrary inputs.

**Severity:** MEDIUM (rebutted as a deterministic-failure claim; the divergence CLASS was real)

**Resolution:** Rebutted with the arithmetic correction AND hardened by construction: ledger cost_usd is now the cumulative counter's after-minus-before move (telescoping invariant - rows sum back to cost_usd for ANY sequence), pinned by a second test on arbitrary prices. Reviewer verified the rebuttal against the bytes (follow-up WARN cleared). Landed in 42636710.

**Landing commit:** 42636710  
**Lesson:** A wrong arithmetic table can still point at a real invariant gap - close the class by construction instead of arguing the example.

### EV-249-GROK47-T1-TITLE-KEY-JOIN-COLLISION (2026-10-21, Nexusmill)

**Layer:** adversary gate tier-1 BLOCK (gate_20261021-041546, deepseek-v4.1-flash-1017) on the GROK47 T1 verify_unit originals join

**Caught:** The first verify_unit fix joined model echoes to input candidates on frozenset(norm_tokens(title)) - NOT injective: two distinct candidates whose titles are token-order variants share one key, so a kept finding could be silently dropped or a deleted one returned.

**Severity:** MEDIUM

**Resolution:** Real catch, addressed by construction: identity is now the prompt-assigned candidate number n (VERIFY_PROMPT numbers candidates; the adjudicator pair-number discipline - real JSON int in range only, ghosts/duplicates dropped fail-closed). Titles left the join entirely. Landed in 42636710.

**Landing commit:** 42636710  
**Lesson:** A join key must be injective on the inputs it reconciles; normalized-title sets are not (token-order variants collide).

### EV-250-GROK47-T4-SOLC-PIN-PARSING (2026-10-21, Nexusmill)

**Layer:** adversary gate rounds gate_20261021-052200 (WARN, LOW x2) + gate_20261021-053143 (tier-1 BLOCK) on the GROK47 T4 _foundry_solc/select_hits add-ons

**Caught:** (1) unknown min_impact labels fell back to floor 0 - silently keeping only High-ranked hits; (2) _foundry_solc was section-blind (a [profile.ci] pin could win over [profile.default]); (3) TOML trailing comments after a header ([profile.ci] # x) defeated section detection entirely.

**Severity:** LOW x2 + MEDIUM

**Resolution:** All three addressed in the landing commit: unknown budget labels filter NOTHING; section-aware parsing accepts only root/[profile.default] pins; the header is parsed to the FIRST ] so trailing comments count. Pinned by tests (unknown-label membership, ci-vs-default, comment-header shapes). Landed in 1aa035db.

**Landing commit:** 1aa035db  
**Lesson:** Line-oriented TOML parsing needs section awareness AND comment tolerance; fail-closed defaults must be chosen for least surprise (unknown label = no filter, not max filter).

### EV-251-GROK47-T5-TABLE-SEPARATOR-CELLS (2026-10-21, Nexusmill)

**Layer:** adversary gate tier-1 BLOCK (gate_20261021-055752, deepseek-v4.1-flash-1017) on the GROK47 T5 honest_table separator row

**Caught:** The tier-generic separator row used a hand-counted multiplier (5 + 4 + 4 = 13 cells) against a 12-cell header/body - GitHub-flavored Markdown then renders the single consumer-facing artifact as literal text instead of a table. Shipped green because tests only asserted substrings.

**Severity:** MEDIUM

**Resolution:** Addressed by construction: the separator is derived from the header's own pipe count (agreement is structural, not counted), pinned by a cell-count test over header/separator/body. Landed in fb55646e.

**Landing commit:** fb55646e  
**Lesson:** Never hand-count structural pairs (header/separator cells) - derive one from the other; substring tests do not catch layout defects.

### EV-252-GROK47-T5-OWNER-TP-DOUBLE-CREDIT (2026-10-21, Nexusmill)

**Layer:** adversary gate tier-1 BLOCK (gate_20261021-060607, deepseek-v4.1-flash-1017) on the GROK47 T5 owner_tps bucketing

**Caught:** Claimed two different-tier findings with morphological-variant titles could both match one judged truth, double-crediting owner_tps against union matched. The premise is unreachable today: the matcher is one-to-one per truth (used_t) and title_key dedup means one title has one owner - at most ONE record exists per truth.

**Severity:** MEDIUM (premise unreachable; invariant risk was real if the matcher ever changes)

**Resolution:** Rebutted with the one-to-one proof AND made the invariant structural regardless: truth credit is GLOBAL across owners (a truth is credited to at most one owner, so sum(owner_tps) can never exceed matched), pinned by the exact morphological-variant test the reviewer proposed. Landed in fb55646e.

**Landing commit:** fb55646e  
**Lesson:** When a BLOCK's trigger is unreachable but the invariant it fears is load-bearing, make the invariant structural and pin it with the reviewer's own scenario.


### EV-254-G47R2-T1-GATE-ARC-ROUNDS-1-4 (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T1 data-layer commit - BLOCK x3 + WARN x1 (qwen3.8-omni-flash once, deepseek-v4.1-flash-1017 three times)

**Caught:** 12 findings, all real, all fixed RED-first in-session. R1: `start_after` skipped `r.name <= cursor` while `resume_after` names the JUST-FAILED repo - the documented resume dropped it forever (the 2026-10-16 F1 class one layer up); `paid-skipped` in the header was structurally 0 (read pre-collection). R2: the fixed cursor still skipped recorded-but-incomplete repos (tarball-only row with failed issues; deleted tarball); readonly connect bypassed schema identity; invalid-UTF-8 `config.json` raised through `corpus_probe`'s never-raise contract; report-less `fetch_issues` wrote no sidecar; the mismatch path leaked the sqlite handle blocking Windows delete-and-refetch. R3: the cursor still skipped repos whose latest issues REFRESH failed or whose dump file was deleted; limit sliced BEFORE the cursor filter so a capped resume processed zero new repos; the `sync_*` cursor helpers never committed - not durable across restart. R4 (WARN): readonly rejected pre-stamp corpora the write path upgrades in place (delete-advice on a losslessly-upgradable paid-channel corpus); `resume_after` pinned the failed repo so resumes re-fetched post-failure successes' issues.

**Severity:** MEDIUM arc (7 MEDIUM + 5 LOW over four rounds)

**Resolution:** Cursor skips only the FULLY recorded prefix (`_cursor_skip`), applied before the limit slice; `resume_after` names the LAST ATTEMPTED repo; paid-skipped moved to `pytest_report_collectionfinish`; readonly reads pre-stamp corpora like the write path does; `UnicodeDecodeError` caught; sidecar always written; every mismatch path closes the connection; each `sync_*` step commits. 14 named regression tests; suite 202 -> 250.

**Landing commit:** f0085bb4
**Lesson:** A resume cursor must key on FULL recordedness (row + artifact on disk + dump when in scope), never on name arithmetic or row existence alone - and each round catching the previous round's fix-gap is the multi-round arc doing its job, not a failure of it.

### EV-253-STRAT-DOCKET-STATUS-FIELD (2026-10-21, Nexusmill)

**Layer:** adversary gate tier-1 BLOCK (gate_20261021-102829, deepseek-v4.1-flash-1017@deepinfra/fp8) on the GROK47-STRAT docket commit

**Caught:** Six new docs/deferred_manifest.json entries (GROK47-STRAT-1..5 + NTH, the owner-accepted grok-4.7 architecture proposals) omitted the status field that 155/162 live sibling entries carry - a docket consumer reading or filtering on entry['status'] would skip or KeyError the accepted rows so they never enter the docket despite why_deferred saying they were accepted.

**Severity:** MEDIUM

**Resolution:** status=deferred added to all six rows via validated text surgery (json.load verified), manifest re-indexed, commit re-run clean.

**Landing commit:** 51c7e8cb
**Lesson:** A docket row the gate forced into remediation must carry the schema every consumer iterates - the covenant fields are not optional garnish.
### EV-255-G47R2-T2-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T2 acquisition+status commit 17267d1c - BLOCK x2 (round 1 via the tier-2 backstop after a tier-1 transport error)

**Caught:** 6 findings, all real, all fixed RED-first. R1: cmd_mirrors compared receipt dicts against the "error" string so the CLI always exited 0 (HIGH); db.sync_start's ON CONFLICT reset pages_done/next_page, wiping the persisted resume cursor the old inline SQL preserved (MEDIUM). R2: contract_gaps checked a misspelled join key (issues_item_finders vs issues_issue_finders) - a guaranteed false-clean from the re-check that exists to catch it; a successful run kept the previous run's error message beside status=ok; resolve_contest_root's "shallowest descendant" was lexicographic; the fingerprint guard could not fire on legacy upgraded cursors.

**Severity:** HIGH arc (1 HIGH + 5 MEDIUM/LOW over two rounds)

**Resolution:** All six fixed in-commit (status read from entry["status"], sync_start touches only liveness fields with reset_run the sole cursor resetter, join key corrected, sync_finish always writes message, depth sort, legacy-cursor refusal). Suite 250 -> 276.

**Author's initial reaction:** All accepted on read and re-traced against the bytes; the tier-2 backstop carried round 1 after the tier-1 transport error - the ladder failover working as designed.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/mirrors.py (cmd_mirrors)
- Nexusmill colibri-bounty/colibri_bounty/db.py (sync_start/sync_finish)
- Nexusmill colibri-bounty/colibri_bounty/github_corpora.py (contract_gaps, resolve_contest_root)
- Nexusmill commit 17267d1c (gate-round notes in the message)


### EV-256-G47R2-T4-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T4 replay+spend-integrity commit 41d4b04e - 5 rounds per the session record; the landed commit message documents round 1 (the remaining rounds' fixes landed with the same commit)

**Caught:** Round 1 (BLOCK, documented in the commit message): per-contest severity lines inside the GFM table body terminated the table - every later contest row rendered as literal text (the EV-251 class reintroduced); tier_state never read the status:failed meta run_replay_tiers itself writes (a failed tier rendered not-run, under both meta conventions); the channel partition bucketed a whole MIXED contest into llm (per-MATCH bucketing via methods["llm"] now). Later rounds fixed: stale dump mtime precedence masking a later failure; severity-slice precision mixing populations (scan_matched by scan severity); rescore ignoring failed meta; --max-cost overshoot silent (now disclosed + exit 3); a FAILED baseline row with 10 cells against an 11-cell header.

**Severity:** MEDIUM arc (~10 findings over five rounds)

**Resolution:** All fixed in-commit with structure/mixed-contest/precision tests; severity lines moved after the last table row, tier_state classifies failed and renders FAILED, channel buckets are per-MATCH with channel-share labels. Suite 297 -> 315.

**Author's initial reaction:** Accepted on read; the GFM table-termination catch is the second recurrence of the EV-251 class inside table-rendering code - the structure test now pins the two-contest shape.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/replay_runner.py (tier_state, rescore)
- Nexusmill colibri-bounty/colibri_bounty/s5.py (severity lines, channel buckets)
- Nexusmill colibri-bounty/colibri_bounty/cli.py (--max-cost disclosure, exit 3)
- Nexusmill commit 41d4b04e (gate-round notes in the message)


### EV-257-G47R2-T5A-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T5a foundry/solc pinning commit e0440167 - BLOCK x2 + WARN x2 (four rounds)

**Caught:** 9 findings, all real, all fixed. R1: _pragma_window's caret bumped the MAJOR for 0.x pragmas (^0.7.6 read <1.0.0 so 0.8.19 "fit" and solc rejected the file - Solidity 0.x carets bump the MINOR); a bare pragma was treated as a caret span instead of an exact pin; the vendor-skip test imported names from another module so a swallowed NameError made it pass vacuously. R2: --remappings is not a slither flag (the option is --solc-remaps and takes remapping TEXT); ^0.0.x carets must bump the PATCH (full npm caret ladder now). R3 (WARN): docstring claimed a caret window for bare pragmas; skip-path comments claimed deterministic skip where solc=None means autodetect/fail-soft. R4 (WARN): foundry_installed extend sat OUTSIDE the prepare guard (truthy non-iterable would abort the scan); extra_skip matched lowercased parts verbatim while a bare string split into characters.

**Severity:** MEDIUM arc (3 MEDIUM + 6 LOW over four rounds)

**Resolution:** All fixed RED-first in-commit; the caret ladder is pinned for 0.0.x/0.x/1.x and bare pragmas exact-pin. Suite 315 -> 327.

**Author's initial reaction:** Accepted on read; the vacuous-test catch (NameError swallowed into a pass) is its own lesson - cross-module test imports can silently disable the gate the test exists to be.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/p2_static.py (_pragma_window, default_runner, extra_skip)
- Nexusmill colibri-bounty/colibri_bounty/p2_scanner.py (foundry_installed guard)
- Nexusmill commit e0440167 (gate-round notes in the message)


### EV-258-G47R2-T5B-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T5b PoC/inv execution commit 3b301847 - BLOCK x4

**Caught:** 12 findings, all real, all fixed RED-first. R1: rc!=0 with zero parsed counts and no recognized phrase read "invariants-held" - a false success; the harness marker stamped only the FIRST revert literal (an unmarked assertTrue body could never CONFIRM, a guard revert monopolized the stamp); the Suite-result regex made "; N skipped" required, regressing the semicolon-less shape into a comma fallback that dropped the failed count. R2: all-SKIPPED matched invariants fell through to invariants-held; poc_source_gaps substring membership made testPoc1 "found" inside testPoc10, wasting the 600s forge budget. R3: auto-stamping every string literal turned guard reverts and data strings into bogus CONFIRMEDs (wrap-only + refuse unmarked now - which strings are assertion messages is not statically knowable); the match trio did not follow a per-contest contract; exception path lacked the candidates key; contract= param unusable with the module runner; phrase checks misclassified failing test-authored text; valid {} labeled compile_or_non_json. R4: POC-1 is a strict PREFIX of POC-10 - the substring guard accepted 10's marker for 1 and adjudication would CONFIRM 1 on 10's evidence (money-safety: a false grounded candidate; marker IDENTITY via not-followed-by-digit, pinned by the cross-collision fixture).

**Severity:** MEDIUM arc (3 MEDIUM + 9 LOW over four rounds)

**Resolution:** All fixed in-commit; dispositions come from parsed failures first (phrases only for zero-parse runs), the marker is caller-owned identity, and adjudication matches marker identity. Suite 327 -> 338.

**Author's initial reaction:** Accepted on read; the R4 prefix collision is the strongest row of the arc - a false CONFIRM would have grounded a candidate on another candidate's evidence, exactly the money-safety failure the disposition layer exists to prevent.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/p2_poc.py (render_poc_harness, adjudicate_poc, poc_source_gaps)
- Nexusmill colibri-bounty/colibri_bounty/p2_inv.py (run_forge_tests dispositions)
- Nexusmill commit 3b301847 (gate-round notes in the message)


### EV-259-G47R2-T5C-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T5c unit-hub links commit 2d26d1d6 - BLOCK x1

**Caught:** 4 findings (1 MEDIUM + 3 LOW), all fixed RED-first: the suffix FALLBACK broke on a per-file first-match break that locked the match at k=1 - pkg/lib/Math.sol lost to pkg/a/Math.sol for "../lib/Math.sol", splitting exactly the integration the module exists to keep in-unit (each file's LONGEST suffix now); components_split_by_budget counted files not components; the edge position field was a char offset where a LINE number is documented; cluster_files' preserve_hub seeding mis-seeded budget-cut bins (gate_20261021-180140 FINDING 4).

**Severity:** MEDIUM arc (single round)

**Resolution:** All fixed in-commit with the longest-suffix pinned by the pkg/lib collision fixture. Suite 338 -> 347.

**Author's initial reaction:** Accepted on read - the k=1 lock was a first-match break masquerading as a tiebreak policy.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/p2_units.py (suffix resolution, components_split_by_budget, edge lines)
- Nexusmill commit 2d26d1d6 (gate-round notes in the message)


### EV-260-G47R2-T6-GATE-ARC (2026-10-21, Nexusmill)

**Layer:** adversary gate arc on the G47R2 T6 paid-channels/priors/matcher commit ddf52a2d - BLOCK x4 + WARN x1 + one malformed review retried to CLEAR (six rounds, deepseek-v4.1-flash-1017@deepinfra/fp8 throughout)

**Caught:** 15 findings, all real, all fixed. R1: the new P2X unreadable-unit branch referenced an undefined name (unit_name0) - a NameError killed the whole paid scan after billing (MEDIUM); the replay-cache hit path counted the replay as a call and re-folded the PREVIOUS real call's cost (double billing in attribution); verify_unit booked a full model reject as a join-drop; the conditions stamp stored prompt_ids as a set (usage serializes verbatim - TypeError at reporting time). R2: type-unchecked model rows - a null detail reached the attribution substring test and 'stem in None' aborted the scan (MEDIUM); the verify ledger did not balance on subset echoes; budget_headroom omitted the input pre-estimate chat applies; an errored unit landed in no manifest bucket. R3: the BudgetExceeded branch REPLACED units_remaining, discarding units the new error-append had added (MEDIUM - extend, never assign); estimate dropped a whole unit on one unreadable member while scan reviews on any readable member. R4 (WARN): disposition-mask reuse crash; registry keywords not lowercased at install (mixed-case scores zero); classify tie-break silently alphabetical instead of curated order; estimate compared raw chars against the assembled-source truncation. R5: the r4 mask resize preserved a prior call's prefix - stale model_yes on unmeasured slots (MEDIUM; the mask resets every call, like the verdicts vector).

**Severity:** MEDIUM arc (5 MEDIUM + 10 LOW over five substantive rounds)

**Resolution:** All fifteen fixed RED-first in-commit with verdict-named gate tests; the reviewer explicitly verified each prior round's fixes in the following round (cache no-double-bill, n-join fail-closed, type normalization, twin/capped/greedy dedupe, band-guard inversion cleared three times as an exact complement). Suite 347 -> 389.

**Author's initial reaction:** Every finding accepted on read; three rounds caught defects IN THE PRIOR ROUND'S FIX (r3's replace-vs-append against r2's append; r5's prefix-preserving reset against r4's resize; r2's type hazard riding the r1-authored branch) - the multi-round arc earning its cost, and the exact reason findings are fixed one hypothesis at a time.

**Refs:**
- Nexusmill/.adversary/reviews/gate_20261021-191136.md
- Nexusmill/.adversary/reviews/gate_20261021-194035.md
- Nexusmill colibri-bounty/colibri_bounty/p2_scanner.py (unit ledger, estimate, type normalization)
- Nexusmill colibri-bounty/colibri_bounty/match_llm.py (replay cache, pair_disposition)
- Nexusmill colibri-bounty/colibri_bounty/p2_llm.py (verify_join ledger, conditions, budget_headroom)
- Nexusmill colibri-bounty/colibri_bounty/priors.py (keyword install, tie-break)
- Nexusmill commit ddf52a2d (gate-round notes in the message)


### EV-261-AUDIT-LANE-20261019-ADJUDICATION (2026-10-21, Nexusmill)

**Layer:** sampled tier-1 batch audit (audit-drain lane) BLOCK on LANDED P2.1-T3 foundry wiring (tree 771ad9d9, queued 2026-10-19) - surfaced as the standing commit-time WARNING during the G47R2 T6 arc and adjudicated on current bytes at T7 close-out

**Caught:** 3 LOW findings against the landed foundry wiring: _remapping_pins' re.search took only the first remapping per line (second dep never installed, forge build dies); default_runner forces the foundry framework whenever a foundry.toml ancestor exists, so a missing forge binary skips every file in that project (the failure mode a removed comment described); SKIP_DIRS gained "lib" globally, excluding any contest source living under a lib/ component from both static and LLM review.

**Severity:** LOW arc (advisory WARNING; sampled audit of landed code, not a commit refusal)

**Resolution:** Adjudicated verified-stale/intended on CURRENT bytes, no re-fix (G35): finding 1 was already remediated under EV-237 (the parser is re.finditer with the docstring 'ALL entries per line - a one-line remappings array must install every dep' and the EV-237 F1 comment naming the exact defect); finding 2's silent-skip harm is addressed by the T5b/T4 disposition layer (named skip_reasons + skip_sample, and files_dep_incomplete excludes unresolved-dep roots from the clean-zero denominator), bounded by the P2.1-T3 premise that forge is installed on this machine; finding 3 is intended by design - the in-code comment documents foundry deps under lib/ as 'dependencies, never scan units', and the audit itself noted the test asserts intent.

**Author's initial reaction:** The lane worked as designed: the sampled audit flagged landed code, the WARNING carried it to the next commit, and the T7 adjudication closed it with per-finding current-bytes evidence instead of a reflexive re-fix.

**Refs:**
- Nexusmill .adversary/audit_findings.jsonl (row 20261019-050724)
- Nexusmill colibri-bounty/colibri_bounty/p2_static.py (_remapping_pins, default_runner, SKIP_DIRS)
- Nexusmill colibri-bounty/colibri_bounty/p2_scanner.py (skip_reasons/files_dep_incomplete disposition)

### EV-262-G47R2-PHASEB-W6-GATE-ARC (2026-10-22, Nexusmill)

**Layer:** adversary gate arc on the Phase B W6 blinded-S3-protocol commit 40af8e43 - BLOCK x1

**Caught:** 2 findings, both fixed RED-first in-commit. MEDIUM - the sealed key was co-located with the trees INSIDE the pool root, so the module's 'the blinding is STRUCTURAL, not procedural' claim was false at the first review: a fresh session operating in the pool directory could read key.json directly. Fixed: key_path() puts the sealed key at a SIBLING file (<pool>.key.json); the pool directory holds ONLY trees (pinned by a pool-listing assertion); the real E:/ pool key relocated. LOW - an unmeasured control arm (a pristine id missing from the dumps) read as clean while matched mutants scored detected - the false-positive arm silently unmeasured. Fixed: controls_measured gates every detected flag (voided + control_arm 'unmeasured' + score_valid False, per-tree match evidence preserved); gate test test_unmeasured_control_arm_voids_the_score.

**Severity:** MEDIUM arc (1 MEDIUM + 1 LOW, single round)

**Resolution:** Both fixed in-commit; suite 397 -> 398 inside the 391 -> 398 tranche (the tranche message also corrects tranche 1's suite count to 391).

**Author's initial reaction:** Accepted on read; the key-co-location catch demolished the module's own docstring claim before it ever landed - and the audit lane (EV-263) then found the claimed guarantee was still false on a different axis after the fix.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/w6.py (key_path, build_pool)
- Nexusmill colibri-bounty/tests/test_w6.py
- Nexusmill commit 40af8e43 (gate-round notes in the message)

### EV-263-G47R2-W6-AUDIT-LANE-ARC-ADJUDICATION (2026-10-22, Nexusmill)

**Layer:** sampled tier-1 batch audit (audit-drain lane) - TWO BLOCK rows against the landed W6 protocol: 20261022-001039 (tree a991631876, artifact gate_20261022-000157.md) on the W6 tranche's bytes and 20261022-010425 (tree 89031e881d, artifact gate_20261022-005558.md) on the marker-fix commit 2f5cc66c; both adjudicated on current bytes at Phase C close-out

**Caught:** Row 1 carried the pre-fix attempt's findings (key co-location, unmeasured control arm - already caught and fixed by the commit gate's own r1, EV-262) PLUS one real residual the commit gate missed: every pristine tree was a byte-identical copy of the source, so hashing the pool directory revealed exactly the n_pristine-member identical group - the control arm - defeating the blinding through tree CONTENTS regardless of the opaque ids. Remediated by 2f5cc66c (per-tree '.w6-tree-id' marker + a pairwise-distinctness content-hash test; the real E:/bounty-corpus/w6_blind_v1 pool trees marked in place, sealed key untouched). Row 2 audited the marker commit itself and found the fix INEFFECTIVE: the marker adds no entropy the auditor does not already have (the id is the directory name), and the pristine trees' subtrees remain byte-identical - hashing each tree's contents EXCLUDING the marker (or simply diffing tree pairs: the pristine pair is the only pair whose entire diff is the marker file) still identifies the control arm; the new test verifies the symptom (whole-tree hash uniqueness), not the property (arm indistinguishability).

**Severity:** MEDIUM (protocol-validity: the false-positive arm of the synthetic scorecard is de-anonymizable by an auditor who hashes or diffs; no money path)

**Resolution:** Row 1's pre-fix findings verified fixed in-commit (key_path sibling + pool-listing pin are in the landed bytes); the identical-pristines residual remediated by 2f5cc66c. Row 2's finding adjudicated CONFIRMED on CURRENT bytes (build_pool's pristine loop is copytree + marker and nothing else, w6.py:135-142): the structural-blinding claim does not hold against a subtree/minus-marker hash or a pairwise diff. STATUS OPEN, escalated to the owner BEFORE the W6 cold audit - options on record: (a) single pristine control per pool (no identical pair exists), (b) distinct pristine sources per pool, (c) proceed on the sealed v1 pool with the residual disclosed in the protocol and the auditor barred from content-hashing/diffing pool trees. With this row all three standing audit-lane BLOCKs (20261019 = EV-261, 20261022-001039, 20261022-010425) are adjudicated; amended below the same day after the owner ruled 'we harden first'.

**Amended (2026-10-22, later the same day - owner ruling 'we harden first'):** hardened in Nexusmill 52fabfa5 (first-round gate CLEAR) - EXACTLY ONE pristine control is the pool contract (n_pristine != 1 refuses up front, nothing on disk), the marker is bookkeeping, the minus-marker pairwise-distinctness property is pinned by test, and the structurally-uncloseable residual (cross-tree diff-degree hubs on the single unmutated tree) is DISCLOSED in the module docstring + bias_disclosure() with the protocol bar on cross-tree hashing/diffing. RED-first gates; suite 438/1. Pool rebuilt as E:/bounty-corpus/w6_blind_v2 (seed 20261022); v1 + key deleted; the cold audit moves to the NEXT fresh session (the hardening session is the v2 injector). Remediation manifest row w6_blinding_control_arm_2026_10_22 in the same commit. CLOSED (hardened + residual disclosed). Note: the drain row's artifact field points at the COMMIT GATE's CLEAR (gate_20261022-005558.md) - the drain's BLOCK text survives only in the row's truncated text_head; artifact-path defect flagged to the gate's owner.


**Author's initial reaction:** Accepted on read; the second row is the audit lane catching what the commit gate had just cleared, and the third link in a chain (gate: key co-location -> lane: identical pristines -> marker fix -> lane: marker ineffective) where each fix restored the CLAIMED guarantee only against the exact probe that caught it. The session-state guess that the third standing BLOCK was a strat tree was wrong - it was this row.

**Refs:**
- Nexusmill .adversary/audit_findings.jsonl (rows 20261022-001039, 20261022-010425)
- Nexusmill .adversary/reviews/gate_20261022-000157.md
- Nexusmill .adversary/reviews/gate_20261022-005558.md
- Nexusmill colibri-bounty/colibri_bounty/w6.py (build_pool pristine loop, key_path)
- Nexusmill commits 40af8e43 + 2f5cc66c

### EV-264-G47R2-PHASEB-S5-DOCSTRING-WARN-CLOSURE (2026-10-22, Nexusmill)

**Layer:** audit-lane WARN 20261021-002638 (artifact gate_20261021-001740.md) on the inv-tier wiring tree c3419122 - the s5.py module docstring still enumerated three dedup tiers after TIER_PRIORITY gained 'inv'; remediated in the Phase B tranche-1 commit 4e150da6 and docketed at close-out

**Caught:** LOW, documentation-contract: the priority order a maintainer reads from the docstring omitted the inv tier, so its last-place dedup participation was undiscoverable from the documented contract.

**Severity:** LOW (advisory WARN on landed code)

**Resolution:** Closed in 4e150da6: the docstring enumerates all four tiers (agent > t5 > poc > inv) AND a drift-guard test (test_docstring_names_every_priority_tier) now fails whenever TIER_PRIORITY grows without the prose following - the WARN class made structurally unrepeatable rather than text-patched.

**Author's initial reaction:** Accepted; the fix landed inside Phase B tranche 1 (the queue item closed there) but the catch itself had no docket row - added now to keep the every-catch-gets-a-row covenant.

**Refs:**
- Nexusmill .adversary/audit_findings.jsonl (row 20261021-002638)
- Nexusmill .adversary/reviews/gate_20261021-001740.md
- Nexusmill colibri-bounty/colibri_bounty/s5.py (module docstring, TIER_PRIORITY)
- Nexusmill commit 4e150da6

### EV-265-G47R2-STRAT5-GATE-ARC (2026-10-22, Nexusmill)

**Layer:** adversary gate arc on the STRAT-5 verify-deletion shadow commit f0f8fbfa - BLOCK x1

**Caught:** 2 findings, both fixed. MEDIUM - the raw-candidate stash stored the model title UNNORMALIZED, re-opening the T6 r2 crash class at the shadow matcher, OUTSIDE every fail-soft handler, after billing, meta unwritten = total run loss. Fixed at BOTH layers: the stash coerces like the kept-loop AND _score_and_dump coerces at the consumption point (last_stats is scanner-authored data); gate test test_null_title_raw_candidate_cannot_kill_the_scoring (RED: crashed). LOW - deleted_matched_truths counted BudgetExceeded/API-errored units as verify-deletions, corrupting the future exemption-gate decision; fixed: the stash happens only AFTER verify succeeds (errored units unmeasured, not deleted) and the shadow carries budget_stopped/llm_errors health flags; gate test test_errored_unit_is_unmeasured_not_deleted. (A duplicated verify block from the first fix edit was caught by the suite and removed.)

**Severity:** MEDIUM arc (1 MEDIUM + 1 LOW, single round)

**Resolution:** Fixed in-commit; suite 398 -> 403 inside the tranche. The EXEMPTION half stays deferred per the row: gated on STRAT-1 core-flow candidates and on these shadow numbers accumulating across replays.

**Author's initial reaction:** Accepted on read; the untyped-boundary defect at a scanner-authored-data consumption point is the G47 class again - the third recurrence the gate has caught at exactly this seam.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/p2_scanner.py (shadow_raw_candidates stash)
- Nexusmill colibri-bounty/colibri_bounty/replay_runner.py (_score_and_dump)
- Nexusmill colibri-bounty/tests/test_strat5.py
- Nexusmill commit f0f8fbfa (gate-round notes in the message)

### EV-266-G47R2-STRAT2-GATE-ARC (2026-10-22, Nexusmill)

**Layer:** adversary gate arc on the STRAT-2 known-issues pre-check commit 8d439f85 - four rounds (BLOCK x3 documented in the commit message: rounds 1, 3, 4; round 2 the in-round test repair)

**Caught:** Round 1 (2 findings): MEDIUM - match_known ran on RAW review output upstream of every coercion, so a numeric/null title crashed the paid scan after billing (the T6 r2 class, third recurrence; the gate now coerces at its own boundary; gate test test_gate_survives_untyped_review_rows, RED: AttributeError). LOW - P2 counted the known-issue drop BEFORE verify but candidates_raw only after, so an API-errored verify left dropped > raw (P2X disagreed); candidates_raw now increments right after review, before the gate, in BOTH twins (test_drops_never_exceed_raw_on_verify_error pins the invariant on the error path). Round 3 (3 findings): MEDIUM - the harvest else-branch took the head of ANY doc wholesale, so ordinary protocol prose could swallow a fully-covered candidate title out of the default-ON paid verify set (silent recall loss, counter-only record); scoped sections only for every doc now, whole-file harvest reserved for KNOWN_ISSUES-named files, and every drop leaves a per-candidate audit record (known_issue_dropped_titles). LOW - flag_truth_hits lacked the r1 coercion (the guardrail could crash on untyped titles). LOW - the manifest resolution was dishonest (403->409 with 8 tests; corrected to the honest 403->412). Round 4 (1 finding): the wholesale branch was guarded by 'not _SECTION_RE', so a HEADED KNOWN_ISSUES.md fell into scoped extraction where its issue sub-headings match nothing - the text was silently dropped and the layer no-opped on the most natural file layout; KNOWN_ISSUES* files are now wholesale unconditionally, with the headed layout gate-tested.

**Severity:** MEDIUM arc (3 MEDIUM + 3 LOW over four rounds)

**Resolution:** All fixed in-commit. Suite-count correction for the record: the commit message's round-4 note says 'Suite 413' - the honest final is 412 (the r4 gate test extended an existing function, so no net new test); the session-state correction is applied here.

**Author's initial reaction:** Accepted on read; round 4 is the arc's lesson - the round-3 fix for over-broad harvest introduced its own silent no-op on the headed layout, found only because the gate re-read the bytes with the new guard in mind.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/known_issues.py (harvest_known_text, match_known, flag_truth_hits)
- Nexusmill colibri-bounty/colibri_bounty/p2_scanner.py (the gate between review and verify)
- Nexusmill colibri-bounty/tests/test_strat2.py
- Nexusmill commit 8d439f85 (gate-round notes in the message)

### EV-267-G47R2-STRAT3-GATE-ARC (2026-10-22, Nexusmill)

**Layer:** adversary gate arc on the STRAT-3 corroboration/exec/locus commit 2807a6bd - BLOCK x1

**Caught:** 3 findings, all fixed. MEDIUM - count_duplicate_claims_v2 checked only folded/mechanism while v2 now scores through locus too: the double-report metric the T3 row created to see 'the channels the funnel actually scores with' was BLIND to the new channel (locus_accepts joins the check; gate test test_dup_claims_v2_sees_the_locus_channel). LOW - the locus name match was a raw substring ('Token' inside 'tokenomics', 'Core' inside 'score') - now a word-boundary regex (test_locus_naming_requires_a_word_boundary). LOW - max_pairs capped the band BEFORE the exec/paid split, so free exec pairs (and sub-band exec pairs exec then refuses) consumed paid-budget slots - the split now precedes the cap, which applies to the PAID band only; band_capped counts paid-band overflow.

**Severity:** MEDIUM arc (1 MEDIUM + 2 LOW, single round)

**Resolution:** Fixed in-commit; suite 412 -> 416 inside the tranche.

**Author's initial reaction:** Accepted on read; the blind-metric catch is the meta-lesson - every new scoring channel must be joined into the metrics that exist to observe the channels, or the anti-blending guard itself goes blind.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/match.py (_channel_scores, match_findings_v2/v3, count_duplicate_claims_v2)
- Nexusmill colibri-bounty/colibri_bounty/s5.py (union_findings corroboration pooling)
- Nexusmill colibri-bounty/tests/test_strat3.py
- Nexusmill commit 2807a6bd (gate-round notes in the message)

### EV-268-G47R2-STRAT4-GATE-ARC (2026-10-22, Nexusmill)

**Layer:** adversary gate arc on the STRAT-4 live finalist path commit 1b0eabee - EIGHTEEN rounds (BLOCK x16 + WARN x2 per the commit message's own round notes), the deepest arc in the docket

**Caught:** ~35 findings, every one real, all fixed in-commit; they cluster into six classes. (1) CLI/parse: argparse nargs handed TIER=DUMP strings but cmd_live called .items() on the raw list (AttributeError on the exact documented CLI form); --tiers was not repeatable (last-flag-wins silently dropped a paid tier dump - caught TWICE, the r14 action=append fix had not actually landed and r15 re-caught it); duplicate tier keys silently overwrote a dump. (2) MONEY-SAFETY on the $100 program ceiling: a $0 'reservation' committed nothing (two $60 passes both budgeted); check+record non-atomic (two concurrent reservations both passed a $0 ledger); record() ran UNLOCKED (lost updates understated spend); record() had no stale-lock recovery (a killed process left fail-open accounting); the chat headroom check was READ-ONLY (two concurrent chats near the ceiling both spent); the reserve-then-amend flow double-billed against the live entry's own reservation; negative/NaN estimates bypassed the ceiling; an UNPRICED frontier client stayed callable (now fail-closed: price_out_usd_per_m must be pinned or chat refuses); final r18 shape - chat gates through the ATOMIC reserve (per-call hold), records the actual post-call, releases the hold clamped at what the same label reserved; the ceiling counts ACTUAL spend only and consumption is atomic. (3) LOCK DISCIPLINE: the lock derived by with_suffix('.lock') collided with a --ledger ending in .lock (the stale path renamed THE LEDGER ITSELF away and silently reset the ceiling); stale-lock reaping was TOCTOU three times over (unlink, rename, and os.replace each able to hit a FRESH holder's lock) - final shape: pid+time-token locks, re-read ownership verification, PID-UNIQUE stale names, release only when still ours. (4) LEDGER FILE RACES: non-atomic JSON IO (torn reads), init racing a recorded row, a $0-reservation write ordering that stranded on failed writes - write-temp-then-atomic-replace, O_EXCL creation, bounded retries, packet-serialized-before-reserve. (5) OUTPUT HONESTY: a FALSE $0.0 spend claim with no producer (n/a without a producer; one unknown usd poisons a mixed sum); tier-evidence fallthrough scoring t5 Highs at 1.5 instead of 3.0 (the tier names now ride the evidence table); a stringified severity '['High']' scoring silent 0.0; docstrings overclaiming (reserves vs checks) rewritten to what the code does; the cost expression dividing a known-subset sum by the FULL matched-High count while rendering spend n/a. (6) UNTYPED TIER-DUMP FIELDS crashing the packet build TWICE (r9: detail/severity/title/path; r11: corroboration left unvalidated) - the loader coerces what the packet reads (the G47 untyped-boundary class, twice more).

**Severity:** MEDIUM-HIGH arc (~35 findings over eighteen rounds; the money-safety class dominates)

**Resolution:** All fixed in-commit with verdict-named gate tests through r18. SpendLedger is now atomic check/record/reserve/release under a pid-verified sibling .reserve.lock (never with_suffix), program-wide default ledger at the corpus root (COLIBRI_PROGRAM_LEDGER overridable), JSON IO atomic; FrontierClient rides its own budget namespace outside max_calls and REFUSES all wire calls unpriced; the live entry CHECKS headroom (the runbook's actual spend is the only charge - the reservation class killed entirely). Suite 419 -> 437.

**Author's initial reaction:** Accepted throughout, zero rebuttals; rounds 9-18 repeatedly caught defects in the PRIOR ROUND'S OWN FIX (r11 completing r9's coercion; r12/r13 closing the estimate/amendment hole r9's own test masked; r15 finding r14's append fix never landed) - the longest fix-begets-fix chain in the docket, and the reason the row's manifest resolution names all eighteen rounds.

**Refs:**
- Nexusmill colibri-bounty/colibri_bounty/portfolio.py (rank_finalists, SpendLedger, FrontierClient)
- Nexusmill colibri-bounty/colibri_bounty/s5.py (matched_high, weighted_recall, honest_rollup)
- Nexusmill colibri-bounty/colibri_bounty/live.py (cmd_live)
- Nexusmill colibri-bounty/tests/test_strat4.py
- Nexusmill commit 1b0eabee (round-by-round notes in the message)

### EV-269-GATE-AUDIT-ROW-ARTIFACT-DEFECT (2026-10-22, Tools)

**Layer:** found during the w6 EV-263 adjudication (a defect IN the gate's own machinery, not a commit refusal): the audit-drain's audit_findings.jsonl row writer named the COMMIT GATE's review as its 'artifact' (meta.get('artifact') copied from the queue entry) and never persisted the drain's own review beyond the 2000-char text_head - when the drain CONTRADICTS a clearance (the 20261022-010425 w6-marker BLOCK vs the commit gate's CLEAR), the row points auditors at the wrong review and the real evidence is truncated. Owner order after the note: 'fixing the gate always is paramount'

**Caught:** (1) MEDIUM, evidence integrity: every drain verdict row carried a pointer to a review it did not produce; the drain's own full text (the actual evidence for BLOCK/WARN verdicts that gate shipping) existed only as text_head. Historical full texts are unrecoverable - recorded, not fabricated. (2) The fix run exposed a stale battery dating to the 2026-10-20 owner repin to flash-1017: test_tier2_chain_is_flash_high_plus_qwen_fallback still expected the retired baidu slug; FleetLadderParityTests::test_gate_ladder_parity_with_default_chain was red (the gate moved, the fleet mirror did not); fleet_selftest's fixture catalog and fleet-gate-ladder-order were green BEFORE the mirror fix only because both sides were stale together.

**Severity:** MEDIUM (post-commit audit-lane evidence integrity; verdicts were never wrong - their pointer and persistence were)

**Resolution:** Tools 6d75be7 (first-round CLEAR, notarized, runtime enforcement re-installed from the reviewed source): cmd_audit_drain now writes the drain's OWN full review to .adversary/reviews/audit_<queued>.md (audit_-prefix can never collide with gate_* artifacts) BEFORE the row lands; the row's 'artifact' names that file and the commit-gate review rides a new 'gate_artifact' field as provenance only. Consumers verified safe (the warning counter counts outcomes; the push guard matches tree/files/when - nothing reads row['artifact']). RED-first: test_drain_row_artifact_is_the_drains_own_review failed on pre-fix bytes. Battery repinned green: test_ladder_20261012.py 16/16 (incl. the new gate test), test_batch_review.py 19+13 subtests, fleet_selftest 21/21 PASS.

**Author's initial reaction:** Accepted on read; the defect sat invisible because drain rows usually AGREE with the commit gate, so the wrong pointer surfaces exactly when it matters most - a contradiction. The sister lesson: two pin batteries had been red-or-hollow since the 2026-10-20 repin on files nobody ran; the gate's own battery is part of the gate.

**Refs:**
- Tools commit 6d75be7 (adversary-gate/adversary_gate.py cmd_audit_drain row writer; test_ladder_20261012.py; autoland/fleet_config.py GATE_LADDER; autoland/fleet_selftest.py)
- Nexusmill .adversary/audit_findings.jsonl (row 20261022-010425 - the row whose artifact field held the commit gate's CLEAR)
- Nexusmill .adversary/reviews/gate_20261022-005558.md (the CLEAR the row mis-cited)
- colibri-code-review docket EV-263 (the adjudication that surfaced the discrepancy)
## 2026-10-22 Crucible T0: four inherited port defects caught on the copy (EV-270)

**Layer:** gate-review BLOCK (tier 2, artifact gate_20261022-144454) on the Crucible founding tranche 3 (the ported llm/match_llm cores).

**Caught:** four defects ALL inherited from upstream colibri-bounty code the faithful port copied verbatim - cache-hit chunks re-fold stale spend rows and inflate usd/token stats (~Nx over-report on cache-heavy reruns); a 429 retry posted one billed wire attempt beyond max_calls; budget_headroom().next_chat_raises omitted the input cap; duplicate pair rows left the verdict vector and the disposition mask in disagreement.

**Severity:** MEDIUM (spend-reporting integrity + absolute-budget breach on the dispatch core every future paid Crucible tier rides; unreachable at T0 - tiers are stubs - but the T2 foundation).

**Author's initial reaction:** Accepted on read, no rebuttal - and the irony is the row: the faithful-port discipline imported upstream's silent defects, and the gate caught on the COPY what had shipped in the ORIGINAL. The upstream funnel still carries all four.

**Resolution:** all four fixed RED-first in Crucible ca18262 (contract tests, suite 17->21, RED run on record); remediation manifest rows; upstream flagged in Crucible docs/REFERENCE_FINDINGS.md for the funnel lane.

**Refs:**
- Crucible .adversary/reviews/gate_20261022-144454.md (BLOCK) + gate_20261022-150940.md (CLEAR)
- Crucible ca18262, tests/test_smoke.py, docs/remediation_manifest.json, docs/REFERENCE_FINDINGS.md
- Upstream Nexusmill colibri-bounty match_llm.py + p2_llm.py @ ed30d181 (all four present)

## 2026-10-22 Crucible T0: snapshot findings rebutted as fix-upstream, re-verified CLEAR (EV-271)

**Layer:** gate-review BLOCK (tier 2, artifact gate_20261022-142709) on the founding snapshot tranche (verbatim 28-module funnel copy).

**Caught:** three LOW findings against snapshot bytes - truth.py tokenless-title collapse (recall denominator hole), truth.py non-UTF-8 judging dump crashes replay instead of the disclosed skip, portfolio.py FrontierClient dead _pinned condition makes the documented bounded config unusable.

**Severity:** LOW (upstream-live-code defects surfaced through a never-imported reference tree).

**Author's initial reaction:** Rebutted on WHERE the fix belongs, not severity - the snapshot is a byte-frozen provenance anchor (fingerprint pinned); patching it destroys the port diff-anchor. Fixes belong upstream or at port time.

**Resolution:** rebuttal re-verified against the bytes -> CLEAR (gate_20261022-143415); snapshot landed unmodified (9ea934c); findings discharged to Crucible docs/REFERENCE_FINDINGS.md with port-phase dispositions. All three remain OPEN upstream.

**Refs:**
- Crucible .adversary/reviews/gate_20261022-142709.md (BLOCK) + gate_20261022-143415.md (CLEAR)
- Crucible 9ea934c + docs/REFERENCE_FINDINGS.md
- Upstream Nexusmill colibri-bounty truth.py + portfolio.py @ ed30d181 (OPEN)

## 2026-10-22 Crucible T1 oracle: two BLOCK arcs + WARN-cleared, corpus +141 rows from one catch (EV-272)

**Layer:** gate-review BLOCK x2 (gate_20261022-162448, gate_20261022-164037) then WARN-cleared (gate_20261022-165231) on the T1 oracle tranche.

**Caught:** loader scalar-field crash class; PERF_RE inflection recall gap; head/log race; binary anchor drop (arc 1) — then a tok/s regex that FABRICATED per-second claims from per-sequence counts and an empty-repo crash (arc 2).

**Severity:** MEDIUM (oracle integrity — fabricated evidence class + a silent 141-row corpus shrink).

**Author's initial reaction:** accepted on read, no rebuttals; 5 of 6 RED-proven before fixing.

**Resolution:** all fixed RED-first in Crucible 0407f95; the corpus re-mined after each arc — the recall fix alone took it 312→453 rows (A 73→94), a measured gate earning. Residual LOW (binary diff_stat '+0 -0') owed next tranche; the landed commit message's '312 rows' is stale round-1 text — the committed corpus/baseline (453) is authoritative.

**Refs:**
- Crucible .adversary/reviews/gate_20261022-162448.md / -164037.md / -165231.md
- Crucible 0407f95, docs/ORACLE_BASELINE.md, tests/test_oracle.py

### EV-273-GATE-RECURRENCE-SCREEN-ARC (2026-10-22, Tools)

**Layer:** owner order 2026-10-22 ('this drift will reoccur... I want this scenario screened... an abstracted version... automatic and enforced... a centralized container that all armed repos can access and are forced to scan themselves against by structural design. I dont want any more lessons gone unlearned anymore'): the RECURRENCE SCREEN - a centralized container of ABSTRACTED recurrence lessons (RL-0001 coupled-duplicate drift, RL-0002 guarantee claim without a machine-held test, RL-0003 coordinated rotation stragglers) with machine detectors, enforced at EVERY commit in EVERY armed repo (cmd_check runs it first, unconditionally, against the repo's own recurrence_screen.json bindings, reading the INDEX - the state the commit would land). Eight review rounds on the landing itself; LIVE PROOF after activation: a plain git commit in a temp repo with a drifted binding REFUSED through the machine-wide hook (generation 7f7d992)

**Caught:** R1: arm_repo str/str TypeError aborting every arming; the screen reading the WORKING TREE (partial staging could split a coupled pair past the screen - the exact RL-0003 bypass - and WIP edits refused unrelated commits); malformed bindings escaping into a silent engine-failure degrade. R2: the raw git child dropping _run_git's hardenings (a local git replace could substitute the screened bytes; no timeout; inherited stdin); any git failure reading as 'nothing bound' (silent pass); the arm-repo docstring contradicting its caller. R3: separate catalog files can NEVER reach the installed generation (the active generation builds the next from its own catalog); the override bypass neither consumed nor recorded the one-shot; a fresh repo's missing-manifest message misclassified as engine failure. R4 (no review dispatched): folding into adversary_gate.py pushed that CERTIFIED_CATALOG file over MAX_FILE_BYTES and the runtime-catalog coupling refused outright. R5: guarantee bindings with typo'd keys or no claims/tests had empty patterns that match EVERYTHING (checked nothing, passed); a nonexistent --repo printed a false PASS; the override double-consumption wrinkle. R6: a non-list bindings value iterated zero times (silent pass); parity groups with no sites yielded empty sets - empty == empty PASSED (the parity twin of R5-F1); the CLI's raw-CWD default false-PASSed from a subdirectory. R7 (WARN, blocking runtime deployment until R8): the code-override record dropped the screen_refusals provenance; a stale invariant comment (the reviewer noted both were the RL-0002 class the change itself encodes).

**Severity:** MEDIUM-HIGH arc (18 findings over eight rounds; the screen is now the machine-wide enforcement point for every abstracted recurrence lesson)

**Resolution:** All landed in Tools 0166f88 + 7f7d992 (engine + centralized container live in docscan.py - an EXISTING catalog file - with the cmd_check wiring, OVERRIDE release semantics consumed+recorded, the recurrence-screen CLI, arm-repo manifest seeding, the Tools repo's own ladder bindings, and a 24-row battery). The round-8 clean CLEAR authorized the runtime deployment and generation 7f7d992 activated. Canon G45 added + propagated (370 targets); Nexusmill's bindings (the w6 guarantee claims) landed through the live screen (031aed56).

**Author's initial reaction:** Every finding accepted on read, zero rebuttals. The arc is the docket's thesis in miniature: the gate caught its own enforcement machinery's deployment deadlock, its size-cap invariant, its runtime-credit standard (WARN rows never deploy enforcement bytes), and six fail-open holes - before any of it shipped. Two deployment truths are now banked for every future gate change: new catalog files cannot reach the installed generation (fold into an existing one), and adversary_gate.py must stay under the 300k catalog cap.

**Refs:**
- Tools commits 0166f88 + 7f7d992 (adversary-gate/docscan.py _RS_* engine + _RS_LESSONS; adversary_gate.py cmd_check wiring + CLI; test_recurrence_screen.py 24 rows; recurrence_screen.json Tools bindings; arm-repo/arm_repo.py seeding)
- Tools review artifacts gate_20261022-144051 / -150401 / -153429 / -160812 / -162840 / -164732 (the six BLOCK/WARN rounds)
- Tools .adversary/runtime/active.json (generation 7f7d992 active; live refusal proof on a drifted temp-repo commit)
- Nexusmill commit 031aed56 (recurrence_screen.json w6-guarantee bindings, screened live); docs/GLOBAL_RULES.md G45
- colibri-code-review docket EV-269 (the audit-drain artifact fix whose battery-staleness discovery triggered the owner's order)
## 2026-10-22 Crucible T2: six-round arc, 31 findings, first unaided loop-close (EV-273)

**Layer:** gate-review BLOCK x6 + WARN-cleared (gate_20261022-195303 .. -213404) on the T2 tranche.

**Caught:** 31 confirmed findings over six rounds - the founding run's accepted/ dir held bench-REJECTED candidates (proven from the committed run record); paid-step deaths lost the spend ledger (twice); unparseable bench tables silently scored not-faster; spoofable generation extraction; three generations of diff-header repair discriminators; plus the eight pipeline-seam fixes from the run attempts.

**Severity:** MEDIUM (false-success presentation + lost records; never a false-positive verdict).

**Author's initial reaction:** accepted on read every round, zero rebuttals.

**Resolution:** all fixed in Crucible c49a05e (51 tests green). THE RUN: first unaided end-to-end close, both candidates verified equivalent on exact-match probes, honestly rejected at the bench gate (-1.7%/+0.4% vs the +2% bar). Two LOW residuals owed next tranche.

**Refs:**
- Crucible c49a05e, .adversary/reviews/gate_20261022-195303.md..-213404.md
- Crucible runs/20261022T193540/ + runs/README.md

## 2026-10-22 watcher v2: the timer-vs-modal-menu race that could kill the wrong process (EV-274)

**Layer:** gate-review BLOCK x2 + round-3 CLEAR on the GPU-monitor finish tranche.

**Caught:** dialog-buffer truncation dropping the destructive-action warning; then the HIGH - the 2s timer destroying the popup menu inside TrackPopupMenu's modal loop and re-sorting the index->pid map under a pending WM_COMMAND, making 'End process' able to terminate the WRONG process.

**Severity:** HIGH (wrong-process termination on a destructive action).

**Author's initial reaction:** accepted on read, zero rebuttals.

**Resolution:** tracking guard (RefreshTray refuses during menu tracking) + buffer fixes in watcher c969fa0; arm-boilerplate findings rebutted by certified-provenance and cleared round 3 (upstream Tools row owed).

**Refs:** watcher c969fa0; .adversary/reviews/gate_20261022-233419.md..-001752.md

## 2026-10-23 watcher v3: the owner's in-use report - a shipped-past-the-gate defect + the second wrong-process-kill path (EV-275)

**Layer:** owner in-use report -> gate BLOCK (gate_20261023-010740) -> round-2 CLEAR.

**Caught:** black console boxes flashing + frozen UI in the owner's hands: v2's typeperf collector ran a console child per 2s timer ON THE UI THREAD (new console window per spawn). The v3 rewrite's gate round then caught the End-ALL confirmation dialog's modal loop re-entering WM_TRAYICON - destroying the tracked menu and swapping the kill list under the pending Yes click (wrong-process termination again), plus a shutdown UAF on the snapshot critical section.

**Severity:** HIGH (second wrong-process-kill path; plus a usability failure that shipped to the owner past a CLEAR).

**Author's initial reaction:** the v2 defect class (runtime/visual, not in the diff bytes) is invisible to diff review - the owner WAS the test the gate cannot be. v3 findings accepted on read.

**Resolution:** watcher 711802c: hidden worker collection (CREATE_NO_WINDOW, zero consoles - conhost delta 160->160 over 12s), snapshot model, both-modals guard + ignored re-entrant tray clicks, frozen-list End-ALL, process-lifetime sync objects.

**Refs:** watcher 711802c; .adversary/reviews/gate_20261023-010740.md, -012605.md.


## 2026-10-23 colibri-bounty upstream backport: the fix carried the defect class it closed (EV-276)

**Layer:** gate-review WARN on 8a07c900 -> round-2 CLEAR on 873c7eef (artifacts gate_20261023-071704, gate_20261023-072735).

**Caught:** the tokenless-title fix keyed keyless rows on issue_number - but parse silently maps absent/None numbers to 0, so two keyless PAID rows both numbered 0 still merged, exactly the recall-denominator hole the manifest row claimed to close.

**Severity:** LOW (narrow trigger; the gate graded it informational/measurement-only).

**Author's initial reaction:** accepted on read - the manifest claim overstated the code; remediated same session, zero rebuttals.

**Resolution:** 873c7eef keys on the kept-row ENUMERATION index (row-unique by construction); the number-0 twin case is test-pinned (RED -> GREEN); the manifest row amended in place naming the catch. Round-2 CLEAR verified the RED->GREEN as genuine.

**Refs:** Nexusmill 8a07c900 + 873c7eef; .adversary/reviews/gate_20261023-071704.md (WARN), -072735.md (CLEAR); test_tokenless_titles_stay_distinct.


## 2026-10-23 colibri-bounty extraction review arc: three BLOCK rounds caught three real funnel defects (EV-277)

**Layer:** gate-review BLOCK x3 on the extraction's tranche A (the six heaviest funnel modules) - a fresh external reviewer pass over code that had been landing for weeks without fresh eyes.

**Caught:** (1) p2_llm chat() escaped the fail-soft net on spec-valid provider responses (HTTP-date Retry-After; 200 non-object/choices-less bodies) - aborting paid scans after billing; (2) FrontierClient.chat never recorded a billed call's cost when the underlying chat raised post-accounting - a fail-OPEN spend ceiling; (3) exec-claimed truth rows kept occupying paid-band slots (dead pairs wasting paid tokens and displacing live pairs) while the pre-split capped ledger rows named promoted live pairs as never-sent.

**Severity:** MEDIUM across all three (paid-spend loss + measurement-ledger corruption; narrow triggers).

**Author's initial reaction:** accepted on read every round; two further findings rebutted with call-site/limitation evidence.

**Resolution:** all three fixed RED-first in the new repo with verdict-named tests (suite 439/1); the fixes ride tranche A's staged commit; config-roots and docs tranches already landed (4ec0e4e, 57f9d70). One round's BLOCK rested on an anchor-refuted fabrication-signature finding - the adjudicator discarded it, no remediation owed.

**Refs:** colibri-bounty/.adversary/reviews/gate_20261023-100432.md, -104134.md, -112800.md, -120821.md; docs/remediation_manifest.json row 1 (new repo).


## 2026-10-24 Nexusmill origin/main merge: the fix carried a reachable budget break, and its closure a false bound (EV-278)

**Layer:** commit gate round 1 BLOCK (deepseek-v4.1-flash@deepinfra) -> round 2 WARN (tier-2 qwen3.8-omni-flash) on the merge of autoland T1.2+T2.2.

**Caught:** (1) the author's merge-integration fix moved the front/board notes into the 10k payload budget but left the snapshot slice's 200-char floor ignoring $cap - safe only while $ctx stayed under ~9.66k, which the notes break (ceiling ~10.7k): the floor branch could overflow by ~270; (2) the board fail-open test row was not environment-agnostic (false-red + live-state coupling on a pip -e/.pth machine - the exact hazard its front sibling documents); (3) round 2: the closure's stated bound was imprecise - 9994 is the marked path; the unmarked path reaches 9998 (2-char headroom).

**Severity:** MEDIUM + LOW + LOW (no runtime violation; the MEDIUM was a reachable contract break in the degraded state).

**Author's initial reaction:** accepted on read every round; every trigger re-derived against the bytes; the round-2 bound claim re-derived by the author (9998 confirmed) before correcting it.

**Resolution:** NOTES BUDGET GUARD (notes clamp to the remaining budget; board yields first; front keeps its verdict prefix), the take floor yields to $cap, the marker is conditional - total <= 9998 every branch (not hermetically testable; no env seam on the capped blocks - verified); the test row mirrors its front sibling; the bound corrected in all five artifacts. Suite 90/90 (run 1 = the 7-row RED). Merge 8794dc1a + correction 3a1ee822.

**Refs:** Nexusmill .adversary/reviews/gate_20261024-133132.md, -135547.md; docs/remediation_manifest.json x2; .colibri_reviews/tools__zcode_grounding.ps1__debug__a2cf68de.md.


## 2026-10-24 Nexusmill push refused by the docs model on a no-value API-key-location line (EV-279)

**Layer:** pre-push guard - the local docs model refused refs/heads/main on 'segment 1: chunk 9' (first push attempt of the 227-commit outgoing set).

**Caught:** the flagged chunk (extracted with the gate's own _push_secret_audit + docscan._chunk) is the docs/aider_program_build.md text (13ac64ef); its ONLY secret-shaped item is the line naming where the aider key LIVES ('API key | baked into aider-local.cmd (from the 3DPrinting .env LM-Token)') - a location + env-var name, no value. The regex floor finds nothing on the chunk. A false positive of the 12e funnel class; the permanent fix (docs-reviewer signature/location exception) is queued in Tools.

**Severity:** FALSE POSITIVE (no secret exists; a 227-commit push blocked).

**Author's initial reaction:** reproduced the exact chunk with the gate's own code before proposing the remedy - the evidence is the extraction, not an assertion.

**Resolution:** OWNER-GATED (pending): Damien's one-shot .adversary/PUSH_OVERRIDE (the 12g hatch; the funnel push precedent). The agent must not create it. Rewriting 13ac64ef would rewrite ~200 notarized commits for a no-value doc line.

**Refs:** Nexusmill push attempt log; junk/merge_12h/flagged_chunk.txt; adversary_gate._push_secret_audit + docscan.scan_segmented/_chunk.


## 2026-10-24 Nexusmill push refused TWICE in one push: stacked arming makes the one-shot override structurally dead (EV-280)

**Layer:** pre-push guard double-fire - the global config hooks (the 2026-10-11 machine arming) AND a leftover per-repo hooksPath pin (Tools/adversary-gate/hooks, live shims) both run per event; the exact stacking G39 forbids.

**Caught:** the owner's PUSH_OVERRIDE was consumed and downgraded the docs false positive in pass 1 - pass 2 (the stacked shim) had no override left and refused the same chunk. A one-shot override can never pass a double-firing guard. Invisible on commits (pass 2 silently verifies pass 1's clearance); only the push path consumes uncached. The flagged chunk (10 now, 9 before - shifted by this session's doc additions) is the SAME aider-doc API-key-location false positive (floor hits []).

**Severity:** HIGH (overrides on a stacked repo can never pass; double gate cost per event).

**Author's initial reaction:** root-caused from the live log, then verified against bytes: the repo pin, the shim dir, the global hook entries, the empty system gitconfig (unset cannot detach the gate); chunk 10 extracted with the gate's own code - same false positive, not a new finding.

**Resolution:** OWNER-GATED: unset the repo's core.hooksPath pin (the global config hooks keep the gate armed, single-fire), then a FRESH PUSH_OVERRIDE + push. TOOLS QUEUE: the installer must stop re-pinning under config coverage (the pin likely re-added by an install_gate run after the 2026-10-11 retirement); install_gate --census sweeps for other stacked repos.

**Refs:** Nexusmill push log 2026-10-24; .git/config pin + Tools/adversary-gate/hooks; ~/.gitconfig hook entries; junk/merge_12h/flagged_chunk10.txt; the G39 'never stack them' clause.


## 2026-10-24 Nexusmill: the cycle-break's dead-import sweep removed LIVE imports - CI lint caught 7 NameErrors the 4-round commit gate cleared (EV-282)

**Layer:** CI hygiene lint (ruff F821) on the first push of the 229-commit backlog - the commit gate had cleared 60fb62f8 across four rounds.

**Caught:** the PatternSkin cycle-break refactor's 'dead-import sweep' removed imports still live in other scopes: 7 latent NameErrors in __init__.py (subprocess x4, threading x3). Provenance proven by execution: ruff F821 on the parent blob = clean; on 60fb62f8 = 7; HEAD carries the same 7. Impact: mostly try/except-caught (silently-degraded features - e.g. the Spector 'launch from source' operator becomes a no-op); the threading sites are a potential uncaught-crash class.

**Severity:** MEDIUM (real NameError class in the paid add-on's core file).

**Author's initial reaction:** n/a - the CI layer caught it; provenance established same-session by running the linter against both git blobs.

**Resolution:** QUEUED (own gated tranche): re-home the imports, ruff F821 = 0 + suite + gate; the e2e workflow green is the close condition.

**Refs:** Nexusmill 60fb62f8 (parent clean / after 7); CI e2e run 40144399130; local ruff site list.

## 2026-10-25 Tools: the EV-280 pin-retirement fix BLOCKed on three findings in its own new logic; the day-long certified-runtime lag root-caused to a WARN clearance row (EV-284)

**Layer:** gate-review BLOCK (tier 2; artifact .adversary/reviews/gate_20261025-190410.md), then CLEAR round 2 (gate_20261025-194933.md; the tier-1 deepinfra attempt returned incomplete and the ladder fell to qwen/qwen3.8-omni-flash).

**Caught:** three real findings on the change's own new logic: (MEDIUM) --verify-only printed ARMED/exit 0 for a retained per-repo hooksPath pin while --census called the same bytes stale/exit 1 - the module's own "the two reporters can never disagree" invariant, broken by the pin_retired state and untested; (LOW) --sweep-retired-pin's no-pin branch returned 0 for a covered but never-installed checkout against the documented "0 = armed AND functional" table; (LOW) coverage + a foreign hooksPath + --force wrote .githooks/ + notes config then exited 1 at the readback (the alternative re-point would have created the stacking the change removes). Same session, from the census lag warning: the certified-runtime activation had been REFUSED for a day because b115220 landed on a WARN clearance for adversary_gate.py - enforcement_runtime.reviewed_payloads() refuses WARN rows by design (a WARN lands a commit but never authorizes installing enforcement bytes), so the live generation silently lagged HEAD while every armed repo ran the older generation.

**Severity:** MEDIUM + LOW x2, all real and all fixed; plus the operational enforcement-evidence gap.

**Author's initial reaction:** n/a - the change was staged by a parallel session; findings addressed in the bytes, not argued. One sub-claim in FINDING 3's trigger text was refuted against the bytes and the re-review upheld it: config_hooks.arming() never reads core.hooksPath, so coverage cannot decline because of a foreign pin.

**Resolution:** FIXED + landed: 979baf0 (4 RED-first rows; battery 92/93 -> 97/97 incl. root-causing the known-open lag row as a flat-copy fixture artifact), CLEAR round 2, notarized. The WARN-evidence law is being documented in adversary_gate.py so the certified generation can activate.

**Refs:** Tools .adversary/reviews/gate_20261025-190410.md (BLOCK) + gate_20261025-194933.md (CLEAR); adjudication_20261025-190410 (5 CONFIRMED_ANCHOR, 1 NO_ANCHOR = a finding-body fragment); Tools 979baf0; b115220 note row (verdict WARN, sha 7c734aad).

## 2026-10-25 Tools: the docs-reviewer signature exception through FOUR gate rounds - every finding real, and the round-2 fix proven incomplete by round 4 (EV-285)

**Layer:** gate-review WARN -> WARN -> BLOCK -> CLEAR, all tier 2 (gate_20261025-200844 / -202537 / -204128 / -211823).

**Caught:** round 1 (LOW): the signature regex had no call-target requirement - `password makerbase (user: Admin)` absorbed the quoted value as a "function name" and the block was withdrawn, a hole in the push guard's docs barrier (the deterministic floor cannot catch a dictionary-word password). Round 3 (LOW): a docstring/code drift ("type-annotated or carry defaults" overstated the code's rule). Round 4 (BLOCK, MEDIUM): the round-2 fix was INCOMPLETE - a DEFAULTED parenthetical still absorbed the value (`password makerbase (user = None)`), and the selftest's bound rows lacked that shape, so the battery was green while the hole lived. The chain's strongest evidence: a fix that did not fully settle the class it claimed to close, caught by the next round.

**Severity:** LOW x2 + MEDIUM, all real, all fixed.

**Author's initial reaction:** the round-2 submission framed the annotation-only fix as settling the class; round 4 disproved that against the bytes. The finding was accepted and fixed, not rebutted.

**Resolution:** FIXED at canonical and landed: Tools 0511de1 (two bounds: call-target adjacency + credential-role-prefix guard; SCAN_LOGIC_VERSION v2; 11 new selftest rows incl. every trigger). The same commit carried the WARN-evidence law and the push-guard remedy (a), supplying the CLEAR rows the certified catalog needed - the post-commit activate installed generation 0511de17e88a (the day-long lag closed). Live proof: the colibri-bounty push passed the docs barrier and landed the same session.

**Refs:** Tools .adversary/reviews/gate_20261025-{200844,202537,204128,211823}.md; Tools 0511de1; colibri-bounty 349caf3..d299d30.

## 2026-10-26 Tools: chain-mac legacy exemption made POSITIONAL - the marketplace BLOCK plus THREE real WARN catches on the author's own fix, four rounds to CLEAR (EV-286)

**Layer:** marketplace 0.3.9 gate BLOCK (2026-10-25, canonical queue item) -> WARN (gate_20261026-012027) -> WARN (gate_20261026-014616) -> WARN (gate_20261026-023532) -> CLEAR (gate_20261026-024913), all tier 2.

**Caught:** the original BLOCK finding: `_verify_chain_mac` decided the mac-less "legacy-unsigned" exemption by comparing the note's OWN `when` to the key stamp - every note field is forger-controlled, so `when=20000101-000000` exempted any mac-less forgery in a keyed repo (the HMAC chain never had to be defeated; the 2026-10-23 fix had removed only the `mac_key_created` seed). Reproduced live before the fix: a stripped-mac + backdated note audited clean. Then every remediation round caught something real on the author's own fix: r1 WARN - the positional walk re-walked full history per note (O(notes x history) git-notes subprocesses); r2 WARN - the memoization cached FAILED notes reads as "no note" process-wide, a sticky transient failure that reopened the exact fail-open path the fix closed (plus a false-fail chain-prior path); r3 WARN - refusing to cache all rc!=0 un-cached git's definitive rc==1 "no note found" and returned the r1 cost.

**Severity:** original = security fail-open in the detection layer (G39 layer 3); round findings = perf regression + fail-open reintroduction. All real, all fixed.

**Author's initial reaction:** the flaw was verified against current bytes before fixing (G35) and reproduced live - but the author's contract accepted the walk cost too glibly, and the author's first memoization was wrong twice (cached failures, then cached nothing negative). The gate was right every round; no rebuttals were filed.

**Resolution:** legacy is POSITIONAL (`_first_keyed_ancestor`: legacy iff no ancestor note carries a mac - history order is unfakeable without a SHA rewrite, which trips the notarization chain); `_note_mac` memoizes rc==0 reads and the definitive rc==1 absent-note (empirically pinned), never genuine error codes; walk failures fail closed in both branches (the mac-present silent-GENESIS degrade also removed). RED-first rows every round (battery 61 -> 62 -> 63 -> 64/64; install 97/97); commits a478603 + 96f0415 + 28861e9 + 9af400f (CLEAR; enforcement runtime re-activated at 9af400f, closing the catalog-lag the two WARN catalog commits opened). Residual: per-repo CI .githooks copies re-vendor on their next install/activate sweep.

**Refs:** Tools docs/plans/2026-10-26-chain-mac-legacy-positional.md; Tools .adversary/reviews/gate_20261026-{012027,014616,023532,024913}.md; Tools docs/remediation_manifest.json (2026-10-26 row); commits a478603, 96f0415, 28861e9, 9af400f.

## 2026-10-26 Tools: gate cleanup BLOCKed by its own reviewer - the author's cap bump lived only in the working tree (EV-287)

**Layer:** gate-review BLOCK (tier 2, gate_20261026-222111) -> CLEAR (gate_20261026-222507).

**Caught:** the author staged the adjudicated-row skip and the new selftest, then bumped `MAX_FILE_BYTES` 300_000 -> 320_000 in the working tree WITHOUT re-staging. The staged engine was 300,299 bytes against the staged cap 300_000, and because a certified-catalog file was staged the gate's runtime-catalog budget check refuses before any review - the same refusal the bump existed to fix. Impact if landed: the committed engine would exceed its own cap, so every future Tools commit staging a catalog file would be refused and the installed generation could not gate catalog changes at all. The reviewer quoted the staged constant and the absent hunk; the author's `--context` claim was false against the staged bytes.

**Severity:** HIGH (evidence integrity / self-ungateable engine); no product code affected.

**Author's initial reaction:** the context asserted the bump as landed; the reviewer was right and the claim was wrong. No rebuttal filed - the fix was to re-stage and re-review.

**Resolution:** FIXED + landed: re-staged both files (staged engine 300,456 bytes, cap 320_000 at line 247), re-review CLEAR gate_20261026-222507, Tools commit 429de1d (notarized; runtime activated). Verification after the cap change: gate_selftest 235/235, tiering_selftest 68/68. The same commit's `_warn_flagged_audits` skip reconciles the three Nexusmill legacy audit rows (EV-261, EV-263 x2) so `verify` is clean; `_unshippable_audits` is deliberately unchanged, so pushes stay strict.

**Refs:** Tools .adversary/reviews/gate_20261026-222111.md (BLOCK) + gate_20261026-222507.md (CLEAR); Tools 429de1d; Nexusmill .adversary/audit_findings.jsonl (3 adjudicated rows, backup .bak-20261026).

## 2026-10-26 colibri-bounty: a --context claim that was not in the staged bytes - the second mis-stage of the session (EV-288)

**Layer:** gate-review BLOCK (tier 2, gate_20261026-233232), fixed across rounds 3-6 to CLEAR (gate_20261027-002843).

**Caught:** the round-2 rebuttal asserted the vacuous p2 key-guard test had been reworked, but the fix existed only in the working tree; the index still held the old version because the re-stage step had been dropped from the command. The reviewer quoted the staged test and rejected the claim. The same class as EV-287 (the Tools cap bump), about an hour apart, by the same agent. The round also caught a real MEDIUM: tier_state classified a truncated non-empty dump as 'ran', a false measured zero.

**Severity:** MEDIUM evidence-integrity finding, plus a real MEDIUM reporting defect.

**Author's initial reaction:** claimed a staged fix that was not staged; no rebuttal, the gate was right.

**Resolution:** re-staged with explicit `git show :<path>` content checks before every later round; tier_state gained a distinct 'corrupt' state rendered CORRUPT; the unreadable-dump guards were completed (UnicodeError, non-dict items, non-string fields); the ledger release clamp was hardened against cross-instance stale holds; commit c2871e1 (CLEAR, notarized), qwen artifacts 94a358d.

**Refs:** colibri-bounty .adversary/reviews/gate_20261026-233232.md + gate_20261027-002843.md; c2871e1; docs/FIX_CONTRACTS_2026-10-26.md; docket EV-287.


## 2026-10-27 doctor-ai: the stage-4 cleaner corrupted capitalized words and its own test battery could not see it (EV-DOCTORAI-S4-GATE5)

**Layer:** adversarial pre-commit gate BLOCK (tier 2, gate_20261027-155224).

**Caught:** the new corpus cleaner's WORD_RE=[a-z]+ regex matched only the lowercase tail of capitalized tokens, so the real-word vocabulary guard tested "veryone" instead of "Everyone" and false-split real words - "Everyone ran" became "Every one ran" - and the corruption class reached the freshly regenerated LoRA training corpus. The agent's 17-test battery was entirely lowercase, so the class shipped green in unit tests and in the output-stat spot checks.

**Severity:** MEDIUM (silent training-data corruption).

**Author's initial reaction:** verified the finding against the regex semantics before touching anything - the gate was right; the probe then surfaced two more members of the same source-corpus glue family (period glue "it.Jackie", internal-capital glue "theDoctor" kept glued by vocabulary pollution).

**Resolution:** fixed same session, RED-first: [A-Za-z] full-token class + case-preserving split; period-glue fix with a U.N.I.T. acronym guard; structural [a-z][A-Z] marker overriding the in-vocab guard for internal-capital glue ("McDonnell" stays residual via no-valid-split, verified 5/5). 22/22 tests; corpus regenerated clean: "Every one"-class 0, theDoctor 0, period-glue 0, 1,334 disjoint user-start/assistant-end windows.

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261027-155224.md; E:/AI/doctor-ai/docs/FIX_CONTRACTS_2026-10-27-STAGE4.md (round-5 amendment); E:/AI/doctor-ai/scripts/extract_tenth_doctor.py.


## 2026-10-27 doctor-ai: round 6 - the round-5 fix corrupted rare real words, and its own tests encoded the gaps (EV-DOCTORAI-S4-GATE6)

**Layer:** adversarial pre-commit gate BLOCK in BOTH tiers (tier 1 gate_20261027-161532, tier 2 gate_20261027-162802).

**Caught:** (1) MEDIUM tier-2: the frequency-based glue splitter ran on every token, so any real rare word (corpus freq 1-3) that decomposes into two freq>=4 words was silently rewritten - "raincoat" -> "rain coat" - reaching both corpus outputs; vocabulary frequency cannot distinguish glue from rare real words. (2) MEDIUM tier-1: the period-glue lookahead [A-Z][a-z] never fires before single-letter words (I, A), so the change's own cited evidence case "Mum.I" stayed unfixed while its test passed on ".Jackie" alone. (3) LOW both tiers: build_vocab's docstring claimed glue artifacts stay out of the vocabulary - factually contradicted by the change's own comment ("theDoctor" x24 entered it).

**Severity:** MEDIUM (silent training-data corruption of legitimate words).

**Author's initial reaction:** verified all three against the regex/flow semantics before editing - the gate was right on every count; the rare-word finding forced a policy inversion rather than a patch.

**Resolution:** policy inversion, RED-first: splitting keys ONLY on the structural marker (internal lower->upper transition); lowercase/initial-capital glue = honest residual by policy (~1 percent of tokens) - never corrupt a real word to catch a glued one. Period glue hardened to \.(?=[A-Z](?!\.)) (acronym-safe, covers .I/.A). build_vocab docstring rewritten to the true claim. An off-by-one the RED battery itself exposed (single-char right parts, "IfI" -> "If I") also fixed. 22/22 tests; corpus regenerated: raincoat-class 0, "Mum.I" class 0, IfI 0, theDoctor 0, McDonnell 5/5 intact, 1,334 disjoint windows.

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261027-161532.md + gate_20261027-162802.md; E:/AI/doctor-ai/docs/FIX_CONTRACTS_2026-10-27-STAGE4.md (round-6 amendment); E:/AI/doctor-ai/scripts/extract_tenth_doctor.py.


## EV-289 — hound HD-2 planner cross-session fix: prompt treated PLANNED as DONE (hound, 2026-10-27)

**Layer:** pre-commit gate (tier 2, external ladder) — BLOCK `gate_20261027-170059` (3 MEDIUM + 1 LOW) -> CLEAR `gate_20261027-171901` first round on v2; hound commit `02e1dfd`.

**Caught:** the v1 fix's prompt section said "NEVER re-plan" over ledger entries recorded at PLAN time — stranding planned-but-unexecuted work from killed runs (planned treated as done); the strict-inject and final-fallback candidate paths bypassed the ledger entirely; `interface_*` candidates still passed `_high_level_nodes`, consumed fallback slots, then were skipped (premature audit-complete regression); T1b's `(none)` pin was false (`completed=[]` renders its own).

**Author's initial reaction:** all four accepted, none rebutted — and the first finding exposed a wrong ADJUDICATION, not just wrong code: my own contract had rejected the deterministic ledger tier for exactly this stranding while shipping a prompt prohibition with identical semantics. A prohibition the model obeys is a block.

**Resolution:** done-aware v2 — `_completed_plan_state` (sessions/*/plan.json, status=='done' only) filters the prompt list AND both inject/fallback candidate builds; `_high_level_nodes` excludes `interface_*` at the source via the tested module predicate; T1b strengthened (non-empty completed + `count('(none)') == 1`). 5 RED-first tests; suite 126 passed; contract amended in hound `docs/FIX_CONTRACTS_2026-10-27.md` HD-2.

**Refs:** hound `.adversary/reviews/gate_20261027-170059.md` + `gate_20261027-171901.md`; hound `docs/FIX_CONTRACTS_2026-10-27.md` (HD-2 gate round 1 + amendment).


## 2026-10-27 doctor-ai: the training driver worked live but broke on a fresh clone (EV-DOCTORAI-S5-GATE7)

**Layer:** adversarial pre-commit gate BLOCK (tier 2, gate_20261027-182252) -> CLEAR (gate_20261027-183426), commit ebd63d3.

**Caught:** (1) MEDIUM - the stage-5 LoRA training driver logs to junk/lora_train_log.txt, and junk/ is GITIGNORED: a fresh clone lacks the directory, so the first log() call raises FileNotFoundError before the script ever connects to the trainer. (2) LOW - iterating job.outputs() can raise the training job's own exception on some gradio_client versions, bypassing the 'if job.exception()' handler and exiting with a raw traceback instead of the intended TRAIN FAILED log line.

**Severity:** MEDIUM (portability - invisible on the machine where it was written).

**Author's initial reaction:** the driver had ALREADY launched a live healthy training run on this machine (loss 5.29 -> 4.82, checkpoints accruing) - execution could not surface the fresh-clone breakage. Both findings verified against the bytes and fixed, not rebutted.

**Resolution:** LOG.parent.mkdir(parents=True, exist_ok=True) before any log call; the outputs() stream wrapped in try/except logging 'TRAIN FAILED (stream raised)'. py_compile + live-run evidence as verification; re-review CLEAR tier-1; committed ebd63d3.

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261027-182252.md + gate_20261027-183426.md; E:/AI/doctor-ai/scripts/drive_lora_training.py; E:/AI/doctor-ai/loras/TenthDoctor-r8/training_parameters.json.


## EV-290 — hound HD-4 token-budget tier: shape validation + planning-call bypass (hound, 2026-10-27)

**Layer:** pre-commit gate (tier 2, external ladder) — BLOCK `gate_20261027-185700` (2 LOW) -> CLEAR `gate_20261027-191554`; hound commit `561ba36`.

**Caught:** v1 validated the budget VALUE but not its CONTAINER — a scalar `budget: 5000` config section crashed AttributeError instead of the documented ValueError, and a YAML boolean silently capped the run at int(True)==1 token; and the budget check lived only in the investigation callback, so the planning LLM call at the top of the while loop could spend past the cap, with an over-cap exit via an empty planning round reading status 'completed'.

**Author's initial reaction:** both findings were in code written minutes earlier in the same tranche — accepted, none rebutted. The loop gap was an incomplete mirror: I copied the time-limit's callback check but not its top-of-loop gate.

**Resolution:** RED-first same session — `_resolve_run_token_budget` rejects non-mapping sections and booleans before int() (3 new shape cases pinned); the while loop gains a top-of-loop budget gate that stops BEFORE planning and sets `budget_exhausted` so `final_status` is honest. Suite 131/0. The reviewer's three discarded non-defects (typer-vs-click option surface; one-call overshoot inherent to periodic checks and disclosed; get_summary-raises hypothetical) are recorded as adjudication, not silence.

**Refs:** hound `.adversary/reviews/gate_20261027-185700.md` + `gate_20261027-191554.md`; hound `docs/FIX_CONTRACTS_2026-10-27.md` HD-4.


## 2026-10-27 doctor-ai: a zero-error eval run whose measurements were silently truncated and mis-scored (EV-DOCTORAI-S5-GATE8)

**Layer:** adversarial pre-commit gate BLOCK (tier 2, gate_20261027-192204) -> CLEAR (gate_20261027-195122), commit d6b7220.

**Caught:** the new eval battery's baseline artifact looked clean (0 errors) but measured the wrong thing three ways: (1) every voice/drift reply was truncated mid-word ("...a Dale", "The T") because qwen3's hidden thinking channel consumed the token budget while the enable_thinking=false kwarg was silently ignored by the OpenRouter lane - and the harness recorded neither finish_reason nor the reasoning channel, making the truncation invisible (and one IQ item a truncation false-failure); (2) the cosmic-order scorer demanded one exact comma-separated string, so the model's correct numbered-list answer was scored failed (3/5 instead of 4/5); (3) the tide-ladder substring "0" matches digits inside "90"/"30", so a verbose wrong answer would pass.

**Severity:** MEDIUM (measurement integrity - this artifact is the BEFORE half of the LoRA before/after comparison).

**Author's initial reaction:** had executed the battery end-to-end with zero errors and trusted the headline metrics; the reviewer's artifact-level evidence (mid-word endings, the numbered list) was verified line-by-line and accepted in full - the fix was a rebuild, not a rebuttal.

**Resolution:** RED-first scorer tests (6), finish_reason + reasoning head on every row + a top-level truncated[] flag, reasoning surfaced from either lane's field name (OR "reasoning" vs llama.cpp "reasoning_content"), budgets raised, word-boundary + sequential-ordered scoring. Baseline re-run: iq 4/5 (two failures now FLAGGED truncations), all 10 voice replies finish=stop at 176-290 words, drift exposing 28/50 exact-repeat replies on the base model. Clear tier-2; commit d6b7220.

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261027-192204.md + gate_20261027-195122.md; E:/AI/doctor-ai/scripts/eval_battery.py; E:/AI/doctor-ai/tests/test_eval_battery.py; E:/AI/doctor-ai/docs/eval/baseline_qwen3-14b_2026-10-27.json.


## 2026-10-28 doctor-ai: four real defects in the voice-clip pipeline a passing synthetic test never touched (EV-DOCTORAI-S7-GATE9)

**Layer:** adversarial pre-commit gate BLOCK x3 -> WARN -> CLEAR (gate_20261028-002421 / 003217 / 005014 / 010315 / 010838), commit 22dce94.

**Caught:** across three BLOCK rounds, every finding verified before fixing: (1) int('25.34') on ffmpeg's fractional Duration - hard crash on the first file, the pipeline could never produce a clip; (2) 24-char truncated filenames - chaptered audiobook stems collide and silently overwrite each other's clips while the manifest blames the wrong source; (3) files ending in silence double-emit their final speech region plus a duplicate padded with trailing silence; (4) a zero-yield run truncates the curated manifest to [] leaving orphaned wavs - the same silent-data-loss class as the stage-3 lorebook catch. A WARN round then caught the hardcoded winget ffmpeg path (dies on upgrade), a redundant 3.0s floor silently clamping --min-sec, and per-batch manifest semantics.

**Severity:** MEDIUM (the deliverable's whole purpose - clean clone references - was compromised on every path).

**Author's initial reaction:** had run a synthetic functional test BEFORE staging and it passed - but it ended in speech (not silence) and used a single chapter file, exercising none of the BLOCK paths. The happy-path test proved the happy path only.

**Resolution:** every fix carries its own functional proof: float duration parse; index-prefixed collision-proof names (two identically-stemmed files -> six unique clips); the slicer's EOF state machine now closes segments on silence_start (trailing-silence file yields exactly one 5.0s clip); zero-yield refuses to overwrite the manifest (exit 1, manifest verified intact); shutil.which ffmpeg + fallback; slicer floor removed; per-batch semantics documented. Tier-1 CLEAR; commit 22dce94.

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261028-{002421,003217,005014,010315,010838}.md; E:/AI/doctor-ai/scripts/prep_voice_clips.py; E:/AI/doctor-ai/scripts/clone_voice_test.py.


## 2026-10-28 doctor-ai: the winner-LoRA tranche verified line-by-line, one false comment caught (EV-DOCTORAI-S5-GATE10)

**Layer:** adversarial pre-commit gate WARN (gate_20261028-081038) -> CLEAR (gate_20261028-082121), commit 5e0424e.

**Caught:** the doctor-runs corpus builder + tests + three eval captures went through full adversarial verification - drift metrics, IQ scores and truncated flags recomputed from the raw JSON ('evidence it is real captured data, not fabricated'), the extract_runs state machine traced through every branch - and surfaced one LOW: the new test fixture's comment claimed a 10-word run where the fixture holds 9 words. Behavior unaffected (min_words=8 keeps 9 and drops 4 either way), but a factually false claim embedded in a committed test.

**Severity:** LOW.

**Author's initial reaction:** verified by count (It's | the | TARDIS. | She's | telling | us | something. | Six | years! = 9), fixed the comment rather than rebutting.

**Resolution:** comment corrected; tier-2 CLEAR on the full 5-file tranche; commit 5e0424e lands the winner LoRA deliverable (build_doctor_runs.py, its tests, and the three eval records - the runs adapter scoring IQ 5/5 with 79-word in-character voice).

**Refs:** E:/AI/doctor-ai/.adversary/reviews/gate_20261028-081038.md + gate_20261028-082121.md; E:/AI/doctor-ai/tests/test_build_doctor_runs.py; E:/AI/doctor-ai/docs/eval/.

## 2026-10-28 colibri-bounty: seven rounds on the hound priors-injection + S4-PoC build - the env-exfiltration arc closed by an allowlist execution environment (EV-HOUNDPOC-ROUNDS-1-7)

**Layer:** adversarial pre-commit gate BLOCK x6 + WARN x1 (gate_20261028-205639 / -211652 / -213127 / -214350 / -215305 / -215713 / -220545), commit 54e5e9d.

**Caught:** r1: an all-refuted batch wrote NO dump/meta (missing-vs-empty contract broken); _read_source had no tree containment (absolute/.. paths sent file content to the external endpoint); execution failures mislabeled generation_failed; the sentinel test mocked the wrong seam. r2: unhashable severity TypeError'd the sort; an undeletable stale .meta.json survived as a false commit marker; null-byte paths raised out of resolve(). r2-r5 (the arc): the body screen's regex blocklist was evaded three times - the env-READ cheatcode family (vm.envString needs NO ffi/fs permission and exfiltrates env vars into the PERSISTED revert reason), the underscore-separated cheatcode address, and try-call braces. r6: a missing import subprocess - NameError on the ONLY real execution path, invisible to a fully-mocked test suite. r7 (WARN): refused bodies mislabeled as never-generated.

**Severity:** HIGH (env-exfiltration-into-persisted-artifact class) + MEDIUM (contract/accounting) + LOW (labeling).

**Author's initial reaction:** no rebuttals - every round acknowledged real and fixed in the staged bytes; after the third screen evasion the author replaced his own losing blocklist approach with the structural fix rather than patching the regex again.

**Resolution:** all fixed in 54e5e9d: dump written whenever validation ran; per-candidate path containment; execution_failed/body_refused/generation_failed reason-class split; meta-first stale clear that names undeletable files; a static screen refusing ANY vm.*/low-level calls/assembly/long-hex PLUS the structural layer - forge runs under _clean_runner with an ALLOWLIST environment (_SAFE_ENV_KEYS), removing the secret from the target instead of the syntax, proven by a real child-process test where the parent's keys provably do not cross. Suite 584 -> 623/1.

**Refs:** colibri-bounty 54e5e9d (reviews gate_20261028-205639 .. -220545); colibri_bounty/hound_poc.py; colibri_bounty/hound_adapter.py; EV-HOUNDPOC-ROUNDS-1-7 in gate_evidence.json.


## EV-296 - 2026-10-30 - colibri-bounty - adversary gate (pre-commit external review)

**Caught:** Round-1 BLOCK, 3 findings on the policy-vs-modules consistency tranche (the fix set for the 2026-10-30 consistency eval): MEDIUM - the new profile-driven report gate crashed with AttributeError on a scalar 'report: detailed' block, the first-ever dereference of profile.report, a failure path introduced by the change itself (from_dict never coerced report); LOW - element-replacement semantics narrowed the previously unconditional severity-recognition guard: a profile omitting the 'severity' element let a garbage severity through submittable with poc_mandatory disarmed; LOW - test deception: the ten-element pin read an inline literal while its docstring claimed to pin the live YAML, so a drifted/typo'd element would block every submission via unknown-required-element while the twin test stayed green.

**Severity:** MEDIUM + 2 LOW

**Author's initial reaction:** no rebuttals - all three CONFIRMED against the current bytes before any edit (the MEDIUM bit hardest: the tranche existed to kill a decorative-YAML drift trap and its own fix introduced a crash on a malformed-YAML shape).

**Resolution:** fixed RED-first same session: isinstance(report, dict) guard in _required_elements AND scalar report/poc_rule blocks coerced to {} in _coerce_shapes (unusable scalar == absent, same family as caps); severity recognition made UNCONDITIONAL - the mandatory-PoC rule cannot be element-opted-out, the 'severity' element in a list is a recognized no-op; the pin rewritten to load the LIVE YAML (test_live_yaml_required_elements_gate_clean_on_complete_inputs) so drift surfaces in-suite as an unknown-element problem. Suite 713 -> 715 passed / 1 skipped.

**Refs:** colibri-bounty (review gate_20261030-023433, tier 2 deepseek-v4.1-flash-1017@deepinfra); colibri_bounty/report_writer.py; colibri_bounty/event_profile.py; tests/test_report_writer.py; .colibri_reviews/docs__plans__2026-10-30-revert-v4lend-policy__spec__f0bf10b4__consistency.md


## EV-300 - 2026-10-30 - colibri-bounty - adversary gate (pre-commit external review)

**Caught:** Round-10 BLOCK, 4 MEDIUM on the runops observability tranche (gate_20261030-141244): (1) the taxonomy prose fallback for reasoning-null fired on routine SSE reasoning deltas ("reasoning": null beside "finish_reason": null on one line) because it tested the word 'reasoning' plus ANY null - warn_reasoning_null counted per chunk, flooding the error counters and the unbounded events.jsonl re-read whole every 2s; (2) default_credits_fetcher consulted OR_MANAGEMENT_KEY only when OPENROUTER_API_KEY was absent - the documented credits reader was a dead branch in exactly the scenario it exists for, and an inference key unauthorized for /credits meant low-credits auto-pause never engaged; (3) the page Host/Origin guard expanded Host forms only for loopback binds, so --host 0.0.0.0 403'd every /api poll - the dashboard stuck at "waiting", Pause/Resume/Abort permanently disabled, the fetch error swallowed; (4) the 402 discriminator searched message+raw+the entire serialized payload for the single word 'budget', misrouting genuine insufficient-credits 402s to the non-pausing err_402_in_flight_budget.

**Severity:** 4 x MEDIUM

**Author's initial reaction:** no rebuttal - all four CONFIRMED against the staged bytes by the reviewer.

**Resolution:** fixed RED-first same session in colibri-bounty 6fb9a22: (1) the prose fallback now requires the response-block shape - content null/empty evidence WHILE the reasoning word is present, the same shape the structured rules anchor to; bare SSE deltas stay unclassified; (2) OR_MANAGEMENT_KEY first, OPENROUTER_API_KEY fallback, both absent -> None; (3) wildcard binds (0.0.0.0/::) accept every local host spelling (loopback forms plus the machine's resolver-reported addresses, cached per process), explicit non-loopback binds keep only their own forms, foreign hosts still 403; (4) the in-flight key requires its POSITIVE markers (limit_source openrouter_in_flight_budget / in_flight_budget_exhausted / documented in-flight prose). 9 RED-first tests; suite 830 passed / 1 skipped. Commit gate on the result: WARN tier 2 (gate_20261030-143808, 2 LOW noted, clearance written, commit passed).

**Refs:** colibri-bounty reviews gate_20261030-141244 + gate_20261030-143808 (.adversary/reviews/); colibri_bounty/runops/taxonomy.py; colibri_bounty/runops/collector.py; colibri_bounty/runops/page.py; tests/test_runops.py; tests/test_runops_page.py; EV-300 in gate_evidence.json.

## EV-301 - 2026-10-30 - hound - adversary gate (pre-commit external review)

**Caught:** Round-2 BLOCK on the funnel-fixes tranche (gate_20261030-174754), 1 MEDIUM + 3 LOW: (1) MEDIUM - _plan_investigations returned resume/pending-plan stored frames UNFILTERED: the exclusion filter covered planner output, strict inject and coverage fallback but not the stored-frame path (a 4th candidate source), so a stale reset frame naming an excluded component (e.g. FlashloanLiquidator) could burn paid investigation on out-of-scope code, including via the len(prepared) >= n early return - contradicting the CLI's "every candidate path" contract; (2) a steering abort landing on the final iteration left iterations == max_iterations with completed_normally False, so the report was stamped iteration_cap_reached/forced_verdict - an abort mislabeled as cap exhaustion; (3) final_verdict recorded the last assistant entry verbatim, which is always an Action:/Reasoning: guidance line - a cap-exhausted run that ignored the forced instruction still emitted a truthy guidance-only verdict (false success for postrun consumers; the round-1 test itself asserted "still mapping" as a verdict); (4) the coverage-fallback guard checked `planned` BEFORE exclusion filtering, so planner output naming only excluded components skipped the fallback and the run reported complete with in-scope unvisited components.

**Severity:** 1 MEDIUM + 3 LOW

**Author's initial reaction:** no rebuttal - all four CONFIRMED against the staged bytes by the reviewer.

**Resolution:** fixed RED-first same session in hound bfc9d385: (1) _excluded_components/_names_excluded_component moved to the top of _plan_investigations and the resume loop drops stored frames naming an excluded component (goal + focus areas) before append - neither the early return nor the normal path can surface them; (2) the cap stamps now fire only when not _abort_requested - the abort close stays unstamped; (3) new _carries_verdict_shape helper accepts only a form_hypothesis commit or an explicit NO_HYPOTHESES reason, otherwise final_verdict records null + guidance_only true (the round-1 posture test rewritten to the honest contract); (4) the exclusion filter runs on `planned` BEFORE the fallback guard, so all-excluded planner output empties planned and the fallback injects in-scope unvisited. 6 round-2 tests (5 new RED + the rewritten posture test RED) plus 2 pinning tests green before and after; suite 246 passed / 0 failed. Commit gate on the result: CLEAR tier 2 (gate_20261030-181058, clearance written; the gate adjudicated the prior BLOCK as fixed:5).

**Refs:** hound .adversary/reviews/gate_20261030-174754.md + gate_20261030-181058.md; commands/agent.py; analysis/agent_core.py; tests/test_out_of_scope_components.py; tests/test_iteration_cap_verdict_forcing.py; EV-301 in gate_evidence.json.

## EV-323 - 2026-11-02 - Tools - gate + install selftests (cross-session catch on the gate-trace WIP)

**Caught:** Another session's "test gate" order broke on this lane's uncommitted trace wiring, two manifestations of one law violation in the new `_local_pregate` traced wrapper: (1) `gate_selftest` rc=1 - `AttributeError: _NullStage has no attribute attrs` (adversary_gate.py:3258): the wrapper assigns `_st.attrs` on the NO-TRACE path, where `gate_trace.stage()` returns a `_NullStage` carrying no attrs dict - violating the wrapper's own fail-open docstring; (2) `install_selftest` rc=1 (`clearance_obtainable`, `installed_hook_allows_after_clear`) - `ModuleNotFoundError: gate_trace` (:3254): a BARE sibling import that also cannot resolve in the live runtime's `-I -B` safe-path (script dir never on sys.path) nor in fixture installs that copy adversary_gate.py alone.

**Severity:** MEDIUM - working-tree WIP only; grep proved all 64 certified generations (incl. ACTIVE 429de1dfa508) carry 0 hits, so live commits were never affected.

**Author's initial reaction:** both CONFIRMED against current bytes before any edit (the discoverer's store row + selftest verdict lines re-captured live in this session); no rebuttals - the wrapper was built this same day and violated its own docstring.

**Resolution:** fixed RED-first the same session: `_NullStage` carries an absorbent `attrs` dict (class-level fix - every future instrumented site is safe, not just the caught one); a `_gate_trace()` resolver inserts the module's own dir on sys.path (for the `-I -B` runtime) and returns None on ANY failure, with the wrapper degrading to a banner-only "emitter unavailable" path; `main()` and the `_orobs_feed` join switched to the resolver. Proofs: battery 16/16, `gate_selftest` 235/235 PASS, `install_selftest` 0 FAIL.

**Refs:** Tools adversary-gate/gate_trace.py, adversary_gate.py:3240, test_gate_trace.py; discoverer's HIGH store row "GATE TEST 2026-11-02 (NullStage.attrs)"; EV-323 in gate_evidence.json.

## EV-324 - 2026-11-02 - Tools - adversary gate (trace-layer landing arc, 8 rounds)

**Caught:** The landing of the GATE TRACE layer (owner order 2026-11-02, self-hosted Langfuse backend) was refused seven times across two verdict classes, every round surfacing real defects in the staged bytes: r1 BLOCK (gate_20261102-151357) - gate_trace.py missing from runtime_loader._GATE_FILES (the emitter could never ship inside a certified generation; MEDIUM) + test _CURRENT leak; r2 BLOCK (gate_20261102-153829) - _now_ns() str()-of-float went scientific at ~1e18 so EVERY span timestamp was the literal "1" (MEDIUM) + selftest/fixture paths performed real OTLP egress; r3 WARN->refused (160829) - unemittable traces advertised ids in the OROBS feed + 2 env leaks; r4 WARN->refused (164832) - 3 test-env hygiene LOWs; r5 BLOCK (173228) - the activation BOOTSTRAP trap (the active generation builds the next from its OWN catalog, so a new catalog entry needs ONE manual source-tree install - the docscan precedent; MEDIUM) + LANGFUSE_BASE_URL env-file gap + failed stages stamped status OK + docstring overpromise; r6 WARN->refused (180941) - env-file/base-url knob leaks + main() dispatch side effects; r7 WARN->refused (184808) - GATE_TRACE_URL path doubling masked by an any-path test server; r8 WARN-landed (192013) - emittable-reachability overstatement + env-clean invariant blindness.

**Severity:** 3 MEDIUM + 11 LOW across 8 review rounds; production wiring rated clean by the tier-2 reviewer from r4 on ("no production-code defect survived").

**Author's initial reaction:** no rebuttals - all findings CONFIRMED against the staged bytes before fixing (the bootstrap-trap claim verified against docscan.py's own 2026-10 record of the same class); one own-fix regression (Win32 cwd-inside-TemporaryDirectory rmtree) caught by the session's own battery, not the reviewer.

**Resolution:** every finding fixed RED-first same session (battery 14 -> 27 rows, 13 new RED-first); landed as Tools 54e7c00 (4 files, 983 insertions, notarized; r1 adjudicated fixed:6) plus the r8 hardening round. WARN-EVIDENCE LAW observed live: the WARN clearance LANDED the commit but the runtime activation refused the two catalog files ("earn a CLEAR first") - the certified generation lags HEAD until a CLEAR round, exactly as documented. LESSONS: (1) a trace layer must state its emittability truth - configured is not reachable; demote on first failed flush; (2) a knob-restoring battery must probe the very knobs its own class setUp strips, or the invariant is blind to the leak class it exists to catch; (3) a UX fix landed on ONE spawn family must be swept to ALL spawn families the same commit (owner's same-day CREATE_NO_WINDOW catch, store row c215e41e).

**Refs:** Tools adversary-gate/{gate_trace.py,test_gate_trace.py,adversary_gate.py,runtime_loader.py}; artifacts gate_20261102-{151357,153829,160829,164832,173228,180941,184808,192013}.md; EV-324 in gate_evidence.json.


## EV-325 - 2026-11-02 - Tools - adversary gate (CREATE_NO_WINDOW sweep completeness)

**Caught:** Round-1 BLOCK on the spawn-flag sweep (gate_20261102-224522), 1 MEDIUM: the sweep's own header claimed the whole spawn family was flagged while five subprocess.run sites in the same file remained unflagged (the push-path notes probe _note_type, the notes push, the pre-gate pytest PBT runner, the tool --version probe, and the biome cmd runner) - trigger: any git push from a console-less client flashes windows via the unflagged notes probes.

**Severity:** MEDIUM (incomplete sweep claiming completeness - the exact class the sweep's own comment warns about).

**Author's initial reaction:** CONFIRMED against the staged bytes - my search caught 10 sites, the reviewer found the 5 my context-window lines missed; no rebuttal.

**Resolution:** all five flagged (**_SPAWN_FLAGS); battery extended with a _note_type behavioral row and a whole-family structural row (test_every_run_site_in_module_is_flagged) so any future unflagged subprocess.run in the module fails the battery; landed as Tools c4d309d (CLEAR, notarized - the commit that also carried the live era-B bootstrap).

**Refs:** Tools adversary-gate/adversary_gate.py; adversary-gate/test_spawn_flags.py; artifact gate_20261102-224522.md; owner catch store row c215e41e; EV-325 in gate_evidence.json.

---

## EV-326 - 2026-11-03 - Tools - gate-review BLOCK x2 (era-transition atomicity)

**Caught:** the b1 attempt rewrote the ACTIVE generation dir in place (retire+replace) while active.json published last - any mid-install failure or concurrent hook bricked every dispatcher machine-wide with no self-heal, and both active-runtime-unchanged messages were false (211103 MEDIUM); the refusal path also leaked a full .incoming generation copy (212901 LOW).

**Severity:** MEDIUM (machine-wide enforcement brick window).

**Author's initial reaction:** CONFIRMED - working tree reverted to HEAD; both rounds parked as artifacts.

**Resolution:** rebuilt per the settled owner design - versioned dirs carried by the manifest (dir = commit-catalog digest12; legacy fallback generations/commit), eras coexist, retire/rewrite machinery DELETED, active.json publish is the only switch; dir shape-guarded before any filesystem touch and a missing generation dir is RuntimeDenied, never an escaping OS error (healed both pre-existing battery failures incl. the environment-coupled unarmed row); sibling sweep install_gate layout derivation + install_selftest x2; landed Tools 600fcc5 CLEAR round 1 - the post-commit activate installed it LIVE, the first automatic catalog-era install; the era-deadlock is dead.

**Refs:** Tools adversary-gate/enforcement_runtime.py; runtime_loader.py; install_gate.py; artifacts gate_20261102-211103.md, gate_20261102-212901.md, gate_20261103-010523.md; EV-326 in gate_evidence.json.

---

## EV-327 - 2026-11-03 - Tools - gate-review BLOCK x3 + WARN (zip-back pipeline build)

**Caught:** three BLOCK rounds (10 findings, all CONFIRMED, all fixed RED-first) + one rebutted finding + a final WARN with 2 LOW open: battery inheriting the frozen git index; machine riders booked as author rebuttals; the unguarded .adversary config sink; a sha TOCTOU letting the executed command differ from the reviewed one; two byte-ranges for one sha (permanent paid-refusal loop on oversized configs); absent-at-review configs running unreviewed.

**Severity:** MEDIUM (unreviewed-command execution window; corrupted rebuttal attribution).

**Author's initial reaction:** CONFIRMED x10 - fixed RED-first every round; one factual rebuttal (consume-timing) accepted via --context, CLEAR 092821.

**Resolution:** landed Tools f94677c (WARN = LOW-only per the WARN-EVIDENCE law). Config read ONCE at payload time, one byte range across all three sha sites, appear/flip refuses, rider-vs-author separated, single scrub set, carried-guarded consume. Runtime not advanced (WARN is not unqualified CLEAR, EV-273) - next CLEAR carries it. 2 WARN LOWs queued.

**Refs:** artifacts gate_20261103-081420/-084620/-090647/-095245.md; test_verification_zipback.py (22 rows); EV-327 in gate_evidence.json.

---

## EV-328 - 2026-11-03 - repo-memory - gate-review BLOCK x3 (deferred-embed build)

**Caught:** three rounds on the backfill design - concurrent-backfill duplication; a topic-global sweep deleting other writers rows (doctrine is source-scoped); then the add+sweep architecture itself (mutual sweep deletion = total loss, backfill-vs-write lost update, source-topic cross-product deletes).

**Severity:** MEDIUM (row loss under the query path).

**Author's initial reaction:** CONFIRMED x6, fixed RED-first each round; round 3 forced the primitive swap.

**Resolution:** landed 979455f CLEAR - per-id table.update backfill (idempotent; the race class is structurally gone), lazy model import, zero-vector sentinel, deferred CLI default. Ledger write 10.1s -> 1.19s. Refs: gate_20261103-105220/-110109/-112331.md; EV-328 in gate_evidence.json.

<!-- EV appended 2026-11-03 21:03 UTC (observability gate catches, Tools 6b0a777) -->
- **EV-329** (MEDIUM, 2026-11-03, Tools@6b0a777) gate BLOCK x2, 7 findings CONFIRMED + fixed RED-first (json datetime crash; UTC/local date skew; byte-bound defeats incl. control-char 6:1 expansion; POSIX-failing pin; ambient kill-switch leak) -> CLEAR tier 2

<!-- EV appended 2026-11-03 late (ladder-config build arc, Tools) -->
- **EV-331** (MEDIUM+LOW x2, 2026-11-03, Tools ladder-config round 1 gate_20261103-220425) audit-lane multi-rung knob comma-joined into a garbage model id (audits dead-letter REJECTED -> push guard refuses); ladder show --json unreachable via argparse (nargs='*' cannot take an option); gate_selftest routing rows lose hermeticity once a real ladder.json exists. All 3 CONFIRMED, fixed RED-first (single-rung audit law; --json store_true + dispatch; suite-start ladder pin). Battery 22/22, 235/235, 97/97, 68/68.
- **EV-332** (MEDIUM, 2026-11-03, Tools install_selftest fixture) set-but-empty ADVERSARY_MODEL strip()'d into unset -> the harness's deterministic review-kill silently recovered into a REAL paid DeepInfra review that CLEARED a should-be-blocked fixture commit (94/97 vs 97/97 pristine). Fixed verbatim-set semantics; pinned by test_env_model_set_but_empty_stays_fail_closed.

<!-- EV appended 2026-11-06 (knowdit_chain tie-break gate rounds) -->
- **EV-348** (LOW x4, 2026-11-06, Nexusmill knowdit_chain tie-break) gate WARN x2, 4 findings CONFIRMED + fixed same session: (a) a new test could not fail - its pairs differed on `score`, which is compared before the bridge key, so it passed with PRECISE_MAX removed while the manifest claimed it pinned the cap; (b) the surface tie-break used finding_a/finding_b sizes, but candidates are built with ids = sorted(surfaces) so finding_a is always the LOWER-ID finding - the key ordered by id orientation and could demote a tighter surface below a looser one; (c) the manifest said 327 distinct rank positions while the code and test comments said 527 for the same measurement; (d) the manifest claimed a 'STRICT REFINEMENT' that is false for pairs the old key separated by project/id after a min() tie. All four remediated: the cap test now asserts the cap/score COUPLING and was PROVEN to fail at PRECISE_MAX=99; the key is min()-then-max() (orientation-independent, 0 violations); the stale figure corrected to 327; the refinement claim scoped to the measured data.

   <!-- EV appended 2026-11-06 (RSI classes-regen + fold arc, Nexusmill b514ed37) -->
   - **EV-349** (MEDIUM, 2026-11-06, Nexusmill RSI fold) confirmed-basis unit key repo:path:bug:sha over-merged distinct bugs (sha = reviewed SOURCE FILE, not the bug); reverted to the per-review-record key, edition twins deduped at membership level.
   - **EV-350** (MEDIUM, 2026-11-06, Nexusmill RSI ruleset) stored RSI-0015/0016 carried truncated confirmed_reviews ids from a pre-revert integrate; incident blocks re-derived from post-revert classes.
   - **EV-351** (MEDIUM, 2026-11-06, Nexusmill RSI regen) pg-group wholesale merge put a repo-memory dedup finding into blanket-exception-swallowing as CONFIRMED basis (false cross-repo evidence); row dropped + full 154-row audit pass (6 mis-fits total).
   - **EV-352** (MEDIUM, 2026-11-06, Nexusmill RSI regen) unvalidated-external-input gc narrowed below its own 59-incident basis; gc restored, rule text keeps the reviewer-accepted scope.
   - **EV-353** (MEDIUM, 2026-11-06, Nexusmill RSI regen) check-then-act basis carried proxy-probe + ordering defects, library-catalog carried a stale-config row; systematic audit dropped all six mis-fits.
   - **EV-354** (LOW, 2026-11-06, Nexusmill RSI ruleset) RSI-0015 evidence LIST desynced from incidents after re-derivation (evidence recycling); evidence synced len==count; commit b514ed37 cleared.
   - **EV-371** (2×MEDIUM + LOW + MEDIUM + LOW, 2026-11-09, Nexusmill ab3759c1 tranche C) two external BLOCK rounds on one staged diff caught five real fail-open defects: the session cap reserved no wall for the in-process fallback (slow-but-up server = recall broken), transport-success-with-zero-rows never fell open (LIVE for the unregistered `general` store in E:/repo-memory/_registry.json), the exhausted-budget floor could overrun its budget, the first-round fix conflated completed-but-empty with stalls (threshold sat BELOW the measured 4.7-4.9s warm session), and kw_words was dropped from the http merge (fast-path ranking non-equivalence). All five fixed RED-first (battery 33→38 green). Core proof: an ABSOLUTE fail-open guarantee is physically impossible under the 20s hook budget once the warm session costs 4.7-4.9s and the fallback ~13s — the landed design scopes the guarantee to fast failures (down-server probe) and labels the rest honestly (via=stall / via=http-empty), recoverable variants queued as an owner fork.
   - **EV-372** (MEDIUM ×2 + LOW ×2, 2026-11-09, Nexusmill 6f447397 F6) two BLOCK rounds on the resident-server store-write migration: a server-side tool failure still returns content, so `bool(res.content)` printed REPO_MEM_LOGGED with NO row (fixed: `_write_ok` reads isError); content-empty success double-wrote (fixed); hostile registry shape crashed past the CLI fallback (fixed); and the timeout-retry "duplicate row" MEDIUM was REBUTTED WITH EVIDENCE and accepted — writes are topic-keyed UPSERT (REPLACE), verified live via the twice-written EV-371 topic leaving exactly ONE row. First successful use of the gate's `run --context` rebuttal channel.
   - **EV-367** (MEDIUM, 2026-11-09, Tools gate transport) the streaming-accumulator defect MANIFESTED LIVE: two commit attempts returned outcome=incomplete with an IDENTICAL response sha (deterministic, not transient); `ADVERSARY_GATE_STREAM_OFF=1` completed the review — live-evidenced twice; FIXED 2026-11-10 - see the EV-367 RESOLVED entry below (salvage replay landed, Tools 50aea67; only the direct-capture deferral remains).
   - **EV-368** (LOW, 2026-11-09, Tools via the work-gate) the work-gate denied the session's own Tools edit on the fleet's first MULTI-REPO full item (spec.repo=work while the edit targeted Tools) — correct enforcement; fixed contract-true with a Tools-side spec (234ab57) + state repoint (work b8ed2e8); the multi-repo spec binding recorded as a follow-up design question.
   - **EV-369** (WARN + 6 BLOCK rounds, all real, 2026-11-09, Tools ec4b5ad + 25d8130 SCL build) rendered-bytes sha binding; the MAX_FILE_BYTES catalog cap (three silent commit refusals first misdiagnosed as the streaming defect); REMAINDER subparser cannot capture leading options; mixed-shape contract merge; intra-draft id collisions; partial-apply ordering; toplevel slug resolve; dropped-row content binding; the verdict classifier would have killed the batch lane after paying; verdict-suffix strip for --local; a vacuous estimate assertion (a fixture temp-dir name injected the asserted token into stdout).
   - **EV-370** (MEDIUM + LOWs, 2026-11-09, Tools 7bcf0cc slim ride) the first cut used OUT-edges (dependencies) as if importers — my own hub test passed for the wrong reason; the reviewer inverted the relation; silent no-import on parse failure now fails closed; removed paths (no index blob) never enter the blob-riding set. LAW: direction claims need a test that FAILS under inversion.
   - **EV-373** (MEDIUM ×4 + 12 agent-caught scaffold defects, 2026-11-09, work 4cdd83a4 first-contract-rows) three BLOCK rounds on the generated contract-test suite: broad hypothesis strategies false-failing both unconditional substance assertions; my own shape fix dropping the timestamps the VERIFY_ARTIFACT row requires (self-contradictory staged change); an annotated proving command that could not re-run verbatim. Agent-caught before any run — the suite had NEVER been executable: conftest/test_helper naming (21 ImportErrors), phantom gate path, the hook's exit-0 deny contract making every returncode assert blind or vacuous (fixed with a decision() payload parser), WORK_ROOT vs WORK_GATE_ROOT (tests silently ran against the REAL registry), pointer filename mirror mismatch, wrong state schema on both write and --verify shapes, positional @given binding trailing params (candidate became a "missing fixture"), unlink-before-create, cwd-dependent registry tests. Also surfaced honestly: the gate's substance measure counts UTF-16 code units (astral chars 2×, allow-side) — recorded for a future row, not silently absorbed. RED ladder: 21 collection errors → 13F/8P module-not-found → 11F deny-blind → 24 passed, twice.

## EV-374 GIT_DO_MSG_FILE rounds (2026-11-09, Nexusmill)
Empty per-lane message file silently committed as the generic label (the exact
misattribution class the feature kills) + UTF-16 msg file crashed past the refusal
(UnicodeDecodeError is a ValueError). Both fixed + live-probed; landed a7f380f7 CLEAR,
self-hosting its own message. See gate_20261109-075325.md.

## EV-375 mcp_reaper seven-round arc (2026-11-09, Nexusmill)
16 findings remediated RED-first (battery 14->32), zero rebuttals: dead self-protection
rail; order-dependent protected check; PID-cycle recursion; terminal/explorer kill-top
(two variants); bare-word markers claiming pytest processes; wrapper-age vs server-age;
ISO-7 timestamps -> epoch 0; live hosts walked past; PID-reuse TOCTOU; unknown-age as
old; live-user-session kills (both branches); taskkill exception terminating --loop.
OPEN (round 083406): _print_human KeyError on the fallback totals; orphan branch age
floor. Reaper live-proven (1.4GB freed) but UNCOMMITTED - owner decision pending.

   - **EV-379** (MEDIUM ×2, 2026-11-10, Tools 50aea67 rounds 4-5) the reviewer caught my scoped commit carrying another lane's UNCOMMITTED code (path-scoped helpers cannot split one file) AND my rebuttal asserting 'verbatim HEAD' on a false premise (0 occurrences in HEAD) - an influence attempt flagged as its own finding, correctly. Lanes separated; provenance now verified against git, never against a docstring's word. The same rounds surfaced the audit-verdict quoted-literal laundering class - docketed for nexusmill/audit-lane-verdict + the owner.
   - **EV-367 RESOLVED** (2026-11-10) the streaming defect: pre-terminal-EOF isolated by elimination; salvage replay fix landed (Tools 50aea67, live in the generation); direct capture deferred to the next recurrence (rare/conditional upstream); close honest-deferred (work d94da66).

   - **EV-380** (MEDIUM + LOW, 2026-11-10, Tools d14857b strict audit verdict) owner order "yes do the strict fix": the audit parser now honors ONLY a standalone final verdict line - an inline tail, even as the sole verdict, records BLOCK (the one shape a quoted staged literal can still produce). The review caught the fix's own fatal gap: the docstring claimed adjudication was the release while `_unshippable_audits` ignored the field, so every strict BLOCK would have been a PERMANENT push refusal - fixed and proven non-vacuous (adjudicated row releases; the same row without the field still blocks). Docstring rewritten to the single strict form. Credited on top of the parallel lane's audit-lane-verdict work.

## EV-400..434 commit-helper rounds (2026-11-10/11, fourteen review artifacts: fleet gate_20261110-232256 + docket rounds 234628, 000733, 002824, 005023, 020645, 025355, 040704, 042238, 063408, 074710, 084012, 090330; a docket-prose WARN rode 002908; EV-429 unused - numbering gap, reserved not issued; Nexusmill+fleet UNCOMMITTED at row time)
Forty-three findings across thirty-five rows - forty-two fixed test-first and reviewer-CONFIRMED plus EV-420's two agent-caught; EV-436's disposition is OWNER-ADJUDICATED (exit 0 + loud line kept, contract text amended) (final battery `junk/test_git_do_round_20261110.py` 16/16 fresh - T16 carries an agent-caught catch of the round-6 fix itself, T19 runs a root commit end to end, T22 pins the same-tree killer, T24 pins the round-17 reconcile-surfacing fix; real scratch repos, zero spend; count basis: EV-400..418 = 19 singles, EV-419 x3, EV-420 x2 [agent-caught], EV-422..425 x4, EV-426 x2, EV-427 x1, EV-428 x2, EV-430 x1, EV-431 x1, EV-432 x2, EV-433 x1, EV-434 x3, EV-435 x1, EV-436 x1; EV-421 is a recorded limitation row, not a catch). Origin: fleet's `_git_do.py` was the legacy `add -A` fork - transplanting the path-scoped helpers into fleet put Nexusmill's landed bytes under review and the review kept earning its cost, including on the fixes themselves - nine rounds converged on one architectural verdict: identity by INFERENCE is unsound under concurrency; rounds 5-8's forensics (tree, tree+parent, oldest, parent fallback) each had a sibling-contention counter-scenario, and round 9 replaced them all with identity by MARKER. The round-11 architecture then REMOVED auto-repair entirely (report-only defective path); the refit cut the repair-path tests T5/T6/T8-T10/T15/T17/T23, so the surviving suite is exactly the report-only contract at 15/15.
   - **EV-400** (MEDIUM) literal pathspec guarantee lost in the delegation seam - plain pathspecs re-armed glob magic in the driver's ls-files; a bracket-named file would sweep its glob twin (T1 RED: committed both; GREEN: literal only).
   - **EV-401** (MEDIUM) shared-index refresh clobbered a sibling lane's staged blob (v1 staged, v2 committed → refresh overwrote their entry). Per-file ownership guard now SKIPS differing blobs loudly (T2 RED: index held v2; GREEN: lane B's v1 intact).
   - **EV-402** (MEDIUM) an explicit `--msg-file` that was missing/empty silently committed under the generic label - the two drivers now share one contract: explicit = authoritative = refuse (T3 RED: rc=0 head moved; GREEN: rc=2 unmoved).
   - **EV-403** (MEDIUM, two layers) strict-locale decode crashed on a non-ASCII filename mid-run; the battery then caught the SECOND layer itself - `_finish`'s print() of the log crashed AFTER a landed commit, exit code lying. Both fixed (utf-8+replace on run(); stdout/stderr reconfigure like the driver's round-2 hardening). T4 RED: rc=1 crash; GREEN: committed verbatim rc=0.
   - **EV-404** (MEDIUM) integrity mismatch DETECTED but never REPAIRED - the tree-built-from-old-base commit silently reverts a parallel lane's landed work. The branch now repairs: reset --soft to actual_parent (their commit becomes HEAD, worktree/index untouched) + re-stage our files; REPAIR FAILED is loud. Honest boundary: the race is milliseconds by construction - T5 proves the repair SEQUENCE on a constructed bad commit; reachability is inspection-verified. **AMENDED same session (gate_20261110-234628 BLOCK finding 1 on the docket commit itself, CONFIRMED): the first repair cut was ITSELF defective** - reset --soft left the shared index holding phantom/stale entries for the parallel commit's files (scratch-index commits never inform the shared index), and the blind re-stage could clobber a sibling's staged blob (the EV-401 class again). REVISED: repair_integrity() extracted as a testable function - soft reset + THEIR files refreshed to HEAD's blob (independent staged blobs left alone loudly) + OUR files re-staged under the ownership guard; battery strengthened (T5 = the real function under a phantom-index choreography; T6 = sibling staged v1 + independent blob both survive); 6/6 GREEN. The gate refused the false remediation record before it could land - the docket law working on the docket itself.
   - **EV-405** (MEDIUM, 2026-11-11, round 3 on the revision) the revised integrity path computed `fail = True` (dead - finish ignores the flag) then returned repair_integrity()'s 0: a ROLLED-BACK run exited 0, a false success on the exact failure path the change handles. Fixed: exit 1 unconditionally, the log tells REPAIRED from REPAIR FAILED. Inspection-covered (the window is unreachable deterministically); T5 still proves the sequence.
   - **EV-406** (MEDIUM, 2026-11-11, round 3 on the revision) the first EV-401 skip cut misclassified the COMMON case - an unstaged worktree edit leaves the index at the base blob, so the refresh skipped it and left a staged REVERSAL of the just-landed commit for the next plain commit to replay. Fixed with repair_integrity's three-way discriminator (HEAD-equal: nothing; base-equal: refresh; neither: genuine sibling intent, left alone loudly). RED-first T7; T2's genuine-sibling case still passes. Battery 7/7.
   - **EV-407** (MEDIUM, 2026-11-11, round 4) root-commit parent race: `HEAD^ if base else None` suppressed the parent comparison on a fresh repo, so a window-race commit went undetected and REVERTED the sibling with exit 0. `_actual_parent()` compares the real parent whenever HEAD exists. T8.
   - **EV-408** (MEDIUM, 2026-11-11, round 4) repair_integrity(None) ran `reset --soft HEAD` - a no-op - while logging REPAIRED. Honest REPAIR UNAVAILABLE refusal instead. T9.
   - **EV-409** (MEDIUM, 2026-11-11, round 4) the repair refresh staged WORKTREE bytes (`--add --remove`), deleting/replacing index entries for content HEAD contains. `_stage_head_blob()` stages HEAD's exact mode+blob via `--cacheinfo`. T10.
   - **EV-410** (MEDIUM, 2026-11-11, round 4) the success-path refresh had the same defect - extracted as `reconcile_shared_index()` on `_stage_head_blob`; a sibling's unstaged edit can never become staged and a worktree deletion can never stage a deletion. T11.
   - **EV-411** (MEDIUM, 2026-11-11, round 4) the delegation seam always forwarded `--msg-file`, so EV-402's strictness turned the unset-env fallback into a false rc=2 refusal on the delegated path (same commit, two answers). The seam forwards the flag only when GIT_DO_MSG_FILE was set. T12. Also round 4's WARN on THIS docket (trace gate_20261111-002908): the section heading said EV-400..404/Five MEDIUMs while holding seven rows, and EV-404's row still described the dead first-cut fix - both fixed in place (stale-count class, EV-017/EV-067's own family).
   - **EV-412** (MEDIUM, 2026-11-11, round 5) the repair keyed on CURRENT HEAD - a sibling stacking a child on our commit made HEAD^ our own sha and the repair would reset TO the defective commit, displacing the sibling. REDESIGNED as verify_and_repair(): our sha captured the instant it lands; a child on a GOOD commit is SUCCESS; a defective commit is repaired via its OWN parent (delegating to repair_integrity) with displaced children named loudly. T13.
   - **EV-413** (MEDIUM, 2026-11-11, round 5) a path our commit DELETED kept its stale index entry (nothing in HEAD to stage) and the next plain commit resurrected it. Deletion branch: stale entry removed via `rm --cached`; a sibling's independent blob left alone loudly. T14.
   - **EV-414** (MEDIUM, 2026-11-11, round 5) the repair's parallel-commit refresh had the same deletion hole. Same branch in repair_integrity. T15.
   - **EV-415** (MEDIUM, 2026-11-11, round 6) `ours` captured by a bare HEAD read - a sibling landing first made the repair DELETE THEIR commit (and the displaced log was empty). Fixed as find_ours(): tree+parent identity inside the window; the battery then caught the residual itself (an EMPTY sibling shares its parent's tree - tree-only matching still grabbed it) and the final form pins the ambiguity in T16.
   - **EV-416** (MEDIUM, 2026-11-11, round 6) `git rm --cached` without -f refuses exactly the target case (index differs from HEAD and worktree) - the stale entry survived and resurrection remained possible. `update-index --force-remove` (plumbing, unconditional, our discriminator already proved staleness). T14.
   - **EV-417** (MEDIUM path-dependent, 2026-11-11, round 6) `git rm` takes GLOB pathspecs - the literal-pathspec class EV-400 killed on staging was alive on removal (data[1].py would strip a sibling's data1.py entry). Killed by the same --force-remove change (literal paths by contract).
   - **EV-418** (LOW, 2026-11-11, round 6) the repair re-stage dropped a sibling's staged blob when the worktree file was absent (want=None skipped the ownership guard). Absent-worktree now branches deliberately: stale base blob removed, independent blob left alone loudly. T17.
   - **EV-419** (MEDIUM×2 + LOW, 2026-11-11, round 7) the KILL: the tree+parent find_ours could only match an ALREADY-CORRECT commit - the defective one (parent = the sibling that landed in the window) was unfindable, so the repair was unreachable for its target race, and T13 missed it by calling repair_integrity directly. Redesigned: OLDEST tree-match in the window; T18 composes find_ours+verify_and_repair. Plus the root-commit gap ('None..<sha>' range - never identified, never notarized; T19 runs it end to end) and hash-object --path for clean-filter comparability.
   - **EV-420** (agent-caught, 2026-11-11, round 7) `rev-parse HEAD` on an UNBORN repo echoes 'HEAD' to stdout at rc=128, and TWO sites took the echo as truthy via `stdout.strip() or None` - base (scratch ran `read-tree HEAD`, failing every first commit) and the round-5 now_head re-check (root path refused 'HEAD MOVED (none -> HEAD)'). Both honor the returncode now; the unborn scratch read-tree is skipped. Ground truth: junk/t19_repro.py.
   - **EV-421** (recorded limitation, 2026-11-11, NOT silently absorbed) scratch `update-index` stores RAW worktree bytes while `git add` applies clean filters - on a CRLF-converting repo a content-identical shared-index entry is classified 'independent' and left (loud, harmless). Proper fix (hash-object --path + --cacheinfo at scratch-build time) queued for the next helper tranche. T19 asserts the design contract with the limitation named.
   - **EV-422** (MEDIUM, 2026-11-11, round 8) `ls-tree HEAD -- <f>` takes GLOB magic - the literal-pathspec class's THIRD site: a bracket-named file would steal its twin's blob under its own path via --cacheinfo. :(literal) prefix. T20.
   - **EV-423** (MEDIUM, 2026-11-11, round 8) a multi-line ls-tree listing raised ValueError INSIDE the post-commit reconcile - a landed commit left unnotarized with a half-reconciled index. First-line parse (literal matches at most one; defensive against malformed listings). 
   - **EV-424** (MEDIUM conditional, 2026-11-11, round 8) a hook chain modifying the inherited index makes OUR commit's tree differ from the reviewed tree - tree-matching then claimed 'no commit landed' for a commit that EXISTS. Parent-fallback pass (our parent is the pre-commit HEAD, unique on the branch); verify_and_repair repairs the drifted tree. T21. [SUPERSEDED by EV-426: the parent-fallback is the sibling-deleting mechanism under contention; final form is identity by MARKER + report-only defective path (EV-430/EV-431 round-12 rows carry the final state).]
   - **EV-425** (LOW, 2026-11-11, round 8) the driver's default fallback label disagreed with _git_do's ('chore: scoped update' vs 'chore: update') - same unset-env commit, two labels. Shared label adopted. T12.
   - **EV-426** (MEDIUM×2, 2026-11-11, round 9 - the architectural verdict) the parent-fallback matched the SIBLING's commit (parent=base) and the repair would reset to base, DELETING the sibling's landed work under a REPAIRED log; the oldest-tree-match bound the verdict to a byte-identical sibling while the hook-drifted commit of ours stayed HEAD unnotarized under SUCCESS. Nine rounds of forensics (tree, tree+parent, oldest, parent fallback) are unsound by construction under concurrency. FINAL: identity by MARKER - the driver mints fleet-capture-<uuid4> per run, embeds it as a Fleet-Run-Capture trailer, find_ours resolves by `log --grep`; no sibling can carry it, the trailer doubles as run provenance. T16 composed; T22 pins the same-tree killer.
   - **EV-427** (MEDIUM, 2026-11-11, round 10) the repair's re-stage tested the index blob against the WORKTREE hash - the NORMAL unstaged-edit shape (index at base, worktree at our content) was misclassified as a sibling's intent and skipped, while the run logged 'ours re-staged'. Three-way discriminator against the base blob now (stale re-stages, independent skips loudly). T23.
   - **EV-428** (LOWx2, 2026-11-11, round 10) write-tree's rc was discarded (an empty expected_tree would classify every good commit defective and reset it away - now checked, refuse before commit); find_ours grepped only HEAD's history (a rewritten trailer or moved refs left 'no commit landed' for an existing commit - now --all, with an honest inspect-and-notarize message).
   - **EV-430** (MEDIUM, 2026-11-11, round 12) the stacked-success path ran `record` with no commit argument - the notary keys on HEAD (the SIBLING's commit), so OURS went unnotarized under an exit-0 success. The stacked line now states the notarization gap loudly and names the manual follow-up; the notary's keying is docketed as a Tools-side boundary question.
   - **EV-431** (informational, 2026-11-11, round 12) the root-commit recovery recipe printed invalid commands (`git revert` on a root, `reset --hard none`). Now branches on ours_parent_sha: root gets `git update-ref -d HEAD`. The battery also caught a mixed single-% TypeError in the same block (header and recovery formatted separately now).
   - **EV-432** (MEDIUM + LOW, 2026-11-11, round 13) reconcile_shared_index was only reachable from the ok branch - every failed branch left pre-commit blobs staged for landed files, so the next plain commit silently REVERTED the lane's work (a regression vs pre-change unconditional refresh); and a FAILED refresh only logged while the run exited 0. Fixed: reconcile on every exit (EXCEPT the ancestry shape, refined in EV-434), failures flip fail.
   - **EV-433** (MEDIUM, 2026-11-11, round 13) RECURRENCE of EV-430 - the round-12 fix was log-only and record still ran: on the stacked-success path `record` keyed on HEAD (the SIBLING's commit) so ours went unnotarized under an exit-0. FINAL fix: record SKIPPED entirely on the stacked path with the loud notarization-gap line; the round-15 exit-code contradiction resolved to exit 0 + loud line.
   - **EV-434** (MEDIUM×2 + LOW, 2026-11-11, round 16) (1) the deletion-branch removal failure did not propagate to reconcile's clean flag; (2) the ancestry-failure path said 'NOT reconciling' while main() reconciled against exactly that wrong HEAD on any non-ok outcome - now a distinct failed-no-reconcile outcome that main honors; (3) verify_and_repair's docstring still documented the removed 'repaired' outcome - rewritten to the four-outcome contract.
   - **EV-435** (MEDIUM, 2026-11-11, round 17) verify_and_repair discarded reconcile_shared_index's return on the ok path - a failed shared-index refresh was reported as SUCCESS (exit 0) while the index still held pre-commit blobs; the next plain commit would silently revert the just-committed files. Fixed: failed reconcile sets the run fail flag (exit 1) + a COMMIT RECONCILE FAILURE line with the manual cacheinfo recipe; the commit stands and record still runs when ours is HEAD. T24 added (16/16; RED-proven against a reverted-fix twin).
   - **EV-436** (LOW, 2026-11-11, round 17) ok-no-notary exits 0 for an unnotarized commit, contradicting the file's own F3 invariant. ADJUDICATED by OWNER RULING 2026-11-11: exit 0 + loud line STANDS (exit 1 would make callers retry into duplicate commits); the F3 comment and _git_do.py's 'every driver commit is notarized' claim now state the sibling-is-HEAD exception instead of overclaiming.
   - **EV-437** (MEDIUM, 2026-11-11, health-service arming sync) the G6 guard's bare-directory detection made a resolving doc dir a target while an UNRESOLVED bare operand stayed invisible - one doc target exempted a search whose other bare operand named a code dir reached via the command's own cd. False-negative bypass of the guard's own fail-closed law. Fixed at canonical (Tools 545a09d): ambiguous bare operand DENIES both exemptions, uniform with the two existing fail-closed sites; verdict rows T1-T3 RED-first.
   - **EV-438** (LOW, 2026-11-11, same round) mark hook error-flag string truthiness ([bool]"false" = TRUE) skipped the release marker on a successful skill response. Strict typing across all THREE sibling flag fields (Tools 545a09d); rows T4-T6.
   - **EV-439** (LOW, 2026-11-11, round 122319) heredoc print-and-exit broke on launcher version-selector flags (py -3 --version denied). ROUND 27 fix: selectors neutral, one genuine print flag required, selector alone still denies (Tools 94d69fb; 174/176 RED, 176/176 GREEN).
   - **EV-440** (MEDIUM, 2026-11-11, round 122319) heredoc c-cluster not command-position-gated denies the grep-pattern idiom. ADJUDICATED not fixed: pinned accepted_fp row; command-position gating would reopen the sudo-wrapped must-deny class (HONEST LIMIT: structurally inseparable without a bash parser). Adjudication comment now sits at the cMatch site.
   - **EV-441** (REFUTED, 2026-11-11, round 123944) claim that EV-437 broke the -e search idiom. Refuted by execution (five probes, all ALLOW): bare -e falls to the value-flags block and its value is consumed. Pinned as detector row test_e_flag_value_consumed_search_idiom_allows (Tools 05e494c).
   - **EV-442** (REFUTED, 2026-11-11, round 124555) claim that the heredoc name regex matches pytest. Refuted by execution + pinned allow_pytest row (176/176): the name group tops out at py+one letter, the lookahead then fails, mid-token starts excluded.
   - **EV-443** (OPEN - routed, 2026-11-11, rounds 124555/124919) the mark hook's release/error logic assumes tool_response shapes never captured from ZCode (string responses skip error checks; arrays never descended; LIVE INCIDENT: two Skill(jcodemunch) invocations wrote no marker, G6 denied code reads all session). Root cause undetermined (mid-session hook registration vs response shape); needs payload capture before any fix - blind relaxation would reopen the four deliberate strict-signal rounds. This class BLOCKed the health-service arming sync through six gate rounds.
   - **EV-444** (incident, 2026-11-11) Tools' untracked OLD _git_do.py (no GIT_DO_MSG_FILE, no delegation) read the shared _commit_msg.txt slot a parallel EV-367 lane owned - both of this session's Tools commits (545a09d, 94d69fb) landed with the OTHER lane's message. Contents+notarization correct; commits UNPUSHED; agent rewrites denied by design - owner reword owed. Root fix: sync or remove the stale root helper copy.
   - **EV-445..EV-458** (2026-11-11, the helper-hardening rounds 18-30, fourteen rows - full text in gate_evidence.json): the fleet transplant of the hardened helpers put _git_do.py's direct path under review and FOURTEEN consecutive rounds followed, each round examining new bytes. The load-bearing catches: the direct path lacked the driver's entire verdict architecture (HEAD-moved guard, marker identity, parent_ok, ancestry, notary skip - EV-445); the round-19 parent key made parent_ok STRUCTURALLY DEAD (EV-448, fixed by the round-25 oldest-match EV-453) while the same-second replay tie was chased across EV-450..EV-452, incl. the reflog NEWEST-vs-OLDEST-occurrence keying defect of EV-452; a cherry-pick replay of a DANGLING original shadowed the identity (EV-455); the round-26 fsck fallback copied the DRIVER's run(repo,...) shape into the REPO-constant module - NameError before landed_commit=True, silent-revert shape (EV-454, T35); the round-28 manifest write CLOBBERED the pre-existing bug-mode review row (EV-456, additive-modes restored). PROCESS record: Nexusmill .colibri_reviews/_git_do__process__1220fb29.md - three rules (port the mature twin's architecture wholesale; twin pairs need a parity mechanism; 3 gate rounds without CLEAR escalate to a colibri process review, owner order 2026-11-11, to be enforced mechanically by the R6 slice-1 counter). Zero findings rebutted in rounds 21-30; two reviewer premises corrected against the bytes (EV-447's restore claim, EV-446's base_head claim stands).
   - **EV-459** (MEDIUM, 2026-11-11, fleet round 1) PRE-EXISTING sweep-window hole: the 'files you did not name' guard evaluated a staged list captured BEFORE the gated write-tree, so a sibling's concurrent add in that window landed inside gated_tree and the commit swept the foreign file under this lane's message. Fleet transplant PARKED (Nexusmill 4e1bac9e carried the same shape). SUPERSEDED: the scratch-index rewrite (Nexusmill 1d1b7b0e) removes the shared-index staging entirely.
   - **EV-460** (MEDIUM, 2026-11-11, round 32) the two-observation guard still left a TOCTOU window (any check-then-act observation carries one). WINDOW-FREE FIX DESIGNED: diff the gated tree against HEAD's tree - uncovered delta paths are foreign regardless of when staged. Landed as Nexusmill 0703817a, then SUPERSEDED by the rewrite (the committed tree is now a frozen object; 1d1b7b0e).
   - **EV-461** (LOW, 2026-11-11, round 38) the pre-gate stale-tree refuse was TOO BROAD for the covered-delta no-op: false-refuse exit 2 where the old code exited 0. Fail-closed, no data loss. The delta-fully-covered fix was designed, then SUPERSEDED by the rewrite (the no-op is judged on fixed objects).
   - **EV-462** (MEDIUM+LOW, 2026-11-11, round 42) the never-observed cleanup guard skipped restoring a named path with a STAGED DELETION (the deletion stayed staged for the next plain commit to sweep the file from the repo); fixed by disjoint enumeration. PARKED (rounds 42-43 bytes uncommitted); SUPERSEDED by the rewrite.
   - **EV-463** (MEDIUM+3LOW, 2026-11-11, rounds 42-43) the round-40 restructure broke the gated_tree-None restore path (claimed a restore that stopped happening), plus no-op notarization-report and unborn-base shapes. Fixed ON DISK but PARKED uncommitted; SUPERSEDED by the rewrite (that cleanup machinery is deleted with the architecture).
   - **EV-464** (health-service lane, 2026-11-11/12) that lane's own round-1 row: 9 findings (8 fixed, 1 rebutted with vendor-sync evidence) plus a self-caught mute-file shape defect; status CLOSED - gate-warn fixed (Tools 9b70490 + NM 9232f02f), rider B LANDED f4bbfe8 (per the machine row, verified 2026-11-12)s own lane's commit, carried in this tranche because both parked together.
   - **EV-465** (MEDIUM+LOW, 2026-11-12, rewrite round 1) the scratch-index rewrite's first review caught the reconcile set carrying a raw DIRECTORY string: deletions under a named dir never fired the engine's deletion branch (the stale entry resurrected on the next plain commit) and the same string fed cacheinfo a 040000 tree entry (exit 1). T49 RED-first pinned both symptoms; fix = frozen-tree plus base-tree named-area FILES. LOW temp-dir leak disposed on the failure raises. Remediated in Nexusmill 1d1b7b0e (round 3 CLEAR).
   - **EV-466** (LOW x3, 2026-11-12, rewrite round 2) WARN round: the advisory-strict shared-index guard misattributed its refusal message; the docstring invariant was overstated (write-tree cache-tree bookkeeping); the unborn no-op spent a paid gate on a guaranteed-failing commit. All addressed (accurate message and docstring; entry-level invariant; the empty-ours-delta no-op covers the unborn shape). Remediated in Nexusmill 1d1b7b0e.
   - **EV-467** (MEDIUM x2 + LOW x5, 2026-11-12, fleet transplant + fix tranche) the fleet gate caught the pre-rewrite validation guards glob-reading bracket names (ls-files), the silent ignored-under-directory skip, and disputed check-ignore semantics; fixing them exposed the driver's rev-parse echo-trap (HEAD:<path> echoes at rc=0 for missing bracket paths). All settled by measurement - T50/T52 RED->GREEN, T53 executes the exact disputed shape and refutes the pattern-claim, and the warning now uses the pattern-free set-difference construction. Remediated in Nexusmill fbe3e10b after the colibri process review (pass2); the byte-identical valve commit was dedup-replayed by the gate, so the preferred construction shipped.
   - **EV-468** (MEDIUM, 2026-11-12, work-repo registration) the pre-commit gate caught the freshly written coordination spec mandating kind-FIRST session ids (<kind>-<timestamp>-...) while arbitration ran lexicographic string-min: string order would sort by KIND PREFIX before any timestamp, so a younger local-... agent would beat an older zcode-... session, contradicting the owner's oldest-session-id-wins directive for exactly the cross-agent case the item solves. Remediated before landing: canonical timestamp-leading form <timestamp>-<kind>-<disambiguator> + CLI normalization of the grounding front id; re-commit gate CLEAR (work f252bc8).
   - **EV-478** (1 HIGH + 21 MEDIUM + 10 LOW, 2026-11-12, 9-round workitem arc; per-round derived - the original r1-r5 figure was itself miscounted and is corrected by the amendment) the new cross-agent coordination module was 58/58 test-green and live-verified on Postgres while STILL collecting real findings every round - the reviews audit stated contracts (comments, honesty flags, aggregates), not just logic: verdict-from-pre-publish-snapshot, loser-heartbeat backdoor, aggregates dropping the truncated flag, a REFUTED oldest-kept premise that exposed the real 200 clamp, and finally the process artifact itself (manifest bound to pre-fix sha). Rounds 1-4 remediated RED-first; the 3-round law fired at 4, the process review's single sanctioned re-attempt BLOCKed at 5, and the Tools tranche PARKED on disk (work e404bbb) awaiting the owner. Rules PR-1..PR-4 banked. AMENDED: the owner-ordered process-review landing ran rounds 6-9 (4 more BLOCKs - incomplete mandate executions, the spec-sha binding, the ledger's CLEAN rows false again closed by a battery-pinned single-exit restructure, and finally a claim-verdict contradiction); the round-8 declaration parked it unconditionally at round 9 with battery 69/69. The 9-round monotone-severity-yet-new-material-every-round arc is the strongest evidence in this docket that a review loop without a valve cannot converge by fixing.
   - **EV-486** (HIGH, 2026-11-13, data-loss arc round 1) T63: with HEAD present and the shared index file ABSENT, the CAS installed an EMPTY scratch as the index - every other tracked file became a staged deletion the next plain commit would carry out. Fixed: seed from HEAD's tree under the index lock (scratch-built, os.replace - git refuses to write an index under its own lock); failed seed refuses. Nexusmill b8d3c989.
   - **EV-487** (MEDIUM, round 1) T64: the path-existence guard used ls-files (the SHARED INDEX) as its discriminator - a git-rm-staged deletion (or a missing index) matched nothing and legitimate deletion commits were refused. Fixed: ls-tree HEAD fallback; tracked-ness in HEAD governs. b8d3c989.
   - **EV-488** (LOW, round 1) the twin tools/git_do_only.py had the same defect (expand_paths never fell back to HEAD); same doctrine fix in both entry points. b8d3c989.
   - **EV-489** (HIGH x2, round 2, kimi failover) T65: the HEAD fallback ADMITTED a deletion commit with the index ABSENT while the reconcile's deletion branch (gated on the path existing in the index) skipped - no index ever seeded, exit 0, and the next plain commit mass-deletes every tracked file. Fixed: reconcile seeds from HEAD's tree BEFORE the per-file loop whenever the index is absent. b8d3c989.
   - **EV-490** (MEDIUM + execution catch, round 3) the read-tree seed was UNLOCKED (a sibling git add between check and seed silently destroyed); locking it exposed that git refuses to write an index under its own lock - found by EXECUTION. Fixed: lock + re-check under it + scratch build + os.replace (rename-shaped, the CAS pattern). b8d3c989.
   - **EV-491** (LOW, round 4, MiMo thinking-on) T66: expand_paths applied the HEAD fallback whole-set, not per-spec - a mixed named set silently dropped the deletion. Fixed: per-spec, unioned. b8d3c989.
   - **EV-492** (MEDIUM, round 6 - found by the review of the process artifact itself) T67: the per-spec fix still missed a SINGLE directory spec (ls-files -- docs/ returns docs/a.md so the nothing-matched guard skipped); a git-rm'd docs/b.md was dropped. Fixed: HEAD's tree for the spec ALWAYS unioned in. b8d3c989.
   - **EV-493** (MEDIUM, round 7) T68: the unconditional HEAD union swept deliberately-untracked GITIGNORED files' worktree bytes into the commit and suppressed the GITIGNORED warning - the founding sin this tool family exists to prevent. Fixed: union restricted to worktree-absent paths. b8d3c989.
   - **EV-494** (MEDIUM, round 8) T69: the worktree-absent restriction was the WRONG discriminator - with the index ABSENT a tracked+present file was dropped (false success, twin-parity break). Final shape: a HEAD path joins when no index exists at all (HEAD governs) OR an existing index lacks it AND the worktree lacks it; all four expand_paths cases pinned simultaneously. b8d3c989.
   - **EV-495** (LOW, round 9) comment accuracy: the docstring asserted TRACKED-NESS IN HEAD is the discriminator more broadly than implemented (an ignored worktree-present HEAD path is excluded by design when an index exists). Reworded to the two-branch discriminator; comment-only, battery 60/60 re-run. b8d3c989.
   - **EV-496** (LOW, round 10) the process artifact's header certified 57/57 'at these bytes' against the round-9 note's 60/60 - contradictory certification of the same staged state. Fixed: 57/57 marked as what the round-5 pass consulted, 60/60 as final. b8d3c989.
   - **EV-497** (LOW, uncertain reading, round 10) the docstring claimed 'the commit's own scope check still decides what is actually staged' - no scope check exists in this twin; a future edit could rely on a check that will not fire. Reworded to the real bounds (per-spec pathspecs + the F5 reserved-PATH filter; the scope REFUSAL _covered lives in _git_do.py). b8d3c989.
   - **EV-498** (LOW, round 10) the artifact's defect tally double-counted (Verdict 'five' + SIXTH/SEVENTH while item 5 bundles T66-T69 - the record supported 5, 6, or 7 equally). Fixed: Verdict dates its 'five'; the commit message's numbered list (nine findings) is canonical. The round-10 review verified NO logic/race/data-safety/parity/contract defect survived in the staged code. b8d3c989.
   - **EV-499** (LOW, 2026-11-13, fleet transplant round 1) caught reviewing the TRANSPLANT of b8d3c989 (a diff base the NM reviews never exercised): the F5 --msg-file reservation in tools/git_do_only.py compared the caller's spelling case-sensitively while _git_do.py's _covered is case-insensitive - a case-variant msg-file inside the repo plus a covering pathspec let the real _commit_msg.txt ride into the commit it authored. Fixed RED-first (T70) in Nexusmill 33de163c; battery 61/61. The twin's not-case-insensitive filter is now docketed law: TRANSPLANT REVIEWS CATCH WHAT SAME-BASE REVIEWS CANNOT.
   - **EV-501** (LOW, 2026-11-13, fleet-transplant follow-on arc) fleet gate_20261113-070002 f1. Fixed: rule-based --no-index judgement + ls-tree HEAD tracked-ness as the discriminator (fleet transplant round 1; T71). 753bc7da.
   - **EV-502** (LOW, 2026-11-13, fleet-transplant follow-on arc) fleet 070002 f2. Fixed: the driver log is a refused reserved path (F5 parity) (fleet transplant round 1; T72). 753bc7da.
   - **EV-503** (LOW, 2026-11-13, fleet-transplant follow-on arc) fleet 070002 f3. Fixed: the twin's OSError guard shape ported (exit 2 with the error line) (fleet transplant round 1; T73). 753bc7da.
   - **EV-504** (LOW, 2026-11-13, fleet-transplant follow-on arc) gate_20261113-071703 f1. Fixed: reserved compares case-insensitively (fleet round 2; T74). 753bc7da.
   - **EV-505** (LOW, 2026-11-13, fleet-transplant follow-on arc) 071703 f2. Fixed: verify() nets both engine calls and finishes through the driver (fleet round 2; T75). 753bc7da.
   - **EV-506** (LOW, 2026-11-13, fleet-transplant follow-on arc) 071703 f3. Fixed: both logs reserved in BOTH files (refusal in _git_do.py, filter in git_do_only.py) (fleet round 2). 753bc7da.
   - **EV-507** (MEDIUM, 2026-11-13, fleet-transplant follow-on arc) gate_20261113-073221 f1. Fixed: EVERY reserved-name compare lowercases both sides (both filter sites) (fleet round 3 (the 3-round stop); T76). 753bc7da.
   - **EV-508** (MEDIUM, 2026-11-13, fleet-transplant follow-on arc) gate_20261113-102838 (valve round 1). Fixed: case-insensitive membership test against the tree listing (valve round 1; T77). 753bc7da.
   - **EV-509** (PROCESS, 2026-11-13, fleet-transplant follow-on arc) valve mechanics. Fixed: artifact renamed to the exact-stem convention (_git_do__process__...) (valve mechanics, 2026-11-13). 753bc7da.

   (Note: the summary line above covers the original helper-tranche rows; the EV-437..EV-444 rows appended 2026-11-11 are the health-service arming session and are not counted in it.)

   <!-- EV appended 2026-11-13 (RSI pass #4, Nexusmill notary race) -->
   - **EV-500** (LOW, 2026-11-13, Nexusmill notary layer) sibling-landing-during-record race orphaned the CLEAR note for docs commit a3980d8c; manual record cannot bind (clearance consumed, fail-closed). Commit is genuinely gate-cleared; auditor flag = documented false positive. Structural fix owed: record must pin the sha it notarizes.

   <!-- EV appended 2026-11-16 (fleet all-jcodemunch arc + jcm contaminated-set residue + audit refutation) -->
   - **EV-536** (HIGH, 2026-11-16, fleet jcm arc round 1) the target path was inserted by BOTH _invoke and _run_with_protocol - duplicated in every CLI argv; the prefix-shaped test assertion passed with the duplicate and the reviewer named the weakness. Fixed at the root (one insertion owner), exact-argv + count==1 verdict-named rows 4 RED->GREEN, live proof through the REAL tool entry point. fleet 0954f0f.
   - **EV-537** (MEDIUM, 2026-11-16, fleet jcm arc round 2, valve) the grep ban matched the RAW string - g""rep / g^rep / g`rep execute as grep under shell=True and evaded it (the integration row proved execution); the comment overclaimed. Fixed: escape-layer normalization before matching, 7 RED->GREEN, comment states the residual class (dynamic construction). fleet 0954f0f.
   - **EV-538** (MEDIUM as filed - REFUTED, 2026-11-16, fleet jcm arc round 3) claimed re.escape does not escape spaces on 3.7+ so multi-word bans never match and the battery must be red. FALSE on the actual runtime (3.12.10: re.escape('sed -n') == 'sed\\ \\-n'; 0x20 is in _special_chars_map); the named rows pass fresh. The reviewer noticed the contradiction with 818/0 and sided against the measurement. Construction rewritten to whitespace-split join anyway - clarity hardening, NOT a fix (G11). fleet 0954f0f.
   - **EV-539** (MEDIUM, 2026-11-16, jcodemunch-mcp FOREIGN RESIDUE, UNREMEDIATED) _verify_chain_mac stamp-gate fail-open: a forged note with a garbage mac and an omitted mac_key_created skips the MAC check when a local key exists. Surfaced because the jcm local _git_do.py (known add -A defect) staged all 15 dirty files into the review; the scoped NM engine committed only the tranche (4e5b579). The arming lane owns the fix; owner notified. gate_20261116-004118.
   - **EV-540** (MEDIUM, 2026-11-16, jcodemunch-mcp FOREIGN RESIDUE, UNREMEDIATED) the zcode_jcm_guard.ps1 relative-after-cd exemption was removed without a stated reason - 'cd <repo> && rg TODO ./' from an outside cwd is allowed again. Same contaminated-set disposition as EV-539; owner notified. gate_20261116-004118.
   - **EV-541** (LOW as filed - REFUTED, 2026-11-16, jcodemunch-mcp sampled audit) the recurring WARNING (audit 20261020-213345): the Skill matcher fires zcode_jcm_mark.ps1 on every skill, allegedly releasing the G6 guard. The script v2 EXPLICITLY filters ($tail -ne "jcodemunch" -> exit 0) - only Skill(jcodemunch) marks; the finding's own condition is false against the bytes. Verified-stale, no change made.
   - **EV-542** (HIGH, 2026-11-16, fleet run 70f13b27fb) the builder's patch-as-prose (*** Begin Patch instead of submit_patch) left the gate with no bytes; the run closed without a commit - the third prose-emission variant. Harness salvage landed (owner go): byte-identical conversion (CRLF preserved), plan-validated dispatch task_id, fail-closed narrowness, 13 RED-first rows, battery 831/0. Shapes: *** / --- Begin Patch blocks, fenced and bare unified diffs; the real-ToolNode integration records state[patch] and moves the floor to the tester. fleet 3e99866. Law: a rule the model can ignore is not enforcement.
   - **EV-543** (MEDIUM, 2026-11-16, fleet smoke-hardening round 1) the new ban_regex loop matched the RAW command - c""at / ca^t quote/caret obfuscation evaded it (the same class the tranche was fixing). Fixed: match the normalized command; 3 RED rows. fleet 95688ab.
   - **EV-544** (MEDIUM, 2026-11-16, fleet smoke-hardening round 2) the interpreter ban missed py -c (Windows launcher), python3 -c, and python -u -c (mid-flags). Fixed: py/python<digits>/.exe + intermediate-flag shapes; 3 RED rows. fleet 95688ab.
   - **EV-545** (LOW, 2026-11-16, fleet smoke-hardening round 2) the shell-read ban matched English words anywhere - git commit -m "type hints" refused. Fixed: command-head anchoring (segment start / after | ; &, optional path prefix); 2 RED rows. fleet 95688ab.
   - **EV-546** (MEDIUM, 2026-11-16, fleet patch-boundary round 1) the worktree salvage diff omitted UNTRACKED new files (git diff HEAD) - an incomplete patch could CLEAR. Fixed: intent-to-add before diffing; Add File shape proven to apply. fleet e0b7ead.
   - **EV-547** (MEDIUM, 2026-11-16, fleet patch-boundary tier 1) submit_patch validation accepts 'diff --git ' alone (no ---/+++/@@) - malformed diffs recorded; tier 2 cleared-unedited (model variance), the finding is REAL. Fix queued behind the running consultation build (mid-run commit would race the builder). fleet e0b7ead; fix to follow.


## EV-577..579 - 2026-11-21/26 - Nexusmill - windows-rsi-genome (3 gate-BLOCK rounds + real-seed e2e catch)

Real catches in the genome build forced into remediation, same session (Nexusmill 2dbc9b3d, 3 BLOCK rounds / 17 findings, and the e91b9b66 2026-11-26 real-seed e2e fix):
   - **EV-577** (HIGH + MEDIUM x5, gate round 1) six fail-open defects: defect check never failed, Layer B ledger disabled, unrestricted-bash lock single-key-only, promote skipped lock check + ignored live_dir, spend cap unenforced, duplicate seed ids. All fixed + 4 RED tests.
   - **EV-578** (HIGH + MEDIUM x4, gate round 2) five defects introduced by the round-1 fixes: empty-diff comment/code contradiction, SKILL_GATE_OFF literal-'1' match, fail_closed whitespace-only match, English words as defect indicators, unittest.main() guard before regression classes. All fixed + 4 RED tests.
   - **EV-579** (HIGH + MEDIUM x4 + LOW + MEDIUM, gate round 3 + real-seed e2e) six fail-open/incomplete-path defects plus the first actual real-seed probe crash: cp1252 decoding of opencode.exe UTF-8 output killed the subprocess reader thread (None stdout/stderr -> TypeError) after ~191s, missed by all 26 unit tests. Fixed with decode_child_output() bytes->UTF-8 errors='replace'; RED 3 fail -> GREEN 29 pass; e91b9b66 gate CLEAR + notarized.


## EV-596 - 2026-12-01 - Nexusmill - arcbox fan-control script (2 gate-BLOCK rounds, 4 MEDIUM)

A new set-fans-curve.sh (CPU_OPT fan on the nct6799's own Smart Fan IV curve, pump pinned full) was BLOCKED twice. Every finding was real; none was disputed. The second round is the notable part: **both of its findings lived in the code written to close the first round** - the remediation introduced fresh defects, the exact pattern G41 exists for.

   - **Round 1 (gate_20261201-074806).** (a) A duty clamp of 1..255 silently accepted duties 1-55, which sit BELOW the stall floor the script's own header documents - a plausible config edit would have reintroduced the audible on/off cycling the owner had explicitly forbidden ("the fan should never be at zero, that will just promote an off on off on"). (b) Curve validation ran AFTER `pwm2_enable=1` and after the first table writes, so a malformed curve exited leaving the channel in manual at a stale duty with nothing regulating the CPU.
   - **Round 2 (gate_20261201-075028), both in round 1's own fix.** (c) `PUMP_DUTY` was validated by nothing at all: a bad value either aborted under `set -e` before the CPU curve was applied, or silently under-drove an AIO pump. (d) The new validator accepted leading-zero integers - `08:70` passes a numeric test, then `$((08 * 1000))` is a fatal bash arithmetic error AFTER `enable=1`, reaching the same unregulated-manual end state as (b) by a different route.
   - **Resolution.** The whole curve AND the pump duty are now validated up front and fail closed before any chip write; duties below the measured stall floor are REFUSED, never clamped (a silently rewritten floor hides a config that says something else); leading zeros are refused because bash reads them as octal; any failed sysfs write after `enable=1` hands the channel BACK to the chip regulator instead of abandoning it; a pump failure is loud but non-fatal so it cannot skip the CPU curve.
   - **Verification.** Every finding reproduced against current bytes before fixing. Red-first battery on the live box: 20 cases (13 curve, 6 pump duty, 1 final-state), 20/20 correct, and all 19 refusals proven to leave `pwm2_enable=5` intact by reading enable before and after each case. The gate's post-commit record counted round 1 as `{'fixed': 2}`. Nexusmill bfb0cc34 CLEAR + notarized.

## EV-616..620 - 2026-12-12 - Nexusmill - knowdit categorizer two-layer arc (4 gate rounds + closure-record round)

- **EV-616 (MEDIUM, methodology; gate_20261212-122414).** The Web3Bugs "external validation" resolved findings through the same contest registry that supplied the truth, so "primary misroute 0/479" held by construction. Relabeled definitional; the independent check is now computed at run time: 44 explicit DeFiLlama links, 40 covered, 37/40 agree with the Web3Bugs expert category.
- **EV-617 (LOW, process; same round).** The calibration guard metric was redefined (subject_tag pair keys) in the same commit that reported it rising 0.2694 -> 0.6810, with no comparability disclosure. Fixed with definition_changed_2026_12_12 + a comparability note; no improvement claimed.
- **EV-618 (LOW, provenance; gate_20261212-122928).** The result JSON hard-coded summary figures as if measured in the run. Now computed from the run (source_counts, _crosswalk_check); the pre-change constants were removed from the runtime JSON.
- **EV-619 (LOW, dead code; gate_20261212-122025).** resolve_contest returned from the registry branch before the crosswalk branch, making the documented third layer unreachable. Reordered + two tests pin the path; a later "fallback dead in practice" LOW was factually rebutted with the tests and the computed crosswalk contribution, and CLEARed.
- **EV-620 (LOW, record consistency; gate_20261212-124757, work repo).** The closure record read 479/479 via contest_registry while results.md read 714/714 via contest_map (two different sets). The state command now names the Web3Bugs 479 set and points to the calibration 714/714.
- **Resolution.** Nexusmill 53925745 (protocol-first two-layer categorizer, 44 tests, pins 25/25, calibration primary -0.0565 DECORATION) + work 4b67237 (close, spec amendment, results). All commits gated CLEAR + notarized.


## fleet-submit-fix-landed-proof - 2026-12-16 - fleet - submit_fix wedge tranche (1 gate-BLOCK round, LOW)

Gate round gate_20261215-213214 (@preset/gate-haiku-55; model WARN collapsed to BLOCK by policy) on the
fleet wedge-fix tranche (item fleet/submit-fix-empty-files-changed):

- **Catch (LOW).** `_drop_landed_sections` decided "landed" from HEAD-presence + clean worktree alone, so a
  recorded section never applied to the worktree (file already committed) dropped as landed and its pending
  bytes were lost. The diff-authority delta widened the candidate set from the files_changed list to every
  diff section, extending the class to seats that omit files_changed. Reachability unconfirmed from visible
  bytes (reviewer's own rating); adjudicator anchored it on both tier rungs.
- **Resolution.** Addressed in-tranche, not rebutted: the rebuttal path needs staged blobs and staging was
  gated by a stale tier-3 broadcast from a lapsed session (releaser dead). Landed now requires a
  reverse-apply proof (`git apply --check --reverse` of the section against the clean worktree) before
  dropping; a failed proof keeps the section. RED-first test failed pre-hardening (dropped bytes printed),
  passes post; targeted 9 passed; full suite 1786 passed / 16 deselected.
- **Lesson.** A landed-test must prove presence, not absence of dirt - and widening a candidate set widens
  every latent decision rule inside it.

## fleet-drop-landed-deletion-blind-spot (fleet, 2026-12-16, HIGH)

Tier-1 sampled audit 20261207-083932 (audit_20261207-083800-a6d0abc9d3.md; item fleet/sampled-audit-backlog-adjudication),
remediated in commit e696f8da1a70.

- **Catch (HIGH).** `_drop_landed_sections` gated "landed" on HEAD-presence (`git cat-file -e HEAD:<f>`) + clean
  status + a reverse-apply proof. A landed DELETION leaves the file ABSENT from HEAD, so `cat-file -e` failed,
  the loop never reached the reverse-apply proof, and the deletion's section was kept - the next `submit_patch`
  re-validated bytes that no longer apply ("already exists in working directory") and wedged the run (the
  ce49ecc2de wedge shape, one commit later). G36-confirmed against current bytes 2026-12-16.
- **Resolution.** HEAD-presence dropped from the landed gate: a clean worktree plus a successful reverse-apply
  proof is the landed test. The reverse-apply core is unchanged - a fabricated-but-unapplied section still fails
  it and is kept (gate_20261215-213214 contract preserved), and an addition against an absent file also fails it.
  RED-first: test_drop_landed_sections_drops_a_landed_deletion failed on the pre-fix bytes (section kept
  verbatim, exit 1) and passes after (1 passed); full fleet battery 1787 passed / 16 deselected. G35 manifest
  row 2026-12-16 status 'fixed' in fleet/docs/remediation_manifest.json (same commit).
- **Sibling (verified-stale, no re-fix).** Audit 20261125-100948 (traditional-diff false-success in
  _accumulate_patch) was already fixed as C12/C16/C18 in the 2026-11-29/30 tranches; the C12 sibling invariant
  tests re-ran green (2 passed). Recorded, not re-fixed.
- **Lesson.** A landed gate must hold for EVERY shape the diff can take: a landed deletion removes the file from
  HEAD, so any HEAD-presence precondition excludes it. The reverse-apply proof (changes are PRESENT) is the
  shape-independent test - drop redundant preconditions rather than special-casing each shape.

## work-adjudication-identical-timestamps (2026-12-16, work 73cb9d9, MEDIUM)

**Catch:** Gate round gate_20261216-101556 (tier-2 @preset/gate-haiku-55) on the registry adjudication tranche (item fleet/sampled-audit-backlog-adjudication): five appended verification entries across win5080, seat-capability, echo-injection, arcbox and knowdit state.json carried the IDENTICAL timestamp 2026-12-16T17:14:19+00:00 while describing different hosts/cwds - structurally valid under VERIFY_ARTIFACT (so --verify would accept them) but implausible as real execution; the record read as fabricated evidence. The probes WERE real (raw outputs in Nexusmill junk/r2b_work_triage2/3.txt); the single-script NOW stamp was the artifact - but a false-success signal that passes --verify is exactly the harm class the invariant names.

**Remediation:** ADDRESSED, not rebutted: per-entry EXECUTION PROVENANCE notes added (evidence log paths + the triage runs' true completion windows 17:05:07Z / 17:06:34Z UTC from file mtimes), timestamp semantics relabeled record-write-time-under-one-stamp, knowdit amended_at clarified as a record-edit time. Round-2 review confirmed the entries 'carry timestamps' with no invariant break.

**Source:** work/.adversary/reviews/gate_20261216-101556.md; in-session adjudication of the sampled tier-1 backlog (fleet run 9bda21c877 dispositions); evidence junk/r2b_work_triage2.txt / r2b_work_triage3.txt

## work-adjudication-regex-concat-fix (2026-12-16, work 73cb9d9, MEDIUM)

**Catch:** Gate round gate_20261216-101814 on the same tranche: the adjudication's OWN correction of the compaction-plan Step-1 regex was defective - tools/skill-gate-compaction-resets-stamps/plan.md holds the pattern as TWO joined fragments; fragment 1 ends `runGate\(\s*'compact',\s*\{`, so replacing fragment 2 with another full `runGate('compact', { session_id: sid })` shape made the joined pattern require a literal second runGate after the brace - it can never match the plan's own Step-3 sketch, so Step 4 could never pass against compliant code. The correction note claimed a fix the bytes did not deliver. (The original audit claim 20261123-132931 - inline String(e.data.sessionID) shape - was real; the first correction round fixed the wrong half of the concatenation.)

**Remediation:** ADDRESSED: fragment 2 corrected to the continuation `\s*session_id:\s*sid\s*\}\)`; the joined pattern was compiled EXACTLY as the file holds it and searched against a subject built from the sketch - match PROVEN at the correction, negative control (wrong payload) clean. EOF PLAN-CORRECTION note rewritten to describe both rounds honestly.

**Source:** work/.adversary/reviews/gate_20261216-101814.md; measurement evidence in the adjudication session log (junk/r2b_w4_out.txt: joined-pattern match True, negative control False)

## work-sampled-audit-basalt-disk-retention-queue-mismatch (2026-12-19, work df3abff, MEDIUM)

**Catch:** Tier-1 sampled audit 20261216-100500 (queued 20261216-100353-6357e43d2b, artifact work/.adversary/reviews/audit_20261216-100353-6357e43d2b.md, model @preset/gate-audit-hy4-flash) returned BLOCK/MEDIUM against the landed register+close of nexusmill/win5080-basalt-disk-retention (commit df3abff): the pbi acceptance table quotes conversation-cache-disk-queue-mib 12288 for 1mx2 while state.json steps.verified (exit=0) quotes 13312 - a 1024 MiB contract-vs-evidence gap producing 'false success for the documented config'. Surfaced via the gate WARNING on commits f4801b2 + a11aabc (sampling over a 151-finding pool: BLOCK 37 / CLEAR 86 / WARN 13 / REJECTED 16); pre-adjudication docket coverage = 0 hits in 618 entries.

**Remediation:** ADDRESSED 2026-12-19: G35 verify-before-refix against current bytes - the mismatch PERSISTS (REAL, not stale). Truth direction from Nexusmill store evidence (semantic search): row '[MEDIUM] Basalt 350k re-read root cause' (2026-12-16) records 'FIX (commit ac86b8fa): 500x4 disk-mib 65536 + queue-mib 8192; 1mx2 disk-mib 131072 + queue-mib 13312' - the verification record is truthful, the pbi table value stale. SUPERSESSION (amended in place per covenant - gate finding gate_20261219-142716, tier-2 @preset/gate-haiku-55): on the shared 1mx2 queue value the later same-day APPLIED row (14336) supersedes the 13312 fix-window figure; measured live 2026-12-19 in %LOCALAPPDATA%/Win5080/basalt-1mx2.json = 14336. The 13312 claim is truthful for this item's verification window only (closed 2026-12-16T10:45:00Z); the later row closed 2026-12-16T11:50:00Z. Dated Corrections note appended to work/nexusmill/win5080-basalt-disk-retention/pbi.md (append-only; original text preserved; done state unchanged; no value re-verified). G43 log REPO_MEM_LOGGED store=work. Work-repo tranche 53f4362.

**Source:** work/.adversary/reviews/audit_20261216-100353-6357e43d2b.md; work/.adversary/audit_findings.jsonl line when=20261216-100500; Nexusmill store row '[MEDIUM] Basalt 350k re-read root cause' (2026-12-16, commit ac86b8fa); adjudication session 2026-12-19

## work-sampled-audit-basalt-1mx1-queue-mismatch (2026-12-19, work 44b489a, MEDIUM)

**Catch:** Tier-1 sampled audit 20261216-104748 (queued 20261216-104644-23c97ca2a9, artifact work/.adversary/reviews/audit_20261216-104644-23c97ca2a9.md, model @preset/gate-audit-hy4-flash) returned BLOCK/MEDIUM against the landed register+close of nexusmill/win5080-basalt-1mx1-profile (commit 44b489a): the pbi states queue 13312 for 1mx1/1mx2 while state.json's verified record quotes 14336 - exact equality required for a config value; 'the verification proves acceptance of a different queue setting than the one this change specifies'. Surfaced via the same gate WARNING on f4801b2/a11aabc; pre-adjudication docket coverage = 0 hits.

**Remediation:** ADDRESSED 2026-12-19: G35 verify-before-refix against current bytes - the mismatch PERSISTS (REAL, not stale). Truth direction from Nexusmill store evidence: row '[MEDIUM] Basalt 5080: 32 GiB conversation disk budget + new 1M x 1 slot profile' (2026-12-16) records 'APPLIED (all three profiles, repo + %LOCALAPPDATA%\Win5080, hash-equal): ... queue-mib 8192 (500x4) / 14336 (1mx1, 1mx2)' - the verification record is truthful, the pbi stated value stale. SUPERSESSION note (amended in place per covenant - gate finding gate_20261219-142716): on the shared 1mx2 queue value this later same-day APPLIED row (14336) supersedes the 13312 of the disk-retention fix window; measured live 2026-12-19 in %LOCALAPPDATA%/Win5080/basalt-1mx1.json = 14336 and basalt-1mx2.json = 14336. Dated Corrections note appended to work/nexusmill/win5080-basalt-1mx1-profile/pbi.md (append-only; original preserved; done unchanged). G43 log REPO_MEM_LOGGED store=work. Work-repo tranche 53f4362.

**Source:** work/.adversary/reviews/audit_20261216-104644-23c97ca2a9.md; work/.adversary/audit_findings.jsonl line when=20261216-104748; Nexusmill store row '[MEDIUM] Basalt 5080: 32 GiB conversation disk budget + new 1M x 1 slot profile' (2026-12-16); adjudication session 2026-12-19

## work-adjudication-basalt-docket-selfcatch (2026-12-19, colibri-code-review pre-commit BLOCK gate_20261219-142716, MEDIUM)

**Catch:** Tier-2 gate review of the agent's own uncommitted docket tranche (the two sampled-audit adjudication rows above) returned BLOCK/MEDIUM (artifact colibri-code-review/.adversary/reviews/gate_20261219-142716.md): evidence contradiction across the two new entries - the disk-retention remediation cites store row 'FIX (commit ac86b8fa): ... queue-mib 13312' while the 1mx1 remediation cites 'queue-mib 8192 (500x4) / 14336 (1mx1, 1mx2)' as authoritative for the SAME 1mx2 value with no supersession stated; the pbi Corrections note could propagate a stale value as verified ('a recorded false resolution, not just a wording issue'). Finding stands on merits - no rebuttal; author-caught via the gate's frozen-index review.

**Remediation:** ADDRESSED same session (2026-12-19): supersession chain added in place to both entries and both pbi Corrections notes (covenant: rows never deleted, amendments in place with evidence) - 12288 (pbi table, stale) -> 13312 (ac86b8fa window; truthful for disk-retention verification, closed 2026-12-16T10:45:00Z) -> 14336 (later same-day APPLIED row, closed 11:50:00Z; measured live 2026-12-19 in %LOCALAPPDATA%/Win5080/basalt-1mx2.json = 14336, basalt-1mx1.json = 14336). Work-repo note amendments commit as a follow-up tranche to 53f4362. Re-review pending on the amended bytes.

**Source:** colibri-code-review/.adversary/reviews/gate_20261219-142716.md; live config measurement %LOCALAPPDATA%/Win5080/basalt-*.json 2026-12-19; adjudication session 2026-12-19

## notary-driver-marker-only-classification-selfcatch (2026-12-19, Tools pre-commit BLOCK gate_20261219-164445, MEDIUM)

**Catch:** Tier-2 gate review of the round-1 notary-classification tranche returned BLOCK (artifact Tools/.adversary/reviews/gate_20261219-164445.md, response sha af2b5b1d4c947932ce211708a7bf214d229b04c2b57c6ff3e14e52189f3613c4, adjudicator CONFIRMED_ANCHOR 'findings stand'): both driver twins labeled a note-less landed commit as docs-only-exempt purely from the absence of record's 'note written' marker, never checking paths. Trigger: a code commit whose record run is rc=0-silent without a note (lost or misattributed) - cmd_record IS silent on its exempt path (adversary_gate.py:8349-8350, emits nothing), so the loud alarm was suppressed exactly where it matters, and the drivers disagreed with worktree_gate (which path-classifies). Finding stands on merits - no rebuttal; author-addressed.

**Remediation:** ADDRESSED same session (2026-12-19): path-gated classification per the reviewer's suggested remedy - _missing_note_line with a paths argument in both git_do_only.py twins + resolver helpers, inline path-gating in both _git_do.py copies; any classifier doubt falls LOUD (AC3). G11 correction: the round-1 comment misquoted a source comment as record output. RED-first: pins re-cut to the 3-arg signature + 2 new round-2 pins, observed failing before the fix; fresh battery 29/29 passed RC 0; twins SHA256-identical (prefix 5E714605B036D0BC); py_compile x4 RC 0. G41 contract: Nexusmill junk/fix_contracts/notary-path-classification-round2-20261219.md. Manifest addendum rows land in the same commits (Tools + Nexusmill).

**Source:** Tools/.adversary/reviews/gate_20261219-164445.md; .adversary/adjudication_20261219-164445; adversary_gate.py:8336-8394 + :8538 measured directly; owner directive 2026-12-19.

