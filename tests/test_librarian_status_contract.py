"""Text contract of the librarian areas line (agent, handoff protocol, setup pointer)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_librarian_defines_the_areas_line_and_not_read_entries() -> None:
    text = _read("agents/librarian.md")
    assert text.count("Areas read:") >= 2
    assert "not read:" in text
    assert "Status:" not in text


def test_handoff_protocol_holds_the_reaction_rule() -> None:
    text = _read("skills/handoff-protocol/SKILL.md")
    assert "Reacting to the areas line" in text
    assert "Status:" not in text


def test_setup_points_to_the_rule_without_restating_it() -> None:
    text = _read("skills/setup/SKILL.md")
    assert any("areas line" in line and "§1" in line for line in text.splitlines())
    assert "continue without the history check" not in text


def test_no_verdict_vocabulary_remains() -> None:
    for rel in ("agents/librarian.md", "skills/handoff-protocol/SKILL.md", "skills/setup/SKILL.md", "docs/reference/hooks.md",
                "docs/reference/glossary.md", "scripts/eval_setup/README.md"):
        assert "degr" + "aded" not in _read(rel).lower(), rel
