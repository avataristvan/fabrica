"""Where record files cite a path: relative links and area-relative plain paths (`mem cites`). Stdlib only.

A citation is found in every record of an area and in its FOCUS.md and BACKLOG.md (`repointed` rewrites
the live ones of one file after a move). Two forms count: a relative Markdown link (resolved against the citing file) and a plain path such as
`docs/experiments/x/README.md` (resolved against the area root). A plain path prefixed with a commit
(`<sha>:docs/handoff-x.md`) names the file as it was in that commit: it is reported as `pinned`,
never as a live citation. A cited directory also matches every path below it.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path

from ai_mem.infrastructure.adr_paths import BACKLOG_FILENAME, FOCUS_FILENAME, iter_record_files
from ai_mem.infrastructure.areas import Area

_LINK = re.compile(r"\]\(([^)\s]+)\)")
_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
# A path with at least one `/`, optionally behind a commit; never preceded by a path or word character. The last
# segment does not end in `.`, so a sentence's full stop after `docs/handoff-x.md.` is not part of the path.
_PLAIN = re.compile(r"(?<![\w./:-])(?:([0-9a-f]{7,40}):)?((?:\.{1,2}/)*[\w.-]+(?:/[\w.-]+)*/[\w.-]*[\w-]/?)")


@dataclass(frozen=True)
class Citation:
    file: Path
    line: int
    kind: str  # "link" | "path" | "pinned"
    text: str  # the href or the plain path as written
    target: Path  # what it resolves to (the cited path itself or a path below it)
    start: int = 0  # column span of the part a repoint replaces (href, or the path behind any commit)
    end: int = 0


def citing_files(area: Area) -> list[Path]:
    """The files of an area that can cite: every record plus FOCUS.md and BACKLOG.md."""
    extra = [area.records_dir / name for name in (FOCUS_FILENAME, BACKLOG_FILENAME)]
    return iter_record_files(area.records_dir) + [path for path in extra if path.is_file()]


def _hits(resolved: Path, cited: Path) -> bool:
    return resolved == cited or resolved.is_relative_to(cited)


def _resolve(base: Path, text: str) -> Path:
    return Path(os.path.normpath(base / text))


def citations_in(path: Path, area: Area, cited: Path) -> list[Citation]:
    """Every citation of `cited` (an absolute, normalised path) in `path`, a file of `area`."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    found: list[Citation] = []
    for lineno, line in enumerate(text.split("\n"), 1):
        spans = []
        for match in _LINK.finditer(line):
            spans.append(match.span(1))
            href = match.group(1).split("#", 1)[0]
            if not href or href.startswith("/") or _SCHEME.match(href):
                continue
            resolved = _resolve(path.parent, href)
            if _hits(resolved, cited):
                found.append(Citation(path, lineno, "link", match.group(1), resolved, *match.span(1)))
        for match in _PLAIN.finditer(line):
            if any(start <= match.start(2) < end for start, end in spans):
                continue
            resolved = _resolve(area.root, match.group(2))
            if _hits(resolved, cited):
                kind = "pinned" if match.group(1) else "path"
                found.append(Citation(path, lineno, kind, match.group(0), resolved, *match.span(2)))
    return found


def find_citations(areas: list[Area], cited: Path) -> list[Citation]:
    cited = Path(os.path.normpath(cited))
    return [c for area in areas for path in citing_files(area) for c in citations_in(path, area, cited)]


def moved_target(target: Path, cited: Path, new: Path) -> Path:
    return new if target == cited else new / target.relative_to(cited)


def replacement(citation: Citation, area: Area, cited: Path, new: Path) -> str:
    """What a live citation reads after `cited` moved to `new`: a link relative to its file (anchor kept), a path relative to the area root."""
    target = moved_target(citation.target, cited, new)
    if citation.kind == "link":
        anchor = citation.text[len(citation.text.split("#", 1)[0]):]
        return Path(os.path.relpath(target, citation.file.parent)).as_posix() + anchor
    return Path(os.path.relpath(target, area.root)).as_posix() + ("/" if citation.text.endswith("/") else "")


def repointed(path: Path, area: Area, cited: Path, new: Path) -> tuple[str, list[tuple[Citation, str]]] | None:
    """The text of `path` with every live citation of `cited` repointed to `new`, and the changes; None when nothing changes.

    Pinned citations (`<sha>:path`) stay: they name the file as it was in that commit.
    """
    cited, new = Path(os.path.normpath(cited)), Path(os.path.normpath(new))
    live = [c for c in citations_in(path, area, cited) if c.kind != "pinned"]
    if not live:
        return None
    lines = path.read_text(encoding="utf-8").split("\n")
    changes = []
    for c in sorted(live, key=lambda c: (c.line, -c.start)):
        new_text = replacement(c, area, cited, new)
        line = lines[c.line - 1]
        lines[c.line - 1] = line[:c.start] + new_text + line[c.end:]
        changes.append((c, new_text))
    return "\n".join(lines), sorted(changes, key=lambda change: (change[0].line, change[0].start))
