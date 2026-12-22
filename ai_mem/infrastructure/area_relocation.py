"""Path arithmetic and checks for relocating an area folder (`mem move-area`). Stdlib only.

Every area at or below `old` moves with it (nested areas included). A reference is rewritten when it resolves,
before the move, to an area that moves or is written in one; a reference in record text only when the record it
names exists, so prose like `./x:y` that names nothing is left alone. The machine-level state a move also breaks
(worktrees, editable installs, the config of Claude Code and Antigravity, auto-memory) is only reported, never touched.
"""
from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from ai_mem.infrastructure.adr_paths import entry_files
from ai_mem.infrastructure.areas import Area, area_for_key, git, qualify_unchecked, resolve_ref

# `./x:id`, `../x/y:id`, `..:id` -- a relative area path then an id; never preceded by a path or word character.
_TEXT_REF = re.compile(r"(?<![\w./-])(\.\.?(?:/[\w.-]+)*:[A-Za-z0-9][\w-]*)")
# The instruction files of every harness, at a project root.
INSTRUCTION_FILES = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", "GEMINI.md")
_CONFIG_IN_DOT_CLAUDE = ("settings.json", "settings.local.json")
_PROJECT_CONFIG = (*INSTRUCTION_FILES, ".mcp.json", *(f".claude/{name}" for name in _CONFIG_IN_DOT_CLAUDE), ".gemini/settings.json")
_HOME_CONFIG = (".claude/CLAUDE.md", *(f".claude/{name}" for name in _CONFIG_IN_DOT_CLAUDE), ".claude/plugins/known_marketplaces.json",
                ".gemini/GEMINI.md", ".gemini/settings.json", ".gemini/projects.json", ".gemini/trustedFolders.json",
                ".gemini/config/config.json", ".gemini/config/mcp_config.json", ".gemini/config/import_manifest.json",
                ".gemini/antigravity-cli/settings.json")


@dataclass(frozen=True)
class AreaRelocation:
    old: Path
    new: Path

    def moves(self, path: Path) -> bool:
        return path == self.old or path.is_relative_to(self.old)

    def after(self, path: Path) -> Path:
        return self.new / path.relative_to(self.old) if self.moves(path) else path

    def _moved_area(self, area: Area) -> Area:
        root = self.after(area.root)
        return Area(root, root / area.records_dir.relative_to(area.root))

    def _resolve(self, from_key: str, ref: str) -> tuple[Area, Area, str] | None:
        from_area = area_for_key(from_key)
        if from_area is None or ":" not in ref:
            return None
        hit = resolve_ref(from_area, ref)
        return (from_area, *hit) if hit is not None else None

    def _relocate(self, resolved: tuple[Area, Area, str], ref: str) -> str | None:
        from_area, to_area, entry_id = resolved
        if not (self.moves(from_area.root) or self.moves(to_area.root)):
            return None
        # The rewrite follows whatever folder name the rename gives, so the reference is not validated.
        new = qualify_unchecked(self._moved_area(from_area), self._moved_area(to_area), entry_id)
        return new if new != ref else None

    def relocated_ref(self, from_key: str, ref: str) -> str | None:
        resolved = self._resolve(from_key, ref)
        return self._relocate(resolved, ref) if resolved is not None else None

    def relocated_text(self, from_key: str, text: str) -> tuple[str, list[tuple[str, str]]]:
        pairs: list[tuple[str, str]] = []

        def replace(match: re.Match) -> str:
            ref = match.group(1)
            resolved = self._resolve(from_key, ref)
            new = self._relocate(resolved, ref) if resolved is not None else None
            # Prose may look like a reference; only one that names an existing file is one.
            if new is None or not entry_files(resolved[1].records_dir, resolved[2]):
                return ref
            pairs.append((ref, new))
            return new

        return _TEXT_REF.sub(replace, text), pairs

    def preflight(self) -> str | None:
        """Why the folder cannot be renamed, or None."""
        if not self.old.is_dir() or self.old.is_symlink():
            return f"{self.old} is not a directory"
        if self.new.exists() or self.new.is_symlink():
            return f"{self.new} already exists"
        if self.moves(self.new):
            return f"{self.new} is inside {self.old}"
        if not self.new.parent.is_dir():
            return f"{self.new.parent} does not exist"
        if os.stat(self.old).st_dev != os.stat(self.new.parent).st_dev:
            return f"{self.new.parent} is on another filesystem; the rename would not be atomic"
        return None

    def rename(self) -> None:
        os.rename(self.old, self.new)


def is_versioned(area: Area) -> bool:
    """True when git actually versions the area's records: inside a work tree, `docs/records` not ignored, and at
    least one tracked file there. An enclosing repo that ignores the area (allowlist .gitignore) gives no undo.
    Git is asked from `docs/records` itself, so the nearest work tree answers: a nested repo (e.g. `docs/.git`
    inside a parent that excludes `docs/`) versions the records."""
    try:
        area.records_dir.relative_to(area.root)
    except ValueError:  # an $AI_MEM_ADR_DIR outside the area root: nothing to ask git about
        return False
    records = area.records_dir
    if not git(records, "rev-parse", "--show-toplevel"):
        return False
    if git(records, "check-ignore", "."):  # prints the path when ignored; empty (exit 1, or a failure) otherwise
        return False
    return bool(git(records, "ls-files", "--", "."))


def machine_state(old: Path, new: Path, root: Path, areas: list[Area]) -> list[str]:
    """What else still names `old` and is left to the user: one line each, nothing changed."""
    lines = []
    toplevels = {Path(top) for area in areas if (top := git(area.root, "rev-parse", "--show-toplevel"))}
    for toplevel in sorted(top for top in toplevels if top == old or top.is_relative_to(old)):
        listing = git(toplevel, "worktree", "list", "--porcelain")
        linked = [line[len("worktree "):] for line in listing.splitlines() if line.startswith("worktree ")][1:]
        if linked:
            lines.append(f"{len(linked)} linked worktree(s) of {toplevel}: after the move run "
                         f"`git -C {new / toplevel.relative_to(old)} worktree repair <their paths>` ({', '.join(linked)})")
    for entry in map(Path, sys.path):
        try:
            hooks = [p for p in entry.glob("__editable__*") if old.as_posix() in p.read_text(errors="replace")] if entry.is_dir() else []
        except OSError:
            hooks = []
        lines += [f"editable install still maps to {old}: {p} (reinstall with `pip install -e {new}`)" for p in hooks]
    memory = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", old.as_posix())
    if memory.is_dir():
        lines.append(f"Claude Code project memory for {old}: {memory} (move it to the new path's folder by hand)")
    candidates = [Path.home() / name for name in _HOME_CONFIG]
    for directory in {root, *(area.root for area in areas)}:
        candidates += [directory / name for name in _PROJECT_CONFIG]
    needles = [old.as_posix()]
    if old.is_relative_to(Path.home()):
        needles.append(f"~/{old.relative_to(Path.home()).as_posix()}")
    for path in sorted(set(candidates)):
        try:
            text = path.read_text(errors="replace") if path.is_file() else ""
        except OSError:
            continue
        if any(needle in text for needle in needles):
            lines.append(f"names the old path: {path}")
    return lines
