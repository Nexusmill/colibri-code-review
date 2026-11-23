import json
import os
import time
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI

def _process_system():
    """(owner order 2026-11-08) process mode serves its persona from Langfuse
    (colibri/process, label production) with the committed text as the fail-open
    floor. Never blocks a review; 10-minute in-process cache."""
    cached = getattr(_process_system, "_cache", None)
    if cached and time.time() - cached[0] < 600:
        return cached[1]
    text = None
    try:
        import urllib.request, base64
        keys = {}
        try:
            env_path = os.environ.get("COLIBRI_LANGFUSE_ENV",
                                      r"C:\Users\User\source\repos\3DPrinting\.env")
            for line in open(env_path, encoding="utf-8", errors="replace"):
                line = line.strip()
                for k in ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY", "LANGFUSE_HOST"):
                    if line.startswith(k + "="):
                        keys[k] = line.split("=", 1)[1].strip().strip('"')
        except OSError:
            pass  # no .env here - the env-var fallbacks below still apply
        pk = keys.get("LANGFUSE_PUBLIC_KEY") or os.environ.get("LANGFUSE_PUBLIC_KEY", "")
        sk = keys.get("LANGFUSE_SECRET_KEY") or os.environ.get("LANGFUSE_SECRET_KEY", "")
        host = keys.get("LANGFUSE_HOST") or os.environ.get("LANGFUSE_HOST", "http://localhost:3000")
        if pk and sk:
            from urllib.parse import urlsplit, quote
            u = urlsplit(host)
            if u.scheme == "http" and u.hostname not in ("localhost", "127.0.0.1", "::1"):
                raise RuntimeError("refusing to send Langfuse credentials over non-local HTTP")
            # prompt names contain slashes - percent-encode or the API 404s
            req = urllib.request.Request(
                host.rstrip("/") + "/api/public/v2/prompts/" + quote("colibri/process", safe="") + "?label=production",
                headers={"Authorization": "Basic " + base64.b64encode(f"{pk}:{sk}".encode()).decode(),
                         # CF edge bot-filters python-urllib's default UA (403).
                         "User-Agent": "nexusmill-colibri/1.0"})
            with urllib.request.urlopen(req, timeout=5) as r:
                d = json.loads(r.read().decode("utf-8"))
            p = d.get("prompt")
            t2 = p.get("prompt") if isinstance(p, dict) else p
            text = t2 if isinstance(t2, str) and t2.strip() else None
    except Exception:
        text = None
    if text:
        # cache ONLY successful remote fetches - a failed fetch serves the
        # fallback UNCACHED so the next review retries Langfuse (gate round 2)
        _process_system._cache = (time.time(), text)
        return text
    return _PROMPTS["process"][0]


try:
    from static_context import build_static_context
except Exception:                                      # never let a static-pass import break reviews
    def build_static_context(code, rel, mode="bug", cfg=None):
        return ""

# ---------------------------------------------------------------------------
# Kimi K3 (or any OpenRouter model) - fully config-driven. Nothing about a run
# is hardcoded here: the UI passes every knob per call, so they are live.
# The API key still comes only from the environment, never a file.
# ---------------------------------------------------------------------------

def api_key():
    return os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY", "")


# A run config the UI builds and hands to review_code(). These are only the
# starting values shown in the controls; the user changes them live.
DEFAULTS = {
    "api_base": os.getenv("API_BASE_URL", "https://openrouter.ai/api/v1"),
    "model": os.getenv("MODEL_ID", "moonshotai/kimi-k3"),
    "max_tokens": None,        # None = AUTO: use the model's own max_completion_tokens (never cap
                               # below what the model needs - a low cap truncates the review to nothing)
    "temperature": 0.15,
    "reasoning": "medium",     # "off" = unbounded (no effort hint) | "low"|"medium"|"high"|"xhigh"
    "price_in": 3.0,           # $/1M input tokens (for the cost meter)
    "price_out": 15.0,         # $/1M output tokens
    # Static-analysis enrichers: deterministic tool output appended to the prompt so the model
    # corroborates instead of guessing. All default on; mypy+dis only run for bug/quality modes.
    "static_ast": True,        # ast smells + pyflakes (scope leaks / dead code)
    "static_mypy": True,       # mypy type errors
    "static_dis": True,        # dis bytecode for hot loop-bearing functions
    "static_max_chars": 8000,  # overall cap on the appended static-signals block
    "retry_max_attempts": 3,   # TOTAL HTTP budget for transient (429/5xx/conn) errors: initial + 2
                               # (the client is built with max_retries=0 - this is the only retry layer)
    "retry_backoff_base": 1.0, # seconds; sleep after failed attempt a = base * 2**(a-1)
}

