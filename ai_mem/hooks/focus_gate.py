"""Focus gate: changing the focus means a reflect. One module for two events.

- `UserPromptExpansion` (a typed `/fabrica:reflect`) and `PostToolUse` with a `Skill` call (a model-invoked one)
  write the marker `$AI_MEM_PATH/reflect_started/<session_id>`. It means "a reflect started in this session" and
  stays for the session; writing the marker also drops markers older than a week.
- `PostToolUse` (`Write|Edit`) of an area's `docs/records/FOCUS.md` in a session without a marker adds a reminder
  as `additionalContext`, the channel `lint_after_write` uses. The write stands.

Markers are files keyed by session id, not a transcript scan: the transcript format is internal to Claude Code.
Writes through Bash bypass the reminder; `mem doctor` (Not concluded) finds what slipped through. Never raises.
"""
from __future__ import annotations

import os
import time
from pathlib import Path

from ai_mem.hooks import is_safe_token, run, state_dir

REFLECT_SKILLS = frozenset({"reflect", "fabrica:reflect", "ai-mem:reflect"})
_MARKER_DAYS = 7
_REMINDER = ("FOCUS.md was changed without /fabrica:reflect in this session. A focus change goes through "
             "/fabrica:reflect (it writes FOCUS.md with the handoff and hands record candidates to the archivist); "
             "run it before the session ends. The user may still edit FOCUS.md by hand.")


def _marker(session_id: str) -> Path:
    return state_dir() / "reflect_started" / session_id


def _is_focus_file(file_path: object) -> bool:
    """An area's FOCUS.md: `<area>/docs/records/FOCUS.md` where that docs/records/ exists (lexical, no symlink followed)."""
    if not isinstance(file_path, str) or not os.path.isabs(file_path):
        return False
    path = Path(os.path.normpath(file_path))
    if path.name != "FOCUS.md":
        return False
    from ai_mem.infrastructure.adr_paths import records_dir_for_root
    return path.parent.is_dir() and any(records_dir_for_root(root) == path.parent for root in path.parents)


def _prune(directory: Path) -> None:
    """Drop markers of sessions long gone."""
    cutoff = time.time() - _MARKER_DAYS * 86400
    for old in directory.glob("*") if directory.is_dir() else []:
        if old.is_file() and old.stat().st_mtime < cutoff:
            old.unlink()


def _mark(session_id: str) -> None:
    marker = _marker(session_id)
    marker.parent.mkdir(parents=True, exist_ok=True)
    _prune(marker.parent)
    marker.write_text("started\n")


def handle(event: dict) -> dict | None:
    session_id = event.get("session_id")
    if not is_safe_token(session_id):
        return None
    name = event.get("hook_event_name")
    try:
        if name == "UserPromptExpansion":
            if event.get("command_name") in REFLECT_SKILLS:
                _mark(session_id)
            return None
        if name == "PostToolUse":
            tool_input = event.get("tool_input")
            if not isinstance(tool_input, dict):
                return None
            tool = event.get("tool_name")
            if tool == "Skill" and tool_input.get("skill") in REFLECT_SKILLS:
                _mark(session_id)
            elif tool in ("Write", "Edit") and _is_focus_file(tool_input.get("file_path")) \
                    and not _marker(session_id).is_file():
                return {"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": _REMINDER}}
    except OSError:
        return None
    return None


def main() -> None:
    run(handle)


if __name__ == "__main__":
    main()
