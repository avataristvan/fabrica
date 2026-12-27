"""Give records of one area new topic folders (`mem retopic`): plan the moves and every link they break. Stdlib only.

Works on the text of the files, not on parsed records: only a moved record's `topic:` line and the paths of links
change, everything else stays byte for byte. Links are followed in every Markdown file below the scan root (records,
docs, instruction files), in both directions: links to a moved record, and the relative links a moved record holds.
A source (`docs/sources/`) is frozen and a path pinned to a commit (`<sha>:docs/...`) names the file as it was
there; both stay. What still names an old path afterwards is listed in `left`, sources in `frozen`.
"""
from __future__ import annotations

import os
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

from ai_mem.infrastructure.adr_index import CATALOGUE_FILENAMES, regenerate_index
from ai_mem.infrastructure.adr_markdown import FRONTMATTER_SEPARATOR
from ai_mem.infrastructure.adr_paths import KIND_BY_TYPE, find_adr_files, is_contained, remove_files, sources_dir, write_atomic
from ai_mem.infrastructure.areas import Area, git
from ai_mem.infrastructure.path_citations import LINK, PLAIN, SCHEME

_SKIPPED_DIRS = frozenset({"node_modules", "__pycache__", "venv", "build", "dist"})
_TOPIC_LINE = re.compile(r"^topic: .*$", re.MULTILINE)
_KINDS = "|".join(sorted(set(KIND_BY_TYPE.values())))
_RECORD_PATH = re.compile(rf"(?:\b[0-9a-f]{{7,40}}:)?[\w./~-]*[a-z0-9_-]/(?:{_KINDS})/[^\s()/`]+?\.md")


@dataclass
class TopicPlan:
    moves: dict[Path, Path] = field(default_factory=dict)  # old file -> new file
    unchanged: list[str] = field(default_factory=list)  # ids already in their topic
    conflicts: list[str] = field(default_factory=list)
    texts: dict[Path, str] = field(default_factory=dict)  # file as it lies now -> its new text
    links: dict[Path, int] = field(default_factory=dict)  # file -> number of paths rewritten in it
    left: list[tuple[Path, int, str]] = field(default_factory=list)  # (file, line, old path) kept as written
    frozen: dict[Path, int] = field(default_factory=dict)  # source -> number of old paths it keeps

    def referrers(self) -> list[Path]:
        return sorted(path for path in self.texts if path not in self.moves)


def markdown_files(root: Path) -> Iterator[Path]:
    """Every `*.md` below `root`; hidden folders, dependencies, build output and symlinks are skipped."""
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if not name.startswith(".") and name not in _SKIPPED_DIRS]
        for name in filenames:
            path = Path(dirpath, name)
            if name.endswith(".md") and not path.is_symlink():
                yield path


def plan_topics(area: Area, topics: dict[str, str], root: Path, areas: list[Area]) -> TopicPlan:
    """`topics` maps record names of `area` to their new topic; `areas` are the areas below the scan root `root`."""
    plan = TopicPlan()
    for entry_id, topic in topics.items():
        files = find_adr_files(area.records_dir, entry_id)
        if len(files) != 1:
            plan.conflicts.append(f"{entry_id}: {'not found' if not files else 'more than one file has this name'}")
            continue
        old = files[0]
        parts = old.relative_to(area.records_dir).parts
        new = area.records_dir / topic / parts[-2] / old.name
        if len(parts) != 3 or not _has_topic_line(old):
            plan.conflicts.append(f"{entry_id}: not at <topic>/<kind>/ or without a `topic:` line; run `mem lint --fix` first")
        elif not (is_contained(old, area.records_dir, allow_symlink=False) and is_contained(new, area.records_dir, allow_symlink=True)):
            plan.conflicts.append(f"{entry_id}: resolves outside the records directory")
        elif new == old:
            plan.unchanged.append(entry_id)
        else:
            plan.moves[old] = new
    if plan.conflicts or not plan.moves:
        return plan

    old_folders = {old.parent.relative_to(area.records_dir).as_posix() + "/" for old in plan.moves}
    catalogues = {a.records_dir / name for a in areas for name in CATALOGUE_FILENAMES}
    sources = [sources_dir(a.records_dir) for a in areas]
    roots = sorted((a.root for a in areas), key=lambda r: len(r.parts), reverse=True)
    for path in markdown_files(root):
        if path in catalogues:
            continue
        text = _read(path)
        # Only a file of the area's records can reach a moved record without naming its folder.
        if text is None or not (path.is_relative_to(area.records_dir) or any(folder in text for folder in old_folders)):
            continue
        base = next((r for r in roots if path.is_relative_to(r)), None)
        new_text, count = _relinked(text, path, base, plan.moves)
        if any(path.is_relative_to(directory) for directory in sources):
            if count:
                plan.frozen[path] = count
            continue
        if path in plan.moves:
            new_text = _with_topic(new_text, plan.moves[path].parent.parent.name)
        if new_text != text:
            plan.texts[path], plan.links[path] = new_text, count
        plan.left += [(path, line, name) for line, name in _still_named(new_text, area.records_dir, plan.moves)]
    return plan