MODES = {"bug": "Bug Hunt", "quality": "Code Quality", "feature": "Feature Ideas",
         "spec": "Spec Conformance", "plan": "Remediation Plan",
         "process": "Process Review"}


def load_spec(source, ids=None):
    """Load the feature expectations for spec mode. A path to the Nexusmill spec-harness
    registry (`controls` rows) or a features registry (`features` rows) renders to readable
    per-control contract text, optionally filtered by comma-separated row ids; a path to any
    other file (or raw text) passes through as-is."""
    raw = source
    if os.path.isfile(source):
        with open(source, encoding="utf-8-sig", errors="ignore") as f:
            raw = f.read()
    try:
        d = json.loads(raw)
    except ValueError:
        return raw.strip()
    rows = (d.get("controls") or d.get("features") or []) if isinstance(d, dict) else []
    if not isinstance(rows, list):
        return raw.strip()                     # malformed registry: pass through, never crash
    if not rows:
        return raw.strip()
    want = {s.strip() for s in ids.split(",") if s.strip()} if ids else None
    out = []
    for r in rows:
        if not isinstance(r, dict):
            continue                           # malformed row: skip, never crash
        rid = str(r.get("id", "?"))
        if want and rid not in want:
            continue
        label = r.get("label")
        label = label if label not in (None, "") else r.get("feature", "")
        out.append("### %s - %s" % (rid, label))
        c = r.get("contract")
        if isinstance(c, dict) and c:
            for k, v in c.items():
                if v is not None and v != "":   # False/0 are real clauses; only absent is skipped
                    out.append("  %s: %s" % (k.upper(), v))
        elif r.get("expected") not in (None, ""):
            out.append("  EXPECTED: %s" % r["expected"])
        if r.get("status") not in (None, ""):
            out.append("  STATUS: %s" % r["status"])
    if not out:
        raise ValueError("no matching spec rows (ids=%s)" % ids)
    return "\n".join(out)

_MODEL_MAX_CACHE = {}


def model_max_tokens(model, base_url="https://openrouter.ai/api/v1", fallback=131072):
    """The model's own output ceiling (top_provider.max_completion_tokens), cached. Used when
    max_tokens is left on AUTO so no review is ever truncated below what the model needs -
    e.g. GLM-5.2 reasons past 20k tokens at low effort and returns finish=length with 0 findings
    under a small cap; its real ceiling is 131072. Falls back high if the lookup fails."""
    key = (model, base_url, fallback)
    if key in _MODEL_MAX_CACHE:
        return _MODEL_MAX_CACHE[key]
    val = fallback
    try:
        import urllib.request as _u
        req = _u.Request(base_url.rstrip("/") + "/models", headers={"User-Agent": "colibri"})
        with _u.urlopen(req, timeout=20) as resp:
            for m in json.load(resp)["data"]:
                if m.get("id") == model:
                    val = int((m.get("top_provider") or {}).get("max_completion_tokens") or fallback)
                    break
    except Exception:
        pass
    _MODEL_MAX_CACHE[key] = val
    return val

