"""librarian_status: SubagentStop contract for the librarian's areas line."""
from __future__ import annotations

import pytest

from ai_mem.hooks import librarian_status as ls

OK = "Areas read: /a\nAnswer: x\nRelied on: none"


def _event(message, agent_type="fabrica:librarian", **extra):
    return {"agent_type": agent_type, "last_assistant_message": message, **extra}


def test_areas_line_is_silent() -> None:
    assert ls.handle(_event(OK)) is None


def test_none_is_still_a_line() -> None:
    assert ls.handle(_event("Areas read: none\nAnswer: x")) is None


def test_decorated_line_is_tolerated() -> None:
    assert ls.handle(_event("**Areas read: /a**\nAnswer: x")) is None


def test_areas_line_on_line_three_blocks() -> None:
    out = ls.handle(_event("Answer: x\nRelied on: none\nAreas read: /a"))
    assert out["decision"] == "block"
    assert "Areas read:" in out["reason"]


def test_missing_blocks_once() -> None:
    assert ls.handle(_event("Answer: x"))["decision"] == "block"
    out = ls.handle(_event("Answer: x", stop_hook_active=True))
    assert "Areas read" in out["systemMessage"] and "decision" not in out


def test_other_agent_type_is_ignored() -> None:
    assert ls.handle(_event("Answer: x", agent_type="Explore")) is None
    assert ls.handle({"agent_type": 5, "last_assistant_message": "x"}) is None


def test_non_string_message_is_treated_as_missing_without_raising() -> None:
    assert ls.handle(_event(["x"]))["decision"] == "block"
    assert ls.handle(_event(None))["decision"] == "block"


@pytest.mark.parametrize("line,expected", [
    ("Areas read: /a, /b", ["/a", "/b"]),
    ("Areas read: /a", ["/a"]),
    ("**Areas read: /a**", ["/a"]),
    ("> `Areas read: /a`", ["/a"]),
    ("areas READ: /a", ["/a"]),
    ("Areas read: none", []),
    ("Areas read: None", []),
    ("**Areas read:** /a", ["/a"]),
    ("<result>Areas read: /a</result>", ["/a"]),
    ("**Areas read**: /a", None),
    ("Areas read:", None),
    ("Areas read /a", None),
    ("Area read: /a", None),
    ("Status: complete, areas: /a", None),
    ("```", None),
    ("Answer: x", None),
])
def test_parse_areas_grammar(line, expected) -> None:
    assert ls.parse_areas(line) == expected


def test_hostile_long_line_is_fast_and_a_miss() -> None:
    import time
    started = time.monotonic()
    assert ls.parse_areas("Areas read: x" + " " * 200_000 + "y") is None
    assert time.monotonic() - started < 2


def test_parse_areas_checks_only_the_first_non_empty_line() -> None:
    assert ls.parse_areas("\n\nAreas read: /a") == ["/a"]
    assert ls.parse_areas("Answer: x\nAreas read: /a") is None


def test_find_areas_finds_a_wrapped_line() -> None:
    assert ls.find_areas("<task-notification>\nresult:\nAreas read: /a\nAnswer: x") == ["/a"]
    assert ls.find_areas("Answer: x\nRelied on: none") is None


def test_find_areas_matches_right_after_a_result_tag() -> None:
    assert ls.find_areas("<task-notification><result>Areas read: /x\nAnswer: -</result>") == ["/x"]
    assert ls.find_areas("a\nb\nAreas read: /c, /d") == ["/c", "/d"]
