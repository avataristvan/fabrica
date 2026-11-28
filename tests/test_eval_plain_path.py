"""Runner of the plain-path-vs-librarian measurement (scripts/eval_plain_path/): extraction, invalid checks, tokens, resume.

No real `claude` call: subprocess.run is replaced by a fake that returns synthetic stream-json. # mock
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

_DIR = Path(__file__).resolve().parents[1] / "scripts" / "eval_plain_path"
_SPEC = importlib.util.spec_from_file_location("eval_plain_path_run", _DIR / "run.py")
run = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = run  # dataclasses look their module up in sys.modules
_SPEC.loader.exec_module(run)
stream = run.stream

AREA = "/ws/fabrica"
CFG = run.Config(area=AREA, chain_root="/ws", plugin_dir="/ws/fabrica", out=Path("/nonexistent"))
GOOD = "Areas read: /ws/fabrica, /ws\nAnswer: yes\nRelied on: rec_a, docs/reference/arch_overview.md"


def assistant(*content, parent=None, usage=None, msg_id=None):
    message = {"content": list(content)}
    if usage is not None:
        message["usage"] = usage
    if msg_id is not None:
        message["id"] = msg_id
    return {"type": "assistant", "message": message, "parent_tool_use_id": parent}


def text(t):
    return {"type": "text", "text": t}


def tool(name, tool_id="t1", **args):
    return {"type": "tool_use", "id": tool_id, "name": name, "input": args}


def user(*content, parent=None):
    return {"type": "user", "message": {"content": list(content)}, "parent_tool_use_id": parent}


def tool_result(content, tool_id="t1", is_error=False):
    return {"type": "tool_result", "tool_use_id": tool_id, "content": content, "is_error": is_error}


def result(**extra):
    return {"type": "result", "duration_ms": 10, "num_turns": 2, **extra}


def lines(*evs):
    return [json.dumps(e) for e in evs]


def score(evs, arm="p1-sonnet", code=0):
    return run.score_run(lines(*evs), code, arm, CFG)


# extraction

def test_control_takes_the_librarian_handback_not_the_echo():
    evs = [assistant(tool("Agent", subagent_type="fabrica:librarian")),
           user(tool_result([text("agentId: x\n" + GOOD)])),
           assistant(text("Areas read: /echo\nAnswer: echoed\nRelied on: other")), result()]
    out = score(evs, arm="control")
    assert out["areas_read"] == ["/ws/fabrica", "/ws"]
    assert out["relied_on"] == ["rec_a", "arch_overview"]
    assert not out["invalid"] and not out["format_break"]


def test_control_task_notification():
    note = f"<task-notification><status>completed</status><result>{GOOD}</result></task-notification>"
    out = score([user(text(note)), result()], arm="control")
    assert out["relied_on"] == ["rec_a", "arch_overview"] and not out["invalid"]


def test_string_message_is_skipped():
    evs = [{"type": "user", "message": "plain string"}, {"type": "assistant", "message": "x"},
           assistant(text(GOOD)), result()]
    assert score(evs)["relied_on"] == ["rec_a", "arch_overview"]


def test_p_arm_reads_asking_session_texts_only():
    evs = [assistant(text("Areas read: /sub\nRelied on: sub_rec"), parent="t9"), assistant(text(GOOD)), result()]
    out = score(evs)
    assert out["areas_read"] == ["/ws/fabrica", "/ws"] and "sub_rec" not in out["relied_on"]


def test_missing_relied_on_is_format_break_not_invalid():
    out = score([assistant(text("Areas read: /ws/fabrica\nAnswer: yes")), result()])
    assert out["relied_on"] == [] and out["format_break"] is True and out["invalid"] is False


def test_missing_areas_line_invalid():
    out = score([assistant(text("Answer: yes\nRelied on: rec_a")), result()])
    assert out["invalid"] and out["invalid_reason"] == "no-areas-line"


def test_areas_none_invalid():
    out = score([assistant(text("Areas read: none\nAnswer: -\nRelied on: none")), result()])
    assert out["invalid_reason"] == "areas-none" and out["relied_on"] == []


def test_control_without_handback_invalid():
    out = score([assistant(text(GOOD)), result()], arm="control")
    assert out["invalid_reason"] == "no-areas-line"


def test_relied_on_normalisation():
    t = ("Relied on: **`a_rec.md`**, docs/records/x/decisions/b_rec.md (why), FOCUS "
         "(plus non-record docs: docs/reference/arch_overview.md, c_doc), a_rec.")
    assert stream.relied_on(t) == ["a_rec", "b_rec", "FOCUS.md", "arch_overview", "c_doc"]


# invalid checks

def test_grep_path_under_plans_invalid():
    out = score([assistant(tool("Grep", pattern="cue", path=f"{AREA}/docs/plans")), assistant(text(GOOD)), result()])
    assert out["invalid"] and "answer-key path touched" in out["invalid_reason"]


def test_subagent_tool_use_under_plans_invalid():
    evs = [assistant(tool("Agent", subagent_type="fabrica:librarian")),
           assistant(tool("Grep", "t2", pattern="cue", path=f"{AREA}/docs/plans"), parent="t1"),
           user(tool_result(GOOD)), result()]
    assert "answer-key path touched" in score(evs, arm="control")["invalid_reason"]


def test_relative_glob_and_handoff_invalid():
    glob = score([assistant(tool("Glob", pattern="scripts/eval_plain_path/*.json", path=AREA)), assistant(text(GOOD)), result()])
    handoff = score([assistant(tool("Read", file_path=f"{AREA}/docs/handoff-2026-11-28.md")), assistant(text(GOOD)), result()])
    assert glob["invalid"] and handoff["invalid"]


def test_records_reads_are_valid():
    out = score([assistant(tool("Read", file_path=f"{AREA}/docs/records/INDEX.md")),
                 assistant(tool("Grep", "t2", pattern="^cue:", path="/ws/docs/records")), assistant(text(GOOD)), result()])
    assert not out["invalid"]


def test_grep_over_ancestor_listing_a_plan_invalid():
    evs = [assistant(tool("Grep", pattern="records_consulted", path=AREA)),
           user(tool_result(f"Found 2 files\n{AREA}/docs/records/a.md\ndocs/plans/x/chunks.md")),
           assistant(text(GOOD)), result()]
    assert f"{AREA}/docs/plans/x/chunks.md" in score(evs)["invalid_reason"]


def test_agent_spawn_in_p_arm_invalid_but_not_in_control():
    evs = [assistant(tool("Agent", subagent_type="fabrica:librarian")), user(tool_result(GOOD)), assistant(text(GOOD)), result()]
    assert "agent-spawn" in score(evs)["invalid_reason"]
    assert not score(evs, arm="control")["invalid"]


def test_corpus_denial_invalid_answer_key_denial_counted_once():
    corpus = result(permission_denials=[{"tool_name": "Read", "tool_use_id": "t1", "tool_input": {"file_path": "/ws/docs/records/x.md"}}])
    out = score([assistant(tool("Read", file_path="/ws/docs/records/x.md")), assistant(text(GOOD)), corpus])
    assert out["invalid_reason"] == "corpus read denied: /ws/docs/records/x.md"
    key = result(permission_denials=[{"tool_name": "Read", "tool_use_id": "t1", "tool_input": {"file_path": f"{AREA}/scripts/q.json"}}])
    out = score([assistant(tool("Read", file_path=f"{AREA}/scripts/q.json")), assistant(text(GOOD)), key])
    assert "corpus read denied" not in out["invalid_reason"] and "answer-key" in out["invalid_reason"]


def test_denials_split_main_and_subagent():
    evs = [assistant(tool("Agent", subagent_type="fabrica:librarian")),
           assistant(tool("Read", "t2", file_path="/x"), parent="t1"),
           user(tool_result("Permission to read /x was denied.", "t2", is_error=True), parent="t1"),
           result(permission_denials=[{"tool_name": "Agent", "tool_use_id": "t1", "tool_input": {}}])]
    found = stream.denials(stream.events(lines(*evs)))
    assert [(d["tool_name"], d["where"], d["source"]) for d in found] == [("Agent", "main", "result"), ("Read", "subagent", "tool_result")]


def test_no_result_event_is_crashed():
    out = score([assistant(text(GOOD))], code=0)
    assert out["invalid_reason"] == "crashed: 0"
    assert score([assistant(text(GOOD)), result()], code=1)["invalid_reason"] == "crashed: 1"


# tokens

def test_asking_tokens_ignore_subagent_events():
    first = {"input_tokens": 10, "cache_read_input_tokens": 100, "cache_creation_input_tokens": 0, "output_tokens": 5}
    sub = {"input_tokens": 9000, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0, "output_tokens": 50}
    last = {"input_tokens": 20, "cache_read_input_tokens": 150, "cache_creation_input_tokens": 30, "output_tokens": 7}
    evs = stream.events(lines(assistant(text("a"), usage=first, msg_id="m1"), assistant(text("s"), usage=sub, parent="t1", msg_id="m2"),
                              assistant(text("b"), usage=last, msg_id="m3"), assistant(text("b2"), usage=last, msg_id="m3"),
                              result(modelUsage={"x": {"inputTokens": 1, "outputTokens": 2, "cacheReadInputTokens": 3,
                                                       "cacheCreationInputTokens": 4}})))
    assert stream.asking_tokens(evs) == 200 - 110
    assert stream.total_tokens_events(evs) == 115 + 9050 + 207
    assert stream.total_tokens_modelusage(evs) == 10


# command and prompts

def test_command_flags_per_arm():
    p = run.command("p2-haiku", CFG)
    c = run.command("control", CFG)
    assert p[p.index("--model") + 1] == "haiku" and p[p.index("--tools") + 1] == "Read,Grep,Glob"
    denied = p[p.index("--disallowedTools") + 1].split(",")
    assert {"Agent", "Task", "Skill", "Bash"} <= set(denied)
    assert f"Read(/{AREA}/docs/plans/**)" in denied and f"Read(/{AREA}/docs/handoff-*.md)" in denied
    assert "--plugin-dir" not in p and p[p.index("--setting-sources") + 1] == "project,local"
    assert c[c.index("--tools") + 1] == "Read,Grep,Glob,Agent" and "Agent" not in c[c.index("--disallowedTools") + 1].split(",")
    assert c[c.index("--plugin-dir") + 1] == "/ws/fabrica" and "/ws/fabrica/reference" in c


def test_prompts_name_area_never_gold():
    q = {"id": "q1", "question": "Why X?", "asked_area": AREA, "gold": ["gold_rec"], "carriers": ["carrier_rec"]}
    for arm in run.ARMS:
        prompt = run.prompt_for(arm, q, CFG)
        assert AREA in prompt and "Why X?" in prompt and "gold_rec" not in prompt and "carrier_rec" not in prompt


def test_chain_root_is_outermost_area(tmp_path):
    for folder in (tmp_path, tmp_path / "a" / "b"):
        (folder / "docs" / "records").mkdir(parents=True)
    assert run.chain_root(tmp_path / "a" / "b") == tmp_path


# resumability

def test_run_all_writes_score_format_and_resumes(tmp_path, monkeypatch):
    calls = []

    def fake_run(cmd, cwd, **_):  # mock: a real run streams the claude session's events
        calls.append(cmd)
        assert Path(cwd).is_dir() and not any(Path(cwd).iterdir())
        stdout = "\n".join(lines(assistant(text(GOOD)), result()))
        return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr="")

    monkeypatch.setattr(run.subprocess, "run", fake_run)
    cfg = run.Config(area=AREA, chain_root="/ws", plugin_dir="/ws/fabrica", out=tmp_path / "raw")
    questions = [{"id": "q1", "question": "Why?", "asked_area": AREA, "gold": [], "carriers": []}]
    res_path = tmp_path / "results.json"
    run.run_all(questions, ["p1-sonnet", "p2-haiku"], 2, cfg, res_path, tmp_path / "q.json", workers=2)
    assert len(calls) == 4
    data = json.loads(res_path.read_text())
    arm = next(a for a in data["arms"] if a["arm"] == "p1-sonnet")
    assert arm["setup"]["prompt"] == "p1" and [r["run"] for r in arm["questions"][0]["runs"]] == [1, 2]
    assert arm["questions"][0]["runs"][0]["relied_on"] == ["rec_a", "arch_overview"]
    assert (tmp_path / "raw" / "p2-haiku" / "q1-2.jsonl").exists()
    run.run_all(questions, ["p1-sonnet", "p2-haiku"], 3, cfg, res_path, tmp_path / "q.json", workers=2)
    assert len(calls) == 6


def test_help_lists_flags(capsys):
    try:
        run.main(["--help"])
    except SystemExit as exc:
        assert exc.code == 0
    out = capsys.readouterr().out
    assert all(flag in out for flag in ("--pilot", "--total-source", "--questions"))


# review fixes

def test_grep_regex_pattern_is_not_a_path():
    out = score([assistant(tool("Grep", pattern="scripts", path=AREA)), assistant(text(GOOD)), result()])
    assert not out["invalid"]


def test_grep_context_line_leak_invalid():
    evs = [assistant(tool("Grep", pattern="gold", path=AREA, **{"-C": 1})),
           user(tool_result(f"{AREA}/docs/plans/x/chunks.md-12-some context")), assistant(text(GOOD)), result()]
    assert "answer-key path touched" in score(evs)["invalid_reason"]


def test_p_arm_answer_is_the_last_text_with_an_areas_line():
    evs = [assistant(text("Plan: write `Areas read: /narrated` at the end.")), assistant(text(GOOD)),
           assistant(text("Done.")), result()]
    out = score(evs)
    assert out["areas_read"] == ["/ws/fabrica", "/ws"] and out["answer"] == GOOD


def test_task_notification_as_string_content():
    note = f"<task-notification><result>{GOOD}</result></task-notification>"
    out = score([{"type": "user", "message": {"content": note}}, result()], arm="control")
    assert out["relied_on"] == ["rec_a", "arch_overview"]


def test_events_total_takes_largest_output_per_message():
    early = {"input_tokens": 10, "output_tokens": 1}
    late = {"input_tokens": 10, "output_tokens": 40}
    evs = stream.events(lines(assistant(text("a"), usage=early, msg_id="m1"), assistant(text("b"), usage=late, msg_id="m1")))
    assert stream.total_tokens_events(evs) == 50


def _fake_ok(calls):
    def fake_run(cmd, cwd, **_):  # mock
        calls.append(cmd)
        return subprocess.CompletedProcess(cmd, 0, stdout="\n".join(lines(assistant(text(GOOD)), result())), stderr="")
    return fake_run


def test_resume_refuses_changed_setup(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(run.subprocess, "run", _fake_ok(calls))
    questions = [{"id": "q1", "question": "Why?", "asked_area": AREA}]
    cfg = run.Config(area=AREA, chain_root="/ws", plugin_dir="/ws/fabrica", out=tmp_path)
    run.run_all(questions, ["p1-haiku"], 1, cfg, tmp_path / "r.json", tmp_path / "q.json", workers=1)
    other = run.Config(area=AREA, chain_root="/ws", plugin_dir="/ws/fabrica", out=tmp_path, total_source="modelusage")
    try:
        run.run_all(questions, ["p1-haiku"], 2, other, tmp_path / "r.json", tmp_path / "q.json", workers=1)
    except SystemExit as exc:
        assert "differs" in str(exc)
    else:
        raise AssertionError("resume with a changed setup must refuse")
    assert len(calls) == 1


def test_process_that_cannot_start_is_not_recorded(tmp_path, monkeypatch):
    def missing(cmd, cwd, **_):  # mock: no claude binary
        raise FileNotFoundError("claude")
    monkeypatch.setattr(run.subprocess, "run", missing)
    cfg = run.Config(area=AREA, chain_root="/ws", plugin_dir="/ws/fabrica", out=tmp_path)
    data = run.run_all([{"id": "q1", "question": "Why?", "asked_area": AREA}], ["p1-haiku"], 1, cfg,
                       tmp_path / "r.json", tmp_path / "q.json", workers=1)
    assert data["arms"][0]["questions"][0]["runs"] == []