# The product's prompt IP: per-mode (system, template) pairs - ONE home for the mode
# vocabulary's text. Keys mirror MODES exactly; consumers use [mode][0] / [mode][1].
_PROMPTS = {
    "bug": ("You are a rigorous senior staff engineer and application-security reviewer. "
            "You hunt for REAL defects and vulnerabilities, cite exact line numbers, and never "
            "pad the report with style opinions or trivia.",
            """Hunt for BUGS and vulnerabilities in `{rel}`.

Look hard for: logic/correctness errors, off-by-one, null/None/undefined, unhandled
exceptions and error paths, edge/boundary cases, race conditions and concurrency,
resource leaks (files, handles, locks), missing input validation, injection /
deserialization / path traversal / SSRF, auth and secret handling, integer/overflow,
incorrect API or library usage, and silent failures.

Return Markdown (omit any severity with no findings):

## Verdict
1-2 sentences: is this safe to ship, and what is the single biggest risk?

## Bugs & vulnerabilities
Worst first:
**[CRITICAL|HIGH|MEDIUM|LOW] title** - `line N`
- What: the exact defect
- Trigger: the input or condition that hits it
- Impact: what breaks
- Fix: the concrete change

## Missing safeguards
Bullets: validation, error handling, or tests that should exist but don't."""),

    "quality": ("You are a principal engineer who cares about long-term code health: readability, "
                "structure, and maintainability. You give concrete, actionable refactors and never "
                "invent bugs that aren't there.",
                """Review `{rel}` for CODE QUALITY and maintainability (not bugs).

Assess: naming, readability, function length and complexity, duplication (DRY),
cohesion and coupling, abstractions, SOLID, error-handling style, comments and
docstrings, dead code, consistency, idiomatic use of the language, and testability.

Return Markdown:

## Health score
X/10 with a one-line justification.

## Improvements
Highest-impact first:
**[HIGH|MEDIUM|LOW] title** - `line N` (or symbol)
- Issue: what hurts maintainability
- Better: the concrete refactor (show a short before/after when it clarifies)

## Quick wins
A checklist of small, safe cleanups.

## What's done well
1-3 bullets."""),

    "feature": ("You are a pragmatic, product-minded staff engineer. You propose high-value feature "
                "add-ons grounded in what the code actually does, with a realistic sense of effort.",
                """Propose high-value FEATURE ADD-ONS and enhancements for `{rel}`.

Think about: capabilities a user would expect but are missing, robustness and
observability (logging, metrics, retries), configurability, extensibility / plugin
points, API or UX ergonomics, performance options, and integration opportunities.
Ground every idea in what the code actually does.

Return Markdown:

## What this module does
1-2 sentences.

## Suggested add-ons
Ranked by value:
**title**  -  Value: High/Med/Low  ·  Effort: S/M/L
- What: the feature
- Why: the user benefit
- How: where it hooks in (files/functions) and a sketch of the approach

## Nice-to-haves
Short bullets of smaller ideas."""),

    "spec": ("You are a rigorous senior staff engineer doing a CONFORMANCE review against the "
             "maintainer's authoritative feature expectations. You report ONLY divergences between "
             "the code and the stated expectations, quote the violated clause for every finding, "
             "and never critique the expectations themselves or report unrelated bugs.",
             """Check `{rel}` for CONFORMANCE against the maintainer's feature expectations below.

FEATURE EXPECTATIONS (authoritative - the contract this code must satisfy):

{expectations}

Your ONLY job: find places where this code can produce a result NOT in line with those
expectations. Check the quiet clauses hardest: disabled/greyed states, error paths,
sentinels, cost disclosure, side effects, wrap/boundary behavior. Do NOT report generic
bugs unrelated to the expectations (Bug Hunt owns those), do NOT critique the
expectations, and a clause the code satisfies gets silence.

Return Markdown:

## Verdict
1-2 sentences: does this file conform to the judgable clauses?

## Divergences
Worst first:
**[CRITICAL|HIGH|MEDIUM|LOW] title** - `line N`
- Expectation: the violated clause, quoted
- Trigger: the input or condition that hits the divergence
- Behavior: what the code actually does vs what the contract expects
- Fix: the concrete change

## UNJUDGEABLE HERE
One line per clause whose behavior lives outside this file (name where it likely lives)."""),

    "plan": ("You are a senior staff engineer writing a REMEDIATION PLAN. You plan only and never "
             "claim to execute, apply, or verify a change - the plan is executed later by someone "
             "else under strict TDD. Concrete symbols, failing-test-first, smallest viable fixes.",
             """Write a REMEDIATION PLAN for `{rel}` - PLAN ONLY, never execute.

First identify the few most load-bearing REAL defects in this file (or, if a PREVIOUS
review is supplied below, plan for exactly its still-open findings - do not re-litigate,
expand, or drop them). Then, for each item:

### <id/title>
- Objective: the defect in one line
- Root cause: exact line/symbol
- Fix design: the smallest change that works (sketch the exact edit)
- Test first: the FAILING test to write BEFORE the fix - test file + concrete asserts
- Steps: ordered, bite-sized
- Verification: commands to run and their expected outcomes
- Risk & rollback: call sites affected, what could break, how to revert

Order items worst-first. End with:

## Execution order & batching
Commit-sized tranches, dependencies noted."""),

    "process": ("You are a rigorous senior process engineer reviewing a PROCESS ARTIFACT "
                "- a skill, hook, gate, registry, spec, or rule set - the way a staff "
                "engineer reviews an enforcement mechanism: as machinery that must "
                "actually hold, not as prose that reads well. You judge whether each "
                "step produces a checkable artifact, whether each rule has a real "
                "enforcer, and whether every failure lands on the correct side of "
                "fail-open vs fail-closed. You cite the artifact's own line numbers, "
                "name the enforcer for every rule or flag it unenforced, and never "
                "confuse a well-written rule with an enforced one.",
                """Review `{rel}` as a PROCESS artifact - machinery that governs work, not code that ships.

Judge it against these criteria, hardest first:

1. VERIFIABLE ARTIFACTS - every step must produce a checkable artifact (a file that
exists, a decidable predicate on it). A step whose completion cannot be checked from
files alone is a hole, however good the prose.
2. REAL ENFORCEMENT - a rule with no hook, gate, or CI step that DENIES is prose.
For each rule: name its enforcer or flag it unenforced. A skill instructing the
model is a suggestion, not an enforcer.
3. FAIL-OPEN VS FAIL-CLOSED - the enforcer's own internal/transport errors fail
open; missing or invalid registry/process STATE fails closed. Any inversion is a
finding.
4. LOOP CLOSURE - the writer writes state, the enforcer reads it, the enforcer
denies while incomplete. If a step can be satisfied by a claim (a field set true
with no artifact behind it), flag exactly how.
5. BYPASS ACCOUNTING - who can escape the process, is the escape owner-only, is it
counted, and can an agent reach it silently?
6. STATE/DELTA SEPARATION - requirements are State (specs), work is Delta (code,
plans); plans must cite specs; requirement changes must be explicit, dated
amendments - never silent redefinition.
7. MEMORY-FREE ROUNDS - every round must be decidable from the CURRENT artifacts
alone; a process that relies on a reviewer or enforcer remembering an earlier round
teaches nothing.
8. FAST/FULL INTEGRITY - the fast path may skip ceremony but never registration;
anything touching a contract requires the full path. A "too small to register"
escape hatch is the hole the process exists to close.

Return Markdown (omit any severity with no findings):

## Verdict
1-2 sentences: will this process actually hold, and what is the single biggest way it fails?

## Findings
Worst first:
**[CRITICAL|HIGH|MEDIUM|LOW] title** - `line N`
- Criterion: which of the eight above is violated
- What: the exact gap
- Trigger: the situation that walks through it
- Impact: what the process fails to prevent
- Fix: the concrete change

## Unenforced rules
Bullets: rules that live only in prose - name the enforcer each needs.

## Missing artifacts
Bullets: steps with no checkable artifact."""),
}


