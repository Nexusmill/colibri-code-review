# BUG review: colibri_bounty\p2_units.py

- source: `C:\Users\User\source\repos\colibri-bounty\colibri_bounty\p2_units.py`
- model: deepseek/deepseek-v4.1-flash
- completion: complete
- reviewed: 2026-10-26 22:38
- tokens: in 6175 / out 20880
- est cost: $0.0132

---

## Verdict
The default (`preserve_hub=False`) packing path is mostly sound, but the opt-in `preserve_hub` path is not safe to ship: it can emit units larger than `max_chars`, which is the one invariant the module exists to enforce. Biggest single risk is that hub-seeded bins silently blow the char budget and downstream prompt truncation drops the tail files the clustering was supposed to protect.

## Bugs & vulnerabilities

**[HIGH] Hub seeding appends the next file without re-checking the budget** - `line 184`
- What: After a bin is flushed and seeded with a hub, the code does `cur.append(hub); cur_chars = raw_len[hub]` and then unconditionally executes `cur.append(f); cur_chars += size` (lines 187-188). The `cur and cur_chars + size > max_chars` guard at line 171 already ran for the *old* `cur`; it is never re-evaluated against the hub-seeded `cur`. The only constraint on the hub is `raw_len[p] <= max_chars` (line 181), not `raw_len[hub] + size <= max_chars`.
- Trigger: `preserve_hub=True` and any flush where the chosen hub (e.g. 15,000 chars) plus the incoming file (e.g. 12,000 chars) exceeds `max_chars` (e.g. 20,000). Trivially reachable in a two-file component with `max_chars=20000`.
- Impact: Units can be up to `~2 * max_chars`. Since the prompt sizes on raw text (see the comment at lines 132-134), the tail of the unit is silently truncated — the exact failure mode the budget exists to prevent. `cluster_stats` will also report a component as "packed" while it is over budget.
- Fix: Only seed when the pair fits, or flush the hub alone:
  ```python
  if hub is not None and raw_len[hub] + size <= max_chars:
      cur.append(hub)
      cur_chars = raw_len[hub]
  ```
  (If you must repeat the hub regardless, emit it as its own unit when it doesn't fit with `f`.)

**[MEDIUM] `owner` is single-valued, so duplicate symbol declarations resolve to the wrong file** - `line 51`
- What: `owner: dict[str, Path]` maps each declared name to exactly one file (`owner[name] = f`, line 51). When the same name is declared in multiple files, the last one in sorted order silently wins. The lookup at line 58 then produces an edge to an arbitrary declarer.
- Trigger: Two files declare a same-named type (e.g. a `Position` struct, or duplicated `IERC20`/`Context` in different trees), and a third file uses the name. The usage links only to the alphabetically-last declarer; if that declarer never *uses* the name, no reverse edge exists and the real dependency is lost.
- Impact: Components fragment (the module's whole purpose is cross-file integration), and links can point at the wrong contract. `cluster_links`/`cluster_stats` then report false "cut" edges.
- Fix: Make `owner` a multimap (`dict[str, set[Path]]`) and emit an edge to every declaring file (still skipping self-edges), or at minimum prefer the declarer in the same directory/tree.

**[LOW] `lstrip("./")` corrupts dot-prefixed path components** - `line 80`
- What: `rel.lstrip("./")` strips *all* leading `.` and `/` characters, not just a `./` or `../` prefix. A specifier like `./.config/B.sol` becomes `config/B.sol`, and `..hidden/B.sol` loses its leading dot.
- Trigger: Any import path with a leading-dot directory name (`.config`, `.deps`, `.lib`).
- Impact: `rel_parts` no longer matches the real path shape, so the exact/suffix resolution can bind to the wrong file or fall back to a basename-only match.
- Fix: Normalize only the actual relative prefix, e.g. strip with `re.sub(r"^(\./|\.\./)+", "", rel)` or compute `rel_parts` from `PurePosixPath(posixpath.normpath(rel)).parts` after resolving against the importer.

**[LOW] `chars_counted` sums across all units but is compared against a per-unit budget** - `line 262`
- What: `total_chars` accumulates `len(reader(p))` for every file in every unit (i.e. the whole input size), while `max_chars` is the per-unit budget. The returned dict pairs them as "chars used vs max_chars".
- Trigger: Any repo larger than one unit.
- Impact: The metric described in the docstring as the "offline denominator for whether the budget drops integrations" is misleading — it will always dwarf `max_chars`, so it cannot tell you whether units are near budget.
- Fix: Report per-unit utilization (`max`/`mean` of unit char totals) instead of, or in addition to, the global sum.

**[LOW] Import regex is unanchored and can match inside identifiers/strings** - `line 62`
- What: `re.finditer(r"import\s+…")` has no leading word boundary and operates on comment-stripped but string-preserving text.
- Trigger: `reimport "./x.sol"` matches the `import …` substring; `string s = "import … from \"./x.sol\"";` matches inside the literal.
- Impact: Spurious cross-file edges that merge unrelated components.
- Fix: Prefix with `\b` (e.g. `r"\bimport\s+…"`) and/or strip string literals before scanning.

**[LOW] Duplicate paths in `files` are packed twice and double-counted** - `line 155`
- What: `parent = {f: f for f in files}` dedups, but `comps.setdefault(find(f), []).append(f)` (line 156) and the member loop iterate the raw list, so a duplicated path is appended to the unit twice. `raw_len` is keyed by path and holds only one entry.
- Trigger: Caller passes the same path twice.
- Impact: The unit carries the file twice, inflating `cur_chars` and consuming budget for a single file; `chars_counted` double-counts.
- Fix: `files = sorted(set(Path(f) for f in files))`.

**[LOW] `cluster_stats` re-iterates `files` after `cluster_files` consumed it** - `line 233`
- What: `cluster_files` does `files = sorted(Path(f) for f in files)`, consuming an iterable argument. `cluster_stats` then re-iterates the caller's `files` at lines 233, 244 and 249.
- Trigger: Caller passes a generator/iterator instead of a list (type hint says list, but nothing enforces it).
- Impact: `parent`/`comps`/split detection silently see an exhausted iterator → `components` reported as 0.
- Fix: Materialize once at the top: `files = list(files)`.

**[LOW] `_resolve_import` rebuilds the full path index on every call** - `line 84`
- What: `by_parts = {tuple(PurePosixPath(g.as_posix()).parts): g for g in files}` is recomputed for each import occurrence, and `_scan_edges` also rebuilds the giant `names_re` alternation for every file (line 55).
- Trigger: Large repos with many files/imports.
- Impact: Quadratic-ish runtime on contest-sized trees; not a correctness bug but a real scalability limit for the tool.
- Fix: Hoist the path index and the compiled name regex out of the per-call/per-file loops.

**[LOW] Hub can be seeded with zero edges into the remainder** - `line 180`
- What: `max(...)` over `len(adj[p] & remaining)` always returns a file even when every candidate has zero connections to the still-unpacked files.
- Trigger: A cut component whose already-packed files are not adjacent to the remainder.
- Impact: The linking contract the feature promises is not actually carried into the new slice; the hub is repeated purely as dead weight (and, combined with the HIGH finding above, over budget).
- Fix: `if hub is not None and adj[hub] & remaining:` before seeding.

## Missing safeguards
- No test asserts the `preserve_hub=True` invariant `sum(raw_len[unit]) <= max_chars` (or the documented "oversized file is alone" rule) — the HIGH bug would be caught immediately.
- `owner` should be a multimap (or explicitly documented as last-wins); no test covers a symbol declared in two files.
- `reader` is never validated to return `str`; a bytes/`None` return surfaces as an unhandled `TypeError` rather than a clean failure (only `OSError` is caught at line 129).
- No handling for non-`OSError` reader failures (`UnicodeDecodeError`, `IsADirectoryError` is fine but arbitrary custom readers aren't) — a single bad file aborts the whole clustering run.
- `cluster_stats` re-reads every file to count chars (lines 264-269) instead of reusing `raw_len` computed in `cluster_files`; this is double I/O and a TOCTOU window where a file can change between the two reads, producing inconsistent stats.
- Dead code: `_word_hits` (lines 37-38) is unused, and `roots = set()` (line 230) is assigned and never read (confirmed by pyflakes). The mypy errors at `line 209` and `line 252` (`int | None` vs `int`) are latent typing bugs that will bite if `unit_of` ever legitimately lacks a file (e.g. the generator case above).
- `cluster_links`/`cluster_stats` build `unit_of` with `setdefault` (lines 207, 229), which assumes exactly-once membership. That assumption is broken by `preserve_hub`, so if either function ever exposes `preserve_hub`, repeated hub files will be attributed to their first unit and cross-slice edges will be dropped/miscounted. Add the parameter deliberately and handle multi-unit membership, or assert the assumption.