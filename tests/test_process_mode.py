"""process-review flavor: mode wiring, prompt build, scanner pattern path."""
import scanner
from analyzer import MODES, _PROMPTS, _build_prompt, review_code


def test_modes_and_prompts_mirror():
    assert set(MODES) == set(_PROMPTS)
    assert MODES["process"] == "Process Review"


def test_process_prompt_builds_for_md_artifact():
    p = _build_prompt("# a skill\n", "skills/work-product/SKILL.md", "process", {})
    assert "skills/work-product/SKILL.md" in p
    assert "VERIFIABLE ARTIFACTS" in p
    assert "## Unenforced rules" in p


def test_unknown_mode_still_raises():
    import pytest
    with pytest.raises(ValueError):
        review_code("x = 1", "x.py", mode="nope")


def test_process_prompt_fetch_sends_non_bot_user_agent(tmp_path, monkeypatch):
    # 2026-11-23 (RED-first): the Langfuse persona fetch goes through the
    # Cloudflare edge, which bot-filters python-urllib's default UA (403) -
    # without an identifying UA every process review silently falls back to
    # the committed persona instead of the Langfuse-managed one.
    import json
    import urllib.request
    import analyzer
    captured = {}

    class FakeResp:
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False
        def read(self):
            return json.dumps({"prompt": {"prompt": "REMOTE PERSONA"}}).encode()

    def fake_urlopen(req, timeout=None):
        captured["ua"] = req.get_header("User-agent")
        captured["url"] = req.full_url
        return FakeResp()

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    ef = tmp_path / "lf.env"
    ef.write_text("LANGFUSE_PUBLIC_KEY=pk-test\nLANGFUSE_SECRET_KEY=sk-test\n"
                  "LANGFUSE_HOST=https://lf.example\n", encoding="utf-8")
    monkeypatch.setenv("COLIBRI_LANGFUSE_ENV", str(ef))
    analyzer._process_system._cache = None
    text = analyzer._process_system()
    assert text == "REMOTE PERSONA"
    # prompt names contain slashes - must be percent-encoded in the path
    assert "colibri%2Fprocess" in captured.get("url", ""), captured.get("url")
    assert captured.get("ua"), "persona fetch must send a User-Agent"
    assert not captured["ua"].startswith("Python-urllib"), \
        "default urllib UA is bot-filtered by the CF edge"


def test_scanner_patterns_pick_up_md(tmp_path):
    (tmp_path / "SKILL.md").write_text("# s\n" * 20, encoding="utf-8")
    rows = scanner.scan(str(tmp_path), ["*.md"])
    assert any(r["rel"] == "SKILL.md" for r in rows)