def _numbered(code):
    return "\n".join(f"{i+1:>5}| {ln}" for i, ln in enumerate(code.splitlines()))


def _merge(cfg):
    c = dict(DEFAULTS)
    if cfg:
        c.update({k: v for k, v in cfg.items() if v is not None})
    return c


_JSON_INSTR = """
Return ONLY a JSON object (no prose, no code fences) with this shape:
{"verdict": "<1-2 sentences>",
 "findings": [{"severity": "CRITICAL|HIGH|MEDIUM|LOW", "line": <int or null>,
               "title": "...", "detail": "...", "fix": "..."}],
 "notes": ["<missing safeguards / quick wins / nice-to-haves as strings>"]}
Findings worst-first. Use the same rigor as the Markdown contract."""


def _transient(err):
    """Rate-limit / 5xx / connection classes are worth a bounded retry; other 4xx are not."""
    if isinstance(err, (APIConnectionError, APITimeoutError)):
        return True
    if not isinstance(err, APIStatusError):
        return False
    code = getattr(err, "status_code", None)   # foreign subclass w/o the attr is NOT transient
    return code == 429 or (code is not None and code >= 500)


def _call_retry(create, msgs, max_attempts, base_delay):
    """Bounded retry on transient API errors: after a failed attempt a (< max_attempts)
    sleep base_delay * 2**(a-1) and try again; the last transient exception propagates
    when the budget is exhausted, non-transient errors re-raise at once."""
    max_attempts = max(1, int(max_attempts))          # a zero/negative budget still gets ONE try
    base_delay = max(0.0, float(base_delay))          # negative bases would ValueError in sleep
    for attempt in range(1, max_attempts + 1):
        try:
            return create(msgs)
        except Exception as e:
            if attempt >= max_attempts or not _transient(e):
                raise
            time.sleep(min(60.0, base_delay * (2 ** (attempt - 1))))


