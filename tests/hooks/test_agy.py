"""agy: the Antigravity adapter reuses the Claude Code hooks and speaks Antigravity's protojson shapes."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from ai_mem.hooks import agy

ROOT = Path(__file__).resolve().parents[2]
CID = "ec33ebf9-0cba-4100-8142-c61503f6c587"


@pytest.fixture(autouse=True)
def _state(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AI_MEM_PATH", str(tmp_path / "state"))


def _area(tmp_path: Path) -> Path:
    area = tmp_path / "area"
    (area / "docs" / "records").mkdir(parents=True)
    return area


def _tool(name: str, path: Path, cid: str = CID) -> dict:
    return agy.handle({"hookEventName": "PostToolUse", "conversationId": cid,
                       "toolCall": {"id": "t1", "name": name, "args": {"Path": str(path)}}})


def _pre(num: int = 1, said: str = "", cid: str = CID) -> dict:
    return agy.handle({"hookEventName": "PreInvocation", "conversationId": cid, "invocationNum": num,
                       "lastUserInput": said})


def _injected(out: dict) -> str:
    assert set(out) == {"injectSteps"}
    (step,) = out["injectSteps"]
    return step["systemMessage"]["systemMessage"]


def test_session_start_uses_the_cwd_from_stdin(tmp_path: Path) -> None:
    area = _area(tmp_path)
    out = agy.handle({"hookEventName": "SessionStart", "conversationId": CID, "cwd": str(area / "sub")})
    text = _injected(out)
    assert text.startswith("[ai-mem]\n") and f"Area: {area}" in text


def test_session_start_falls_back_to_the_workspace_path(tmp_path: Path) -> None:
    area = _area(tmp_path)
    out = agy.handle({"hookEventName": "SessionStart", "workspacePaths": [str(area)]})
    assert f"Area: {area}" in _injected(out)


def test_session_start_outside_an_area_says_nothing(tmp_path: Path) -> None:
    assert agy.handle({"hookEventName": "SessionStart", "cwd": str(tmp_path)}) == {}
    assert agy.handle({"hookEventName": "SessionStart", "cwd": "relative/path"}) == {}


def test_focus_write_without_reflect_is_injected_at_the_next_model_call(tmp_path: Path) -> None:
    focus = _area(tmp_path) / "docs" / "records" / "FOCUS.md"
    focus.write_text("# Focus\n")
    assert _tool("write_to_file", focus) == {}
    assert "/fabrica:reflect" in _injected(_pre())
    assert _pre() == {}  # the queue is emptied once injected


def test_reading_the_reflect_skill_marks_the_session(tmp_path: Path) -> None:
    focus = _area(tmp_path) / "docs" / "records" / "FOCUS.md"
    focus.write_text("# Focus\n")
    _tool("view_file", tmp_path / "plugin" / "skills" / "reflect" / "SKILL.md")
    _tool("write_to_file", focus)
    assert _pre() == {}


def test_a_turn_starting_with_reflect_marks_the_session(tmp_path: Path) -> None:
    focus = _area(tmp_path) / "docs" / "records" / "FOCUS.md"
    focus.write_text("# Focus\n")
    assert _pre(0, "  /fabrica:reflect wrap up") == {}
    _tool("edit_file", focus)
    assert _pre() == {}
    assert _pre(1, "/reflect") == {}  # only invocation 0 carries the user's turn


def test_lint_finding_of_a_written_record_is_queued(tmp_path: Path) -> None:
    record = _area(tmp_path) / "docs" / "records" / "broken.md"
    record.write_text("no frontmatter\n")
    _tool("write_file", record)
    assert "ai-mem lint" in _injected(_pre())


def test_stop_reminds_once_after_an_edit_without_reflect(tmp_path: Path) -> None:
    _tool("write_to_file", _area(tmp_path) / "x.py")
    assert agy.handle({"hookEventName": "Stop", "conversationId": CID}) == {}
    assert "/reflect" in _injected(_pre(0))
    agy.handle({"hookEventName": "Stop", "conversationId": CID})
    assert _pre(0) == {}


def test_stop_is_silent_without_edits_or_after_reflect(tmp_path: Path) -> None:
    agy.handle({"hookEventName": "Stop", "conversationId": CID})
    assert _pre() == {}
    _pre(0, "/reflect")
    _tool("write_to_file", _area(tmp_path) / "x.py")
    agy.handle({"hookEventName": "Stop", "conversationId": CID})
    assert _pre() == {}


def test_a_write_outside_any_area_does_not_mark_the_session(tmp_path: Path) -> None:
    _area(tmp_path)
    _tool("write_to_file", tmp_path / "scratch" / "notes.md")
    assert not (tmp_path / "state" / "agy_edited").exists()
    agy.handle({"hookEventName": "Stop", "conversationId": CID})
    assert _pre() == {}


def test_unsafe_conversation_id_and_unknown_tools_do_nothing(tmp_path: Path) -> None:
    focus = _area(tmp_path) / "docs" / "records" / "FOCUS.md"
    focus.write_text("# Focus\n")
    assert _tool("write_to_file", focus, cid="../evil") == {}
    assert _tool("run_command", focus) == {}
    assert not (tmp_path / "state" / "agy_pending").exists()


def test_runner_prints_one_json_object_for_every_event(tmp_path: Path) -> None:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE_PLUGIN", "PYTHONPATH"))}
    env.update(AI_MEM_PATH=str(tmp_path / "state"), HOME=str(tmp_path / "home"), PLUGIN_ROOT=str(ROOT))
    area = _area(tmp_path)
    for payload in ('{"hookEventName": "SessionStart", "cwd": "%s"}' % area, '{"hookEventName": "Stop"}',
                    "{not json", "[]", ""):
        result = subprocess.run(["python3", "-I", "./hooks/run.py", "ai_mem.hooks.agy"], input=payload, cwd=ROOT,
                                env=env, capture_output=True, text=True, timeout=60)
        assert result.returncode == 0 and result.stderr == "", payload
        assert isinstance(json.loads(result.stdout), dict), payload


def test_root_hooks_json_routes_every_event_to_the_adapter() -> None:
    hooks = json.loads((ROOT / "hooks.json").read_text())["fabrica"]
    assert set(hooks) == {"SessionStart", "PreInvocation", "PostToolUse", "Stop"}
    command = "python3 ./hooks/run.py ai_mem.hooks.agy"
    for event in ("SessionStart", "PreInvocation", "Stop"):
        assert [h["command"] for h in hooks[event]] == [command]
    (group,) = hooks["PostToolUse"]
    assert set(group["matcher"].split("|")) == agy.WRITE_TOOLS | agy.READ_TOOLS
    assert [h["command"] for h in group["hooks"]] == [command]
