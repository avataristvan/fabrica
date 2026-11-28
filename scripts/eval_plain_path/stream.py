"""Stream-json parsing for run.py: answer extraction, invalid-run checks and token counts (plan D4-D6). Stdlib only."""
from __future__ import annotations

import fnmatch
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the areas-line contract comes from the checkout running this script

from ai_mem.hooks.librarian_status import find_areas  # noqa: E402

LIBRARIAN = "fabrica:librarian"
SPAWN_TOOLS = ("Agent", "Task")
CORPUS_TOOLS = ("Read", "Grep", "Glob")
PATH_ARGS = ("file_path", "path", "pattern", "glob")
_RELIED = re.compile(r"^[\s>*_`#-]*relied\s+on[\s*_`]*:(?P<names>.*)$", re.IGNORECASE)
_PLUS_DOCS = re.compile(r"\(\s*plus\s+non-record\s+docs\s*:\s*([^)]*)\)", re.IGNORECASE)
_PARENS = re.compile(r"\([^)]*\)")
_RESULT_TAG = re.compile(r"<result>(.*?)(?:</result>|$)", re.DOTALL)
_GREP_CONTEXT = re.compile(r"^(.+?)-\d+-")
_DENIAL_TEXT = re.compile(r"permission|denied|not allowed", re.IGNORECASE)


def events(lines: list[str]) -> list[dict]:
    out = []
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            out.append(event)
    return out


def blocks(event: dict) -> list[dict]:
    """Content blocks of an event; string content counts as one text block, a plain-string `message` as none."""
    message = event.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []


def block_text(content) -> str:
    if isinstance(content, str):
        return content
    return "\n".join(c.get("text", "") for c in content or [] if isinstance(c, dict) and c.get("type") == "text")


def tool_uses(evs: list[dict]) -> list[tuple[dict, str | None]]:
    """Every tool_use of the run with the parent_tool_use_id of its event (None for the asking session)."""
    return [(b, e.get("parent_tool_use_id")) for e in evs if e.get("type") == "assistant"
            for b in blocks(e) if b.get("type") == "tool_use"]


def result_event(evs: list[dict]) -> dict | None:
    found = [e for e in evs if e.get("type") == "result"]
    return found[-1] if found else None


def librarian_handbacks(evs: list[dict]) -> list[str]:
    """Texts of librarian answers: tool results of fabrica:librarian spawns, and task notifications (the result inside them)."""
    spawns = {b.get("id") for b, _ in tool_uses(evs)
              if b.get("name") in SPAWN_TOOLS and (b.get("input") or {}).get("subagent_type") == LIBRARIAN}
    texts = []
    for event in evs:
        if event.get("type") != "user":
            continue
        for block in blocks(event):
            if block.get("type") == "tool_result" and block.get("tool_use_id") in spawns:
                texts.append(block_text(block.get("content")))
            elif block.get("type") == "text" and "<task-notification>" in block.get("text", ""):
                inner = _RESULT_TAG.search(block["text"])
                texts.append(inner.group(1) if inner else block["text"])
    return texts


def asking_texts(evs: list[dict]) -> list[str]:
    return [b.get("text", "") for e in evs if e.get("type") == "assistant" and not e.get("parent_tool_use_id")
            for b in blocks(e) if b.get("type") == "text"]


def answer_text(evs: list[dict], family: str) -> str:
    """The last text with an areas line, else the last text: of the librarian's handbacks (control) or of the
    asking session's own texts (P arms), so narration before the answer neither feeds the areas line nor the answer."""
    texts = librarian_handbacks(evs) if family == "control" else asking_texts(evs)
    with_areas = [t for t in texts if find_areas(t) is not None]
    return (with_areas or texts or [""])[-1]


def _name(raw: str) -> str:
    name = raw.strip().strip("`*\"'").strip()
    name = name.rstrip(".;").rsplit("/", 1)[-1]
    name = name[:-3] if name.endswith(".md") else name
    return "FOCUS.md" if name == "FOCUS" else name


def relied_on(text: str) -> list[str] | None:
    """Names of the last `Relied on:` line (README "relied_on extraction"); None when the answer has no such line."""
    lines = [m.group("names") for m in map(_RELIED.match, text.splitlines()) if m]
    if not lines:
        return None
    names = _PARENS.sub("", _PLUS_DOCS.sub(r", \1", lines[-1]))
    out = [n for n in (_name(part) for part in names.split(",")) if n and n.lower() not in ("none", "nothing")]
    return list(dict.fromkeys(out))


def extract(evs: list[dict], family: str) -> dict:
    text = answer_text(evs, family)
    names = relied_on(text)
    return {"answer": text, "areas_read": find_areas(text), "relied_on": names or [], "format_break": names is None}


def _resolve(value: str, base: str | None) -> str | None:
    value = os.path.expanduser(value.strip())
    if not os.path.isabs(value):
        if not base:
            return None
        value = os.path.join(os.path.expanduser(base), value)
    return os.path.normpath(value)


def denied_hit(path: str | None, denied: dict) -> bool:
    if not path:
        return False
    return any(path == d or path.startswith(d + "/") for d in denied["dirs"]) or any(
        fnmatch.fnmatch(path, g) for g in denied["globs"])


def tool_paths(tool: dict) -> list[str]:
    """Path-like arguments, resolved; a Grep `pattern` is a regex, not a path, and is left out."""
    args = tool.get("input") or {}
    base = args.get("path") if isinstance(args.get("path"), str) else None
    paths = []
    for key in PATH_ARGS:
        if key == "pattern" and tool.get("name") == "Grep":
            continue
        value = args.get(key)
        if isinstance(value, str) and value:
            resolved = _resolve(value, None if key == "path" else base)
            if resolved:
                paths.append(resolved)
    return paths


