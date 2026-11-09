"""Sources (`docs/sources/<slug>.md`): locate one. A source is frozen (docs/reference/record-format.md, "Sources"); `mem` never writes it. Stdlib only."""
from __future__ import annotations

from pathlib import Path

from ai_mem.infrastructure.adr_paths import is_contained, is_safe_entry_id, sources_dir


def source_file(records_dir: Path, slug: str) -> Path | None:
    """The source file `slug` names in the area of `records_dir`, or None (unsafe slug, missing, symlink, escaping)."""
    if not is_safe_entry_id(slug):
        return None
    directory = sources_dir(records_dir)
    path = directory / f"{slug}.md"
    if path.is_symlink() or not path.is_file() or not is_contained(path, directory, allow_symlink=False):
        return None
    return path
