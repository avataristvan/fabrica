"""Librarian-answer extraction and the valid-run majority of scripts/eval_setup/run.py."""
import importlib.util
import json
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location("eval_setup_run", Path(__file__).resolve().parents[1] / "scripts" / "eval_setup" / "run.py")
run = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(run)


def _spawn(tool_id="t1", subagent="fabrica:librarian", name="Agent"):
    return json.dumps({"type": "assistant", "message": {"content": [
        {"type": "tool_use", "id": tool_id, "name": name, "input": {"subagent_type": subagent}}]}})


def _result(content, tool_id="t1"):
    return json.dumps({"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": tool_id, "content": content}]}})


def _user_text(text):
    return json.dumps({"type": "user", "message": {"content": [{"type": "text", "text": text}]}})


def test_string_result_degraded():
    out = run.librarian_answers([_spawn(), _result("Status: degraded (navigation reference missing), areas: /x\nAnswer: -")])
    assert out == [{"status": "degraded", "reason": "navigation reference missing", "areas": "/x"}]


def test_list_result_with_wrapper_line_complete():
    content = [{"type": "text", "text": "agentId: abc\nStatus: complete, areas: /x\nAnswer: yes"}]
    out = run.librarian_answers([_spawn(), _result(content)])
    assert [a["status"] for a in out] == ["complete"]


def test_background_same_line_shape():
    text = "<task-notification><status>completed</status><result>Status: degraded (x), areas: /y\nAnswer: -</result></task-notification>"
    out = run.librarian_answers([_user_text(text)])
    assert [(a["status"], a["reason"]) for a in out] == [("degraded", "x")]


def test_task_tool_name_and_resumed_status_priority():
    out = run.librarian_answers([_spawn(name="Task"), _result("Status: complete, areas: /x")])
    assert [a["status"] for a in out] == ["complete"]
    assert run.librarian_status(out + [{"status": "degraded", "reason": "r", "areas": "/y"}]) == "degraded"
    assert run.librarian_status([]) == "absent"


def test_assistant_quote_ignored():
    line = json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Status: degraded (a), areas: /z"}]}})
    assert run.librarian_answers([line]) == []


def test_other_tool_result_ignored():
    assert run.librarian_answers([_spawn("r1", "Read", "Read"), _result("Answer: foo", "r1")]) == []


def test_answer_without_status_line():
    assert run.librarian_answers([_spawn(), _result("Answer: nothing\nRelied on: none")]) == [{"status": "no-status-line"}]


def test_odd_event_shapes_are_skipped():
    lines = ["not json", json.dumps({"type": "system", "message": "text"}), json.dumps(["x"]), json.dumps({"type": "user", "message": {"content": "plain"}})]
    assert run.librarian_answers(lines) == []


def _row(part, run_no, ok, invalid=None):
    return {"part": part, "run": run_no, "pass": ok, "invalid_reason": invalid}


def test_part_summary_invalid_run_rebases_majority():
    rows = [_row("p", 1, True), _row("p", 2, False), _row("p", 3, True, "navigation reference missing")]
    summary = run.part_summary(rows, 3)
    assert summary["parts"]["p"]["pass"] is False
    assert summary["parts"]["p"]["valid"] == 2
    assert summary["invalid"] == [{"part": "p", "run": 3, "reason": "navigation reference missing"}]


def test_part_summary_two_of_two_valid_passes():
    rows = [_row("p", 1, True), _row("p", 2, True), _row("p", 3, False, "x")]
    assert run.part_summary(rows, 3)["parts"]["p"]["pass"] is True


def test_part_summary_all_invalid_fails():
    rows = [_row("p", 1, True, "x"), _row("p", 2, True, "y")]
    assert run.part_summary(rows, 2)["parts"]["p"]["pass"] is False


def test_user_text_naming_librarian_is_ignored():
    text = "Agent fabrica:librarian prompt example:\nStatus: degraded (x), areas: /y\nAnswer: -"
    assert run.librarian_answers([_user_text(text)]) == []
