"""Text contract of the librarian areas line (agent, handoff protocol, setup pointer)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_answering_procedure_defines_the_areas_line_and_not_read_entries() -> None:
    text = _read("reference/answering_from_records.md")
    assert text.count("Areas read:") >= 2
    assert "not read:" in text
    assert "Status:" not in text


def test_librarian_is_a_thin_wrapper_around_the_procedure() -> None:
    text = _read("agents/librarian.md")
    assert "${CLAUDE_PLUGIN_ROOT}/reference/answering_from_records.md" in text
    assert "Areas read:" in text  # the one line a hook checks survives an unreadable reference
    assert "Considered, not used" not in text  # the shape itself is stated once, in the procedure


def test_handoff_protocol_holds_the_reaction_rule() -> None:
    text = _read("skills/handoff-protocol/SKILL.md")
    assert "Reacting to the areas line" in text
    assert "Status:" not in text


def test_setup_points_to_the_rule_without_restating_it() -> None:
    text = _read("skills/setup/SKILL.md")
    assert any("areas line" in line and "§1" in line for line in text.splitlines())
    assert "continue without the history check" not in text


def test_no_verdict_vocabulary_remains() -> None:
    for rel in ("agents/librarian.md", "reference/answering_from_records.md", "skills/handoff-protocol/SKILL.md", "skills/setup/SKILL.md", "docs/reference/hooks.md",
                "docs/reference/glossary.md", "scripts/eval_setup/README.md"):
        assert "degr" + "aded" not in _read(rel).lower(), rel


def test_librarian_reads_the_cues_of_the_whole_chain_in_its_first_step() -> None:
    """Named only in the reading procedure, the step was skipped in about half of the measured runs."""
    first_step = _read("agents/librarian.md").split("Your first step", 1)[1]
    assert "docs/records/CUES.md" in first_step and "every folder above it" in first_step


def test_librarian_searches_the_index_of_the_whole_chain_in_its_second_step() -> None:
    """Named only in the reading procedure, it covered every area in 26 of 56 real runs; as a second step in 12 of 12."""
    second_step = _read("agents/librarian.md").split("Your second step", 1)[1]
    assert "docs/records/INDEX.md" in second_step and "every one of them" in second_step
