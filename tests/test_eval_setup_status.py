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


def test_string_result_areas():
    out = run.librarian_answers([_spawn(), _result("Areas read: /x, /y\nAnswer: -")])
    assert out == [{"status": "areas", "areas": ["/x", "/y"]}]


def test_list_result_with_wrapper_line():
    content = [{"type": "text", "text": "agentId: abc\nAreas read: /x\nAnswer: yes"}]
    out = run.librarian_answers([_spawn(), _result(content)])
    assert out == [{"status": "areas", "areas": ["/x"]}]


def test_background_same_line_shape_needs_no_normalisation():
    text = "<task-notification><status>completed</status><result>Areas read: /y\nAnswer: -</result></task-notification>"
    assert run.librarian_answers([_user_text(text)]) == [{"status": "areas", "areas": ["/y"]}]


def test_task_tool_name_and_status_priority():
    out = run.librarian_answers([_spawn(name="Task"), _result("Areas read: /x")])
    assert [a["status"] for a in out] == ["areas"]
    assert run.librarian_status(out + [{"status": "missing"}]) == "missing"
    assert run.librarian_status(out) == "areas"
    assert run.librarian_status([]) == "absent"


def test_assistant_quote_ignored():
    line = json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Areas read: /z"}]}})
    assert run.librarian_answers([line]) == []


def test_other_tool_result_ignored():
    assert run.librarian_answers([_spawn("r1", "Read", "Read"), _result("Answer: foo", "r1")]) == []


def test_answer_without_areas_line():
    assert run.librarian_answers([_spawn(), _result("Answer: nothing\nRelied on: none")]) == [{"status": "missing"}]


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
    text = "Agent fabrica:librarian prompt example:\nAreas read: /y\nAnswer: -"
    assert run.librarian_answers([_user_text(text)]) == []


def test_permission_denial_makes_a_run_invalid():
    denials = [{"tool_name": "Read", "tool_input": {"file_path": "/p/reference/navigating_records.md"}}]
    reason = run.invalid_reason_of([{"status": "areas", "areas": ["/x"]}], denials)
    assert "/p/reference/navigating_records.md" in reason
    assert run.invalid_reason_of([], [{"tool_name": "Bash", "tool_input": {"command": "x"}}]) is None


def test_missing_or_none_areas_line_makes_a_run_invalid():
    assert run.invalid_reason_of([{"status": "missing"}], []) == "librarian areas line missing"
    assert run.invalid_reason_of([{"status": "areas", "areas": []}], []) == "librarian areas line none"


def test_valid_run_has_no_reason_and_merged_areas():
    answers = [{"status": "areas", "areas": ["/x", "/y"]}, {"status": "areas", "areas": ["/y"]}]
    assert run.invalid_reason_of(answers, []) is None
    assert run.merged_areas(answers) == ["/x", "/y"]
    assert run.invalid_reason_of([], []) is None