def apply_topics(area: Area, plan: TopicPlan, areas: list[Area]) -> None:
    """Referrers first, then each moved record: written at its new place before the old file goes."""
    for path in plan.referrers():
        write_atomic(path, plan.texts[path])
    for old, new in plan.moves.items():
        write_atomic(new, plan.texts[old])
        remove_files(area.records_dir, [old])
    for touched in touched_areas(area, plan, areas):
        regenerate_index(touched.records_dir)


def touched_areas(area: Area, plan: TopicPlan, areas: list[Area]) -> list[Area]:
    """The area itself and every other one with a record file the plan rewrites."""
    return [area] + [a for a in areas if a.root != area.root and any(p.is_relative_to(a.records_dir) for p in plan.texts)]


def without_undo(path: Path) -> bool:
    """True when `path` lies in no git work tree, or git ignores it."""
    return not git(path.parent, "rev-parse", "--show-toplevel") or bool(git(path.parent, "check-ignore", path.name))


def _read(path: Path) -> str | None:
    try:
        return path.read_bytes().decode("utf-8")  # no newline translation: the rest of the file stays as it is
    except (OSError, UnicodeDecodeError):
        return None


def _has_topic_line(path: Path) -> bool:
    head, separator, _ = (_read(path) or "").partition(FRONTMATTER_SEPARATOR)
    return bool(separator and _TOPIC_LINE.search(head))


def _with_topic(text: str, topic: str) -> str:
    head, separator, body = text.partition(FRONTMATTER_SEPARATOR)
    return _TOPIC_LINE.sub(f"topic: {topic}", head, count=1) + separator + body


def _relinked(text: str, path: Path, base: Path | None, moves: dict[Path, Path]) -> tuple[str, int]:
    """`text` of `path` with links and area-relative paths following the moves (its own move included)."""
    folder, new_folder = path.parent, moves.get(path, path).parent
    count = 0

    def resolved(start: Path, href: str) -> Path:
        return Path(os.path.normpath(start / href))

    def link(match: re.Match) -> str:
        nonlocal count
        href, hash_, anchor = match.group(1).partition("#")
        if not href or href.startswith("/") or SCHEME.match(href):
            return match.group(0)
        target = resolved(folder, href)
        new_target = moves.get(target, target)
        if not (target in moves or target.exists()):
            return match.group(0)
        new_href = Path(os.path.relpath(new_target, new_folder)).as_posix()
        # A link that still leads there stays as written, unless a move made a shorter path the right one.
        moved = target != new_target or folder != new_folder
        if new_href == href or resolved(new_folder, href) == new_target and not (moved and target.suffix == ".md"):
            return match.group(0)
        count += 1
        return f"]({new_href}{hash_}{anchor})"

    def plain(match: re.Match) -> str:
        nonlocal count
        new_target = moves.get(resolved(base, match.group(2)))
        if match.group(1) or new_target is None:
            return match.group(0)
        count += 1
        return Path(os.path.relpath(new_target, base)).as_posix()

    # Outside the links first, so a rewritten link is never read as a plain path.
    pieces, position = [], 0
    for match in LINK.finditer(text):
        pieces += [text[position:match.start()], match]
        position = match.end()
    pieces.append(text[position:])
    return "".join(link(p) if isinstance(p, re.Match) else (PLAIN.sub(plain, p) if base else p) for p in pieces), count


def _still_named(text: str, records_dir: Path, moves: dict[Path, Path]) -> list[tuple[int, str]]:
    """Old places that `text` still names outside a link: as an absolute path, or bare as `<topic>/<kind>/<name>.md`."""
    found = []
    for number, line in enumerate(text.split("\n"), 1):
        for match in _RECORD_PATH.finditer(LINK.sub("", line)):
            name = match.group(0)
            if ":" not in name and records_dir / os.path.expanduser(name) in moves:
                found.append((number, name))
    return found
