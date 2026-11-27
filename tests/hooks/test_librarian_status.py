"""librarian_status: SubagentStop contract for the librarian's status line (grammar D1)."""
from __future__ import annotations

import pytest

from ai_mem.hooks import librarian_status as ls

OK = "Status: complete, areas: /a\nAnswer: x\nRelied on: none"


def _event(message, agent_type="fabrica:librarian", **extra):
    return {"agent_type": agent_type, "last_assistant_message": message, **extra}


def test_complete_is_silent() -> None:
    assert ls.handle(_event(OK)) is None


def test_decorated_line_is_tolerated() -> None:
    assert ls.handle(_event("**Status: complete, areas: /a**\nAnswer: x")) is None


def test_status_on_line_three_blocks() -> None:
    out = ls.handle(_event("Answer: x\nRelied on: none\nStatus: complete, areas: /a"))
    assert out["decision"] == "block"


def test_degraded_is_a_system_message_without_decision() -> None:
    out = ls.handle(_event("Status: degraded (navigation reference missing), areas: /x\nAnswer: y"))
    assert "navigation reference missing" in out["systemMessage"]
    assert "/x" in out["systemMessage"]
    assert "decision" not in out


def test_degraded_text_is_capped() -> None:
    out = ls.handle(_event("Status: degraded (" + "r" * 5000 + "), areas: /x"))
    assert len(out["systemMessage"]) < 1000


def test_missing_blocks_once() -> None:
    assert ls.handle(_event("Answer: x"))["decision"] == "block"
    out = ls.handle(_event("Answer: x", stop_hook_active=True))
    assert "systemMessage" in out and "decision" not in out


def test_other_agent_type_is_ignored() -> None:
    assert ls.handle(_event("Answer: x", agent_type="Explore")) is None
    assert ls.handle({"agent_type": 5, "last_assistant_message": "x"}) is None


def test_non_string_message_is_treated_as_missing_without_raising() -> None:
    assert ls.handle(_event(["x"]))["decision"] == "block"
    assert ls.handle(_event(None))["decision"] == "block"


@pytest.mark.parametrize("line,expected", [
    ("Status: complete, areas: /a, /b", {"status": "complete", "reason": None, "areas": "/a, /b"}),
    ("**Status: complete, areas: /a**", {"status": "complete", "reason": None, "areas": "/a"}),
    ("status: Degraded (navigation reference missing), areas: /a",
     {"status": "degraded", "reason": "navigation reference missing", "areas": "/a"}),
    ("Status: degraded (not read: foo (permission denied)), areas: none",
     {"status": "degraded", "reason": "not read: foo (permission denied)", "areas": "none"}),
    ("Status: complete", None),
    ("Status: complete, areas:", None),
    ("Status: degraded, areas: /a", None),
    ("Status: complete (x), areas: /a", None),
    ("```", None),
    ("Answer: x", None),
])
def test_parse_status_grammar(line, expected) -> None:
    assert ls.parse_status(line) == expected


def test_hostile_long_line_is_fast_and_a_miss() -> None:
    import time
    started = time.monotonic()
    assert ls.parse_status("Status: complete, areas: x" + " " * 200_000 + "y") is None
    assert time.monotonic() - started < 2


def test_decoration_only_at_the_line_edges() -> None:
    assert ls.parse_status("**Status:** complete, areas: x") is None  # pinned D1 grammar: label-only bold is a miss


def test_parse_status_checks_only_the_first_non_empty_line() -> None:
    assert ls.parse_status("\n\nStatus: complete, areas: /a")["status"] == "complete"
    assert ls.parse_status("Answer: x\nStatus: complete, areas: /a") is None


def test_find_status_finds_a_wrapped_line() -> None:
    wrapped = "<task-notification>\nresult:\nStatus: complete, areas: /a\nAnswer: x"
    assert ls.find_status(wrapped)["areas"] == "/a"
    assert ls.find_status("Answer: x\nRelied on: none") is None
