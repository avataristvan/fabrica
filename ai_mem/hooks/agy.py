"""Antigravity hook adapter: one entry point for every event in the root `hooks.json`, dispatched on `hookEventName`.

Antigravity speaks strict camelCase protojson and has no SubagentStop, no UserPromptExpansion, and a PostToolUse
that can only replace a tool's result. So the Claude Code hook modules are reused through their `handle()`
with a Claude-Code-shaped event, and their messages travel another way:

- `SessionStart`: the area lines of `ai_mem.hook` for the session's `cwd` (the hook process runs in the plugin
  folder), injected as a system message.
- `PostToolUse` on a write tool: `lint_after_write` and the FOCUS.md part of `focus_gate`; what they would have
  said is queued in `$AI_MEM_PATH/agy_pending/<conversationId>`, and a write inside an area marks the session as edited.
  On a read of `skills/reflect/SKILL.md` (the skill being followed) the reflect marker of `focus_gate` is written.
- `PreInvocation`: a turn starting with `/reflect` or `/fabrica:reflect` writes the reflect marker; then the
  queue is injected as one system message before the next model call, and emptied.
- `Stop`: the once-per-session /reflect reminder of `reflect_reminder`, from the edited and reflect markers
  instead of a transcript scan; it is queued, never a `continue` (a forced turn can loop).

SubagentStop checks (`retro_check`, `librarian_status`) have no counterpart: the caller's reaction rule and
/reflect cover them. Never raises, never writes stderr; outputs only keys the event's schema knows.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from ai_mem.hooks import is_safe_token, state_dir

WRITE_TOOLS = frozenset({"write_to_file", "write_file", "replace_file_content", "edit_file", "multi_replace_file_content"})
READ_TOOLS = frozenset({"view_file", "read_file"})
_PATH_KEYS = ("Path", "TargetFile", "AbsolutePath", "file_path")
_REFLECT_COMMANDS = ("/reflect", "/fabrica:reflect")
_PENDING_LIMIT = 4000


def _pending(cid: str) -> Path:
    return state_dir() / "agy_pending" / cid


def _edited(cid: str) -> Path:
    return state_dir() / "agy_edited" / cid


def _queue(cid: str, text: str) -> None:
    path = _pending(cid)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as queue:
        queue.write(text.replace("\n", " ") + "\n")


def _take(cid: str) -> str:
    """The queued messages, removed from the queue; '' when there are none."""
    path = _pending(cid)
    if not path.is_file():
        return ""
    taken = path.with_name(path.name + ".taking")
    os.replace(path, taken)
    try:
        return taken.read_text(encoding="utf-8")[:_PENDING_LIMIT].strip()
    finally:
        taken.unlink()


def _tool_path(event: dict) -> str | None:
    call = event.get("toolCall")
    args = call.get("args") if isinstance(call, dict) else None
    if not isinstance(args, dict):
        return None
    for key in _PATH_KEYS:
        value = args.get(key)
        if isinstance(value, str) and os.path.isabs(value):
            return value
    return None


def _message(result: dict | None) -> str:
    """What a Claude Code PostToolUse result would have shown: its block reason or its additional context."""
    if not result:
        return ""
    specific = result.get("hookSpecificOutput")
    context = specific.get("additionalContext") if isinstance(specific, dict) else None
    return str(result.get("reason") or context or "")


def _system_message(text: str) -> dict:
    return {"systemMessage": {"systemMessage": text, "metadata": {"user_markdown": text}}}


def _session_start(event: dict) -> dict:
    from ai_mem.hook import _area_lines

    start = event.get("cwd")
    if not isinstance(start, str) or not os.path.isabs(start):
        paths = event.get("workspacePaths")
        start = paths[0] if isinstance(paths, list) and paths and isinstance(paths[0], str) else None
    if not start or not os.path.isabs(start):
        return {}
    lines = _area_lines(Path(start))
    return {"injectSteps": [{"systemMessage": {"systemMessage": "[ai-mem]\n" + "\n".join(lines)}}]} if lines else {}


def _post_tool_use(event: dict, cid: str) -> dict:
    from ai_mem.hooks import focus_gate, lint_after_write
    from ai_mem.infrastructure.areas import find_area

    call = event.get("toolCall")
    tool = call.get("name") if isinstance(call, dict) else None
    path = _tool_path(event)
    if path is None or event.get("error"):
        return {}
    if tool in READ_TOOLS:
        if path.replace(os.sep, "/").endswith("/skills/reflect/SKILL.md"):
            focus_gate._mark(cid)
        return {}
    if tool not in WRITE_TOOLS:
        return {}
    if find_area(Path(path)) is not None:  # a scratch file outside every area is nothing to reflect on
        marker = _edited(cid)
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.touch()
    claude_event = {"session_id": cid, "hook_event_name": "PostToolUse", "tool_name": "Write",
                    "tool_input": {"file_path": path}}
    for handler in (lint_after_write.handle, focus_gate.handle):
        text = _message(handler(claude_event))
        if text:
            _queue(cid, text)
    return {}


def _pre_invocation(event: dict, cid: str) -> dict:
    from ai_mem.hooks import focus_gate

    if event.get("invocationNum") == 0:
        said = event.get("lastUserInput")
        if isinstance(said, str) and said.lstrip().startswith(_REFLECT_COMMANDS):
            focus_gate._mark(cid)
    text = _take(cid)
    return {"injectSteps": [_system_message(text)]} if text else {}


def _stop(cid: str) -> dict:
    from ai_mem.hooks import focus_gate, reflect_reminder

    if _edited(cid).is_file() and not focus_gate._marker(cid).is_file() and reflect_reminder._claim_marker(cid):
        _queue(cid, reflect_reminder.REMINDER)
    return {}


def handle(event: dict) -> dict:
    os.environ.setdefault("CLAUDE_PLUGIN_ROOT", os.environ.get("PLUGIN_ROOT", ""))  # lint_after_write names the map
    cid = event.get("conversationId")
    name = event.get("hookEventName")
    try:
        if name == "SessionStart":
            return _session_start(event)
        if not is_safe_token(cid):
            return {}
        if name == "PostToolUse":
            return _post_tool_use(event, cid)
        if name == "PreInvocation":
            return _pre_invocation(event, cid)
        if name == "Stop":
            return _stop(cid)
    except OSError:
        return {}
    return {}


def main() -> None:
    """Always one JSON object on stdout (`{}` when there is nothing to say): Antigravity parses it strictly."""
    result: dict = {}
    try:
        event = json.load(sys.stdin)
        result = handle(event) if isinstance(event, dict) else {}
    except BaseException:  # noqa: BLE001 -- a hook must not raise, not even on KeyboardInterrupt/SystemExit
        result = {}
    sys.stdout.write(json.dumps(result))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
