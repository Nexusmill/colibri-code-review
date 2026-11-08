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


def test_scanner_patterns_pick_up_md(tmp_path):
    (tmp_path / "SKILL.md").write_text("# s\n" * 20, encoding="utf-8")
    rows = scanner.scan(str(tmp_path), ["*.md"])
    assert any(r["rel"] == "SKILL.md" for r in rows)
