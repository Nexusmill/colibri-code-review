# BUG review: colibri_bounty\known_issues.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\known_issues.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:32
- tokens: in 4209 / out 15021
- est cost: $0.0094

---

## Verdict

Not safe to ship as-is: the matching layer can silently suppress genuine, payable candidates (its failure direction is the dangerous one), and two independent code paths make the whole harvest silently return nothing on ordinary repo layouts. Biggest single risk: `match_known`'s bag-of-words overlap test, which drops candidates from the paid verify set based on tokens that merely co-occur anywhere in a 4 000-char chunk.

## Bugs & vulnerabilities

**[HIGH] Title match is bag-of-words, not containment — real bugs get dropped from the paid verify set** - `line 116` (and `line 138`)
- What: `len(tk & ck) >= min_overlap * len(tk)` compares the candidate's *token set* against the token set of an entire chunk (up to 4 000 chars ≈ several hundred tokens). Order, adjacency and sentence membership are ignored, so the docstring's promise ("a near-complete title must appear in the contest's own docs") is not what the code implements. Worse, if `norm_tokens` keeps stopwords ("in", "on", "of"), every extra stopword in a long title lowers the bar: a 10-token title with 3 stopwords needs only 8 total hits, i.e. 5 of 7 content tokens — and the harvested corpus is up to 40 files × multiple chunks.
- Trigger: a generic-sounding title, e.g. "Missing access control on withdraw in Vault", where `missing/access/control/withdraw/vault` all appear somewhere in a large `KNOWN_ISSUES.md` or a `## Disclaimer` section, in unrelated bullets.
- Impact: `match_known` returns the index, the caller drops the candidate, and the scanner never pays to verify a genuine finding. No audit trail of *why* it was dropped.
- Fix: require ordered/contiguous containment (normalize the title to a token sequence and require it as a sub-sequence inside a sliding window of the chunk), or at minimum: `len(tk) >= 4`, use containment `len(tk & ck) / len(tk) == 1.0` for titles ≤ 5 tokens, and log/return the matched chunk alongside the index so drops are auditable.

**[HIGH] Scoped-section extraction discards every sub-section body — the layer no-ops on the most common doc structure** - `lines 80-89`
- What: `re.split(r"(?m)^#{1,6}\s+", text)` makes each heading start a new part, and the body harvested is only `lines[1:]` — i.e. text up to the *next* heading. Sub-headings do not match `_SECTION_RE`, so their bodies are never emitted. The code already documents this exact failure mode at `lines 72-76` and fixed it *only* for files literally named `KNOWN_ISSUES*`.
- Trigger: `README.md` containing `## Known Issues` followed by `### Reentrancy in withdraw` / `### Unchecked return value`. Parts become `["Known Issues", "Reentrancy…", "Unchecked…"]`; the first matches but yields an empty body, the other two don't match and are dropped.
- Impact: `harvest_known_text` returns an empty/near-empty chunk list, the known-issues layer silently becomes a no-op, and no signal is produced that it did nothing.
- Fix: capture the heading level in the split (`re.split(r"(?m)^(#{1,6})\s+", text)`), keep an `in_scope` flag + `scope_level`; when a heading matches `_SECTION_RE` set the flag and emit the body of every subsequent part until a heading with level ≤ `scope_level` appears.