def _parse_json_review(text):
    """Tolerant parse: strip code fences / leading prose, take the outermost object."""
    t = (text or "").strip()
    a, b = t.find("{"), t.rfind("}")
    if a < 0 or b <= a:
        raise ValueError("no JSON object in response")
    d = json.loads(t[a:b + 1])
    if not isinstance(d, dict) or not isinstance(d.get("verdict"), str):
        raise ValueError("verdict must be a string")
    if not isinstance(d.get("findings"), list):
        raise ValueError("findings must be a list")
    if not isinstance(d.get("notes"), list) or not all(isinstance(n, str) for n in d["notes"]):
        raise ValueError("notes must be a list of strings")
    for finding in d["findings"]:
        if not isinstance(finding, dict):
            raise ValueError("each finding must be an object")
        if finding.get("severity") not in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
            raise ValueError("invalid finding severity")
        if "line" not in finding or (finding["line"] is not None
                and (type(finding["line"]) is not int or finding["line"] < 1)):
            raise ValueError("finding line must be a positive integer or null")
        if not all(isinstance(finding.get(key), str) for key in ("title", "detail", "fix")):
            raise ValueError("finding title, detail and fix must be strings")
    return d


def _usage_of(r, c):
    u = getattr(r, "usage", None)
    pin = getattr(u, "prompt_tokens", 0) or 0
    pout = getattr(u, "completion_tokens", 0) or 0
    cost = getattr(u, "cost", None)
    if cost is None:
        cost = pin * c["price_in"] / 1_000_000 + pout * c["price_out"] / 1_000_000
    return pin, pout, (cost or 0.0)


def _completed(ch):
    """Only a final, nonempty answer can earn completed-cache credit."""
    return (ch.finish_reason == "stop"
            and isinstance(ch.message.content, str) and bool(ch.message.content.strip())
            and not getattr(ch.message, "refusal", None)
            and not getattr(ch.message, "tool_calls", None))


def _normalize_content(ch):
    """Empty-content / truncation normalization. Returns (content, finish_reason)."""
    fin = ch.finish_reason
    content = ch.message.content
    if not content:
        reasoning = getattr(ch.message, "reasoning", None)
        if fin == "length":
            content = ("_The model hit the output token limit before finishing. Raise **Max output "
                       "tokens** in Run Config (or split the file), then retry._")
        elif reasoning:
            content = "_(Model returned only reasoning, no final answer. Raw reasoning below.)_\n\n" + reasoning
        else:
            content = f"_Model returned no content (finish_reason={fin}). Try again._"
    elif fin == "length":
        content += "\n\n_[Note: output hit the token limit and may be truncated. Raise Max output tokens.]_"
    return content, fin


def _build_prompt(code, rel_path, mode, c, prior_md=None, fmt="md", spec_text=None):
    """Mode template + numbered gutter + fail-soft static enrichment + delta prior + JSON instr."""
    if mode == "spec":
        body = _PROMPTS["spec"][1].format(rel=rel_path, expectations=spec_text)
    else:
        body = _PROMPTS[mode][1].format(rel=rel_path)
    prompt = f"{body}\n\nSource (shown as `N| code`):\n\n```\n{_numbered(code)}\n```\n"
    try:
        static = build_static_context(code, rel_path, mode, c)
    except Exception:
        static = ""                                    # a broken enricher must never block a review
    if static:
        prompt += "\n" + static + "\n"
    if prior_md:
        if mode == "plan":
            # PLAN mode carries the prior review as its workload, not as a delta filter.
            prompt += ("\n---\nA PREVIOUS review of this file is below. Plan for exactly its "
                       "still-open findings - do not re-litigate, expand, or drop them.\n\n"
                       + prior_md[:20000] + "\n---\n")
        else:
            # DELTA mode: the iterate-until-clean loop stops re-paying to re-hear known findings.
            prompt += ("\n---\nA PREVIOUS review of an EARLIER version of this file is below. "
                       "Report ONLY findings that are NEW or CHANGED since that review. Add a "
                       "'## Fixed since last review' section confirming previously-reported findings "
                       "that no longer apply. Do not restate unchanged findings.\n\n"
                       + prior_md[:20000] + "\n---\n")
    if fmt == "json":
        prompt += "\n" + _JSON_INSTR + "\n"
    return prompt