def _grep_leaks(evs: list[dict], denied: dict) -> list[str]:
    """Grep results that list a denied file: a Grep over an ancestor folder reads the answer keys without naming them."""
    greps = {b.get("id"): b for b, _ in tool_uses(evs) if b.get("name") == "Grep"}
    leaks = []
    for event in evs:
        for block in blocks(event):
            tool = greps.get(block.get("tool_use_id")) if block.get("type") == "tool_result" else None
            if not tool:
                continue
            base = (tool.get("input") or {}).get("path")
            base = base if isinstance(base, str) else None
            for line in block_text(block.get("content")).splitlines():
                context = _GREP_CONTEXT.match(line)  # `path-12-text`, a context line of -A/-B/-C
                for raw in {line.split(":", 1)[0], context.group(1) if context else ""} - {""}:
                    candidate = _resolve(raw, base) if raw.strip() else None
                    if denied_hit(candidate, denied):
                        leaks.append(candidate)
    return leaks


def denials(evs: list[dict]) -> list[dict]:
    """Every permission denial seen: the result event's list, plus error tool results that say so; `where` is main or subagent."""
    parents = {b.get("id"): parent for b, parent in tool_uses(evs)}
    names = {b.get("id"): b for b, _ in tool_uses(evs)}
    out = []
    for d in (result_event(evs) or {}).get("permission_denials") or []:
        if isinstance(d, dict):
            out.append({"source": "result", "tool_name": d.get("tool_name"), "tool_input": d.get("tool_input") or {},
                        "tool_use_id": d.get("tool_use_id"),
                        "where": "subagent" if parents.get(d.get("tool_use_id")) else "main"})
    seen = {d["tool_use_id"] for d in out}
    for event in evs:
        for block in blocks(event):
            if block.get("type") != "tool_result" or not block.get("is_error") or block.get("tool_use_id") in seen:
                continue
            text = block_text(block.get("content"))
            if _DENIAL_TEXT.search(text):
                tool = names.get(block.get("tool_use_id"), {})
                out.append({"source": "tool_result", "tool_name": tool.get("name"), "tool_input": tool.get("input") or {},
                            "tool_use_id": block.get("tool_use_id"), "text": text[:300],
                            "where": "subagent" if event.get("parent_tool_use_id") else "main"})
    return out


def invalid_reasons(evs: list[dict], family: str, denied: dict, returncode: int | None, areas: list[str] | None) -> list[str]:
    """Why a run is not evidence (D5); [] for a valid run. Never a reason to rerun."""
    if returncode != 0 or result_event(evs) is None:
        return [f"crashed: {returncode}"]
    reasons = []
    touched = [p for tool, _ in tool_uses(evs) for p in tool_paths(tool) if denied_hit(p, denied)]
    touched += _grep_leaks(evs, denied)
    if touched:
        reasons.append("answer-key path touched: " + ", ".join(dict.fromkeys(touched)))
    if family != "control" and any(tool.get("name") in SPAWN_TOOLS for tool, _ in tool_uses(evs)):
        reasons.append("agent-spawn in plain-path arm")
    blocked = [d for d in denials(evs) if d["tool_name"] in CORPUS_TOOLS
               and not any(denied_hit(p, denied) for p in tool_paths({"name": d["tool_name"], "input": d["tool_input"]}))]
    if blocked:
        reasons.append("corpus read denied: " + ", ".join(
            str(d["tool_input"].get("file_path") or d["tool_input"].get("path") or d["tool_input"].get("pattern") or "?") for d in blocked))
    if areas is None:
        reasons.append("no-areas-line")
    elif not areas:
        reasons.append("areas-none")
    return reasons


def _context(usage: dict) -> int:
    return sum(int(usage.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))


def _asking_usages(evs: list[dict]) -> list[dict]:
    return [e["message"]["usage"] for e in evs if e.get("type") == "assistant" and not e.get("parent_tool_use_id")
            and isinstance(e.get("message"), dict) and isinstance(e["message"].get("usage"), dict)]


def asking_tokens(evs: list[dict]) -> int:
    """Context of the asking session's last assistant turn minus its first (D6); subagent events are ignored."""
    usages = _asking_usages(evs)
    return _context(usages[-1]) - _context(usages[0]) if usages else 0


def total_tokens_events(evs: list[dict]) -> int:
    """input + cache_read + cache_creation + output over every model call, subagents included. The events of one message
    id repeat its usage; output_tokens may grow across them, so each id counts once with its largest value."""
    per_message, anonymous = {}, 0
    for e in evs:
        message = e.get("message")
        if e.get("type") != "assistant" or not isinstance(message, dict) or not isinstance(message.get("usage"), dict):
            continue
        count = _context(message["usage"]) + int(message["usage"].get("output_tokens") or 0)
        key = message.get("id")
        if key is None:
            anonymous += count
        else:
            per_message[key] = max(per_message.get(key, 0), count)
    return sum(per_message.values()) + anonymous


def total_tokens_modelusage(evs: list[dict]) -> int | None:
    usage = (result_event(evs) or {}).get("modelUsage")
    if not isinstance(usage, dict):
        return None
    keys = ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens")
    return sum(int(m.get(k) or 0) for m in usage.values() if isinstance(m, dict) for k in keys)


def init_event(evs: list[dict]) -> dict:
    return next((e for e in evs if e.get("type") == "system" and e.get("subtype") == "init"), {})
