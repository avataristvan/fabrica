"""SubagentStop hook: does the librarian's answer start with its status line?

Contract (grammar D1 of docs/plans/librarian-status-line): the first non-empty line is
`Status: complete, areas: <paths read>` or `Status: degraded (<reason>), areas: <paths read>`.
A missing line blocks once (the librarian continues and adds it; with `stop_hook_active` it only
shows a `systemMessage`, so the hook cannot loop). `degraded` is shown to the user as a
`systemMessage`, never blocked: the librarian cannot fix an unreadable file by retrying. The hook
checks syntax only; judging whether `areas:` matches the asked area is the caller's job (handoff
protocol, "Reacting to the status line"). Only `fabrica:librarian` is checked; no state is written.
"""
from __future__ import annotations

import re

from ai_mem.hooks import run

AGENT_TYPE = "fabrica:librarian"
_STATUS = re.compile(
    r"^[\s>*`]*status\s*:\s*(?P<status>complete|degraded\s*\((?P<reason>.*)\))\s*,\s*areas\s*:\s*(?P<areas>\S.*?)[\s*`]*$",
    re.IGNORECASE,
)
_LIMIT = 300
_LINE_LIMIT = 2000
_MISSING_REASON = (
    "Start your answer with the status line: `Status: complete, areas: <paths read>` or "
    "`Status: degraded (<what could not be read / why>), areas: <paths read>`, then Answer: / Relied on:."
)


def _match(line: str) -> dict | None:
    match = _STATUS.match(line) if len(line) <= _LINE_LIMIT else None  # bounds the regex's backtracking on a hostile line
    if not match:
        return None
    degraded = match.group("status").lower().startswith("degraded")
    reason = match.group("reason")
    return {
        "status": "degraded" if degraded else "complete",
        "reason": reason.strip() if degraded and reason is not None else None,
        "areas": match.group("areas"),
    }


def parse_status(message: str) -> dict | None:
    """Status of the first non-empty line of `message`; None when that line is not a status line."""
    for line in message.splitlines():
        if line.strip():
            return _match(line)
    return None


def find_status(text: str) -> dict | None:
    """Status of the first line anywhere in `text` that is a status line (for wrapped tool results)."""
    for line in text.splitlines():
        status = _match(line)
        if status:
            return status
    return None


def handle(event: dict) -> dict | None:
    if event.get("agent_type") != AGENT_TYPE:
        return None
    message = event.get("last_assistant_message")
    status = parse_status(message if isinstance(message, str) else "")
    if status is None:
        if event.get("stop_hook_active") is True:
            return {"systemMessage": "Librarian answered without a status line; treat its history check as unverified."}
        return {"decision": "block", "reason": _MISSING_REASON}
    if status["status"] == "complete":
        return None
    return {
        "systemMessage": (
            f"Librarian degraded: {(status['reason'] or '')[:_LIMIT]} (areas: {status['areas'][:_LIMIT]}). "
            "Its answer is not a complete history check; see the handoff protocol (§1, reacting to the status line)."
        )
    }


def main() -> None:
    run(handle)


if __name__ == "__main__":
    main()