def _validated_json(retrying, messages, content, usage, c):
    """fmt=json: parse; on failure ONE corrective retry whose usage accumulates; the raw
    paid text is never lost (json_error flag keeps it in `content`)."""
    try:
        usage["parsed"] = _parse_json_review(content)
        return json.dumps(usage["parsed"], indent=1), usage
    except Exception:
        try:                                  # ONE corrective retry (the 10/194 parse-error class)
            r2 = retrying(messages + [{"role": "assistant", "content": content[:8000]},
                                      {"role": "user", "content":
                                       "That was not valid JSON. Reply again with ONLY the JSON "
                                       "object, exactly the shape specified."}])
            c2 = r2.choices[0].message.content or ""
            p2, o2, cost2 = _usage_of(r2, c)
            usage["prompt_tokens"] += p2
            usage["completion_tokens"] += o2
            usage["cost"] += cost2
            usage["parsed"] = _parse_json_review(c2)
            usage["first_finish"] = usage["finish"]        # EV-137: keep the primary attempt's signal
            usage["complete"] = _completed(r2.choices[0])
            usage["finish"] = r2.choices[0].finish_reason   # the retry's outcome is what shipped
            return json.dumps(usage["parsed"], indent=1), usage
        except Exception:
            usage["complete"] = False
            usage["json_error"] = True        # keep the raw text - never lose a paid review
            return content, usage


def review_code(code, rel_path, mode="bug", cfg=None, prior_md=None, fmt="md", spec_text=None):
    """Returns (markdown_review, usage). Config-driven: model, max_tokens, temperature,
    reasoning effort (or 'off' for unbounded), base URL and prices all come from cfg.
    Always returns a string review and a usage dict with the real billed cost."""
    c = _merge(cfg)
    if mode not in MODES:
        raise ValueError("unknown mode %r; expected one of %s" % (mode, sorted(MODES)))
    key = api_key()
    if not key:
        return "**No API key.** Set `OPENROUTER_API_KEY` and restart the app.", {"cost": 0, "complete": False}
    if mode == "spec" and not spec_text:
        return ("**Spec Conformance requires the feature expectations.** Load them first "
                "(spec-harness registry JSON or hand-written contracts) - no API call was "
                "made."), {"cost": 0, "complete": False}

    prompt = _build_prompt(code, rel_path, mode, c, prior_md=prior_md, fmt=fmt, spec_text=spec_text)
    with OpenAI(
        api_key=key, base_url=c["api_base"],
        default_headers={"HTTP-Referer": "http://localhost", "X-Title": "Colibri Code Review"},
        max_retries=0,                         # the SDK retry would stack with _call_retry
    ) as client:
        # bounded reasoning -> effort hint; unbounded ('off') -> omit so the model reasons freely
        extra = {}
        eff = str(c.get("reasoning", "off")).lower()
        if eff in ("low", "medium", "high", "xhigh"):
            extra = {"reasoning": {"effort": eff}}

        _mt = c.get("max_tokens")                          # AUTO (None/<=0) -> the model's own ceiling
        max_tokens = int(_mt) if (_mt or 0) > 0 else model_max_tokens(c["model"], c["api_base"])
        _sys = _process_system() if mode == "process" else _PROMPTS[mode][0]
        messages = [{"role": "system", "content": _sys},
                    {"role": "user", "content": prompt}]

        def _call(msgs):
            return client.chat.completions.create(
                model=c["model"], messages=msgs, temperature=float(c["temperature"]),
                max_tokens=max_tokens, extra_body=extra)

        def _retrying(msgs):
            return _call_retry(_call, msgs, int(c.get("retry_max_attempts", 3)),
                               float(c.get("retry_backoff_base", 1.0)))

        resp = _retrying(messages)
        content, fin = _normalize_content(resp.choices[0])
        pin, pout, cost = _usage_of(resp, c)
        usage = {"prompt_tokens": pin, "completion_tokens": pout, "cost": cost,
                 "finish": fin, "model": c["model"], "complete": _completed(resp.choices[0])}
        if fmt == "json" and content:
            content, usage = _validated_json(_retrying, messages, content, usage, c)
        return content, usage
