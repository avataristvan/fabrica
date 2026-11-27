"""Text contract of the librarian status line (agent, handoff protocol, setup pointer)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_librarian_defines_both_status_forms():
    text = _read("agents/librarian.md")
    assert "Status: complete, areas:" in text
    assert "Status: degraded (" in text


def test_handoff_protocol_holds_the_reaction_rule():
    text = _read("skills/handoff-protocol/SKILL.md")
    assert "degraded" in text
    assert "Reacting to the status line" in text


def test_setup_points_to_the_rule_without_restating_it():
    text = _read("skills/setup/SKILL.md")
    assert any("degraded" in line and "§1" in line for line in text.splitlines())
    assert "continue without the history check" not in text


def test_librarian_degraded_covers_only_its_own_scope():
    text = _read("agents/librarian.md")
    assert "outside the records scope" in text
    assert "Status: degraded (not read:" not in text