**[MEDIUM] Directory denylist is applied to absolute path components — harvest silently returns nothing** - `lines 56-58`
- What: `p.parts` is the *absolute* path (from `code_dir`'s own ancestors), not the path relative to `code_dir`. If any ancestor of the extraction directory is named `lib`, `out`, `cache`, or `node_modules`, every file is filtered out.
- Trigger: harness extracts the tarball under e.g. `/var/tmp/cache/<contest>/`, `/build/out/<contest>/`, or `~/lib/...` — all common CI/temp layouts.
- Impact: `files == []` → `chunks == []` → `match_known` returns `set()` and `flag_truth_hits` returns `[]` with no error, no log. Indistinguishable from "contest has no known issues".
- Fix: filter only the relative directory components: `rel = p.relative_to(code_dir); if not any(part.lower() in _DENY for part in rel.parts[:-1]): ...` (and guard `relative_to` with a try/except or `os.path.relpath`).

**[MEDIUM] No containment check / symlink traversal in the harvester** - `line 55`
- What: `code_dir.rglob(pat)` walks whatever the extracted tree contains; there is no check that results resolve inside `code_dir`. A symlinked directory inside the tarball (e.g. `docs -> /`, or `docs -> ..`) is traversed by `**` on the Python versions where `rglob` follows directory symlinks, and a self-referential link can make the walk unbounded.
- Trigger: contest tarball contains a symlink; the walk then reads `docs/*.txt` / `*.md` files outside the contest tree.
- Impact: arbitrary host files are read into the harvested corpus (used for token matching, so a host file's content can flip a candidate to "known" and suppress it), plus CPU/memory blow-up from link cycles.
- Fix: enumerate with `os.walk(code_dir, followlinks=False)`, or reject `p.is_symlink()` and require `p.resolve().is_relative_to(code_dir.resolve())` before reading. Also cap total bytes/chunks, not just file count.

**[MEDIUM] Whole file read into memory before the size cap is applied** - `lines 66-70`
- What: `p.read_text()` reads the entire file; `_MAX_FILE_BYTES` only truncates *after* the read. The cap therefore bounds nothing except the returned text.
- Trigger: a `README.md` (matched by `README*`/`*.md`) of several GB inside an untrusted contest tarball.
- Impact: `MemoryError`/OOM kills the process mid-scan (after billing, per the module's own T6 r2 note), or thrashes the box.
- Fix: `with p.open("r", encoding="utf-8", errors="replace") as f: text = f.read(_MAX_FILE_BYTES)` (plus an optional `p.stat().st_size` pre-check).

**[LOW] `flag_truth_hits` assumes attribute access and never validates `issue_number`** - `lines 134, 139`
- What: `t.title` / `t.issue_number` are attribute reads while `match_known` deliberately handles raw dict candidates via `.get("title")`. The comment at `line 132` claims the same coercion protects this path, but only the *title* is coerced — a dict (or any object lacking `issue_number`) raises `AttributeError`; a `None` `issue_number` is appended to the returned list and cannot be mapped back. Duplicate `issue_number`s across truths are also returned multiple times.
- Trigger: truth set supplied as dicts (as review output is), or a truth with a null issue number.
- Impact: the contamination-flag path crashes the run, or returns unusable/duplicated identifiers.
- Fix: read defensively (`getattr(t, "title", None) or (t.get("title") if isinstance(t, dict) else "")`), skip falsy `issue_number`, and dedupe while preserving order.

**[LOW] `KNOWN_ISSUES*` files are truncated to 4 000 chars despite a 200 000-char budget** - `lines 69-77`
- What: the file is read/truncated to `_MAX_FILE_BYTES` and then sliced to `text[:4000]` under a comment that says "wholesale, UNCONDITIONALLY". Everything past char 4 000 is discarded silently.
- Trigger: any real `KNOWN_ISSUES.md` longer than ~4 KB (very common).
- Impact: the majority of a contest's declared known issues never enter the corpus; suppression misses (benign direction, but defeats the layer and is invisible).
- Fix: split the file into fixed-size chunks and append each (e.g. 4 000-char windows with a small overlap), instead of taking the head only.

**[LOW] `min_overlap` is unvalidated — 0/negative means "drop everything", >1 means "drop nothing"** - `lines 98, 123`
- What: `min_overlap` is used directly in a comparison with no range check or clamp.
- Trigger: a caller/config passing `0.0`, a negative value, or `1.5`.
- Impact: `0` → every candidate whose title shares one token with anything is suppressed (mass recall loss); `1.5` → the layer silently never fires.
- Fix: `if not 0.0 < min_overlap <= 1.0: raise ValueError(...)`.

**[LOW] `_CHUNK_TOKENS` is dead — the documented token cap is never enforced** - `line 35`
- What: the constant is defined and never referenced; chunk size is capped at 4 000 *characters*, not `_CHUNK_TOKENS` tokens. `pyflakes` cannot flag module-level constants.
- Trigger: any harvested chunk; a 4 000-char chunk can hold ~1 000 tokens.
- Impact: the chunk key sets are far larger than intended, which directly inflates the false-positive rate of the `line 116` match (see HIGH finding above).
- Fix: either enforce the token cap when building chunks, or delete the constant and document the character cap.

## Missing safeguards

- **No observability for the empty-harvest path.** `chunks == []`, skipped files (`OSError` at `line 67`), and cap-exceeded conditions all produce no log/counter; a completely dead layer is indistinguishable from a clean contest. Return or log a harvest summary (files considered, files read, bytes, chunk count, truncations).
- **No input validation on `code_dir`**: existence, `is_dir()`, and containment within the extraction root are never checked before `rglob`.
- **No total-corpus bound.** `_MAX_FILES`/`_MAX_FILE_BYTES` bound per-file and file count, but nothing bounds total chunks/bytes held in memory or the resulting `keys` list.
- **No suppression safety valve.** `match_known` can return an arbitrarily large fraction of the candidate list; there is no "never drop more than X% of candidates" guard, no minimum title length, and no returned evidence (matched chunk) for post-hoc audit.
- **No dedupe of `chunks`** (identical text across files produces duplicate keys) and empty bodies are appended as `""` chunks at `lines 87/89` when a matching heading has no body.
- **No handling of Markdown structure beyond ATX headings**: setext headings (`===`/`---`) are ignored, and `^#{1,6}\s+` also matches `#`-comments inside fenced code blocks, splitting real sections and injecting code text as "headings".
- **Tests that should exist and don't appear to**: nested `## Known Issues` + `### …` extraction; a `code_dir` under `out/`/`cache/`; non-UTF-8 and oversized docs; symlinked directories; `min_overlap` at 0, 1, >1; dict-vs-object truths in `flag_truth_hits`; assertion that harvesting never returns empty for a fixture that genuinely contains a `KNOWN_ISSUES.md`.