# Debug record: PatternSkin __init__.py - 7 latent F821 NameErrors (EV-282)

source: C:\Users\User\source\repos\Nexusmill\blender_dev\addons\PatternSkin\__init__.py
reviewer: in-session GLM (ZCode) · sha256 (fixed): 05a5ff8f8a0bcbe4e9e79756f418a92f6e62bb9899b302f2c498b968f20c929a · 2026-10-25 · mode: debug
context pack: provenance commit 60fb62f8 (the "cycle broken - dead-import sweep" commit) diff for this file; ruff F821 runs on 60fb62f8^, 60fb62f8 and HEAD; the 7 cited sites + their enclosing functions; the 12 other subprocess./threading. sites that carry intact local imports; docket row EV-282 (session 12h CI catch).

## Reproducer (Phase D.1)
CI e2e hygiene lint (ruff F821) on pushed main: 7 errors.
Local: `ruff check ... --select F821` -> 7; on 60fb62f8^ -> 0; on 60fb62f8 -> 7. Provenance proven by the 12h session on both blobs.

## Root cause (Phase D.3, settled)
The sweep removed live LOCAL imports at exactly the 7 sites (uses sat in nested
scopes its analysis missed). Sites: subprocess @4542 (Asset Forge launch),
@9285/9304/9310 (spawn paths); threading @8124/8174/8229 (caption worker +
thread starts). Each raises NameError when its path is reached; the local suite
does not cover those paths (hence 4 gate rounds passed it).

## Fix (minimal, Phase D.4)
Top-level `import subprocess` + `import threading` restored in the module import
block with a provenance comment. Two bindings cover all 7 sites; both stdlib,
already transitively loaded; no behavior change on the paths that already worked.

## Verification (Phase D.5, evidence)
- ruff F821: 0 ("All checks passed")
- full ruff on the file: clean
- py_compile: OK
- tests/test_patternskin_math.py: 9/9 passed
- close condition (queued): CI e2e hygiene lint green after push.

## G35
Remediation manifest entry appended in the same commit (docket EV-282).
