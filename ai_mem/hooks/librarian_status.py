"""SubagentStop hook: does the librarian's answer start with its areas line?

Contract: the first non-empty line is `Areas read: <comma-separated absolute area paths>` (or
`Areas read: none`). A missing line blocks once (the librarian continues and adds it; with
`stop_hook_active` it only shows a `systemMessage`, so the hook cannot loop). The hook checks
syntax only; judging whether the areas match the asked area is the caller's job (handoff
protocol, "Reacting to the areas line"). Only `fabrica:librarian` is checked; no state is written.
"""
from __future__ import annotations

import re

from ai_mem.hooks import run

AGENT_TYPE = "fabrica:librarian"
_AREAS = re.compile(r"^(?:.*<result>)?[\s>*`]*areas\s+read\s*:[\s*`]*(?P<areas>\S.*?)[\s*`]*(?:</result>)?\s*$", re.IGNORECASE)
_LINE_LIMIT = 2000
_MISSING_REASON = (
    "Start your answer with the areas line: `Areas read: <comma-separated absolute area paths whose "
    "docs/records/ you read>` (or `Areas read: none`), then Answer: / Relied on:."
)


def _match(line: str) -> list[str] | None:
    match = _AREAS.match(line) if len(line) <= _LINE_LIMIT else None  # bounds the regex's backtracking on a hostile line
    if not match:
        return None
    paths = [part.strip() for part in match.group("areas").split(",") if part.strip()]
    return [] if [p.lower() for p in paths] == ["none"] else paths


def parse_areas(message: str) -> list[str] | None:
    """Areas of the first non-empty line of `message` (`[]` for `none`); None when that line is not an areas line."""
    for line in message.splitlines():
        if line.strip():
            return _match(line)
    return None


def find_areas(text: str) -> list[str] | None:
    """Areas of the first line anywhere in `text` that is an areas line (for wrapped tool results)."""
    for line in text.splitlines():
        areas = _match(line)
        if areas is not None:
            return areas
    return None


def handle(event: dict) -> dict | None:
    if event.get("agent_type") != AGENT_TYPE:
        return None
    message = event.get("last_assistant_message")
    if parse_areas(message if isinstance(message, str) else "") is not None:
        return None
    if event.get("stop_hook_active") is True:
        return {"systemMessage": "Librarian answered without an Areas read line; treat its history check as unverified."}
    return {"decision": "block", "reason": _MISSING_REASON}


def main() -> None:
    run(handle)


if __name__ == "__main__":
    main()
