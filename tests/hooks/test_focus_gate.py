"""focus_gate: changing FOCUS.md without a reflect in this session gets a reminder."""
from __future__ import annotations

import os
import time
from pathlib import Path

import pytest

from ai_mem.hooks import focus_gate


@pytest.fixture(autouse=True)
def _state(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AI_MEM_PATH", str(tmp_path / "state"))


def _focus(tmp_path: Path) -> Path:
    records = tmp_path / "area" / "docs" / "records"
    records.mkdir(parents=True)
    return records / "FOCUS.md"


def _write(path: Path, session: str = "s1", tool: str = "Write") -> dict | None:
    return focus_gate.handle({"hook_event_name": "PostToolUse", "session_id": session, "tool_name": tool,
                              "tool_input": {"file_path": str(path)}})


def _reflect(session: str = "s1") -> None:
    focus_gate.handle({"hook_event_name": "UserPromptExpansion", "session_id": session, "command_name": "fabrica:reflect"})


def _reminded(out: dict | None) -> bool:
    if not out:
        return False
    specific = out["hookSpecificOutput"]
    return set(specific) == {"hookEventName", "additionalContext"} and "/fabrica:reflect" in specific["additionalContext"]


def test_focus_write_without_reflect_gets_a_reminder(tmp_path: Path) -> None:
    assert _reminded(_write(_focus(tmp_path)))


def test_every_unmarked_focus_write_is_reminded(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    assert _reminded(_write(focus))
    assert _reminded(_write(focus, tool="Edit"))


def test_typed_reflect_silences_the_reminder(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    _reflect()
    assert _write(focus) is None
    assert _write(focus, tool="Edit") is None


def test_model_invoked_reflect_silences_the_reminder(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    focus_gate.handle({"hook_event_name": "PostToolUse", "session_id": "s1", "tool_name": "Skill",
                       "tool_input": {"skill": "fabrica:reflect"}})
    assert _write(focus) is None


def test_a_second_focus_write_after_a_reflect_is_not_reminded(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    _reflect()
    assert _write(focus) is None
    assert focus_gate.handle({"hook_event_name": "Stop", "session_id": "s1"}) is None
    assert _write(focus) is None


def test_other_sessions_skills_and_files_are_not_affected(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    _reflect()
    assert _reminded(_write(focus, session="s2"))
    focus_gate.handle({"hook_event_name": "UserPromptExpansion", "session_id": "s3", "command_name": "fabrica:tidy"})
    assert _reminded(_write(focus, session="s3"))
    other = focus.parent / "BACKLOG.md"
    assert _write(other, session="s4") is None
    stray = tmp_path / "notes" / "FOCUS.md"
    assert _write(stray, session="s4") is None


def test_hostile_or_missing_input_never_raises(tmp_path: Path) -> None:
    assert focus_gate.handle({"hook_event_name": "PostToolUse", "session_id": "../x", "tool_name": "Write",
                              "tool_input": {"file_path": str(_focus(tmp_path))}}) is None
    assert focus_gate.handle({"hook_event_name": "PostToolUse", "session_id": "s1", "tool_name": "Write", "tool_input": "x"}) is None
    assert focus_gate.handle({}) is None


def test_a_moved_records_directory_is_still_reminded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AI_MEM_ADR_DIR", "notes/adr")
    records = tmp_path / "area" / "notes" / "adr"
    records.mkdir(parents=True)
    assert _reminded(_write(records / "FOCUS.md"))


def test_a_week_old_marker_is_pruned_when_a_reflect_marks(tmp_path: Path) -> None:
    _reflect("old")
    marker = focus_gate._marker("old")
    old = time.time() - 8 * 86400
    os.utime(marker, (old, old))
    _reflect("recent")
    _reflect("new")
    assert not marker.exists() and focus_gate._marker("recent").is_file() and focus_gate._marker("new").is_file()


def test_a_non_reflect_skill_leaves_the_session_unmarked(tmp_path: Path) -> None:
    focus = _focus(tmp_path)
    focus_gate.handle({"hook_event_name": "PostToolUse", "session_id": "s1", "tool_name": "Skill",
                       "tool_input": {"skill": "fabrica:tidy"}})
    assert _reminded(_write(focus))
