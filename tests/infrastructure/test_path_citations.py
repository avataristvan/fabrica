"""`mem cites`: where record files cite a path (synthetic fixtures only)."""
from __future__ import annotations

import json

import pytest

from ai_mem.infrastructure.areas import Area
from ai_mem.infrastructure.path_citations import find_citations
from ai_mem.mem_cli import main

RECORD = "---\ntype: learning\ntopic: t\ncue: c\n---\n\n{body}\n"


def _area(path):
    (path / "docs" / "records").mkdir(parents=True)
    return Area(path.resolve(), (path / "docs" / "records").resolve())


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def ws(tmp_path, monkeypatch):
    monkeypatch.delenv("AI_MEM_WORKSPACE_ROOT", raising=False)
    root = tmp_path / "ws"
    proj, other = _area(root / "proj"), _area(root / "other")
    monkeypatch.chdir(proj.root)
    return root.resolve(), proj, other


def _kinds(found):
    return sorted((c.file.name, c.kind) for c in found)


def test_plain_path_link_and_pinned_path_are_found(ws):
    _root, proj, _other = ws
    doc = proj.root / "docs" / "experiments" / "x" / "README.md"
    rec = proj.records_dir / "t" / "learnings"
    _write(rec / "plain.md", RECORD.format(body="Evidence: `docs/experiments/x/README.md`."))
    _write(rec / "link.md", RECORD.format(body="Evidence: [x](../../../experiments/x/README.md#run-2)."))
    _write(rec / "pinned.md", RECORD.format(body="Evidence: abc1234:docs/experiments/x/README.md"))
    _write(rec / "other.md", RECORD.format(body="Evidence: docs/experiments/y/README.md and docs/experiments/x/README.mdx"))
    assert _kinds(find_citations([proj], doc)) == [("link.md", "link"), ("pinned.md", "pinned"), ("plain.md", "path")]


def test_focus_and_backlog_cite_too_index_does_not(ws):
    _root, proj, _other = ws
    doc = proj.root / "docs" / "plans" / "p" / "brief.md"
    for name in ("FOCUS.md", "BACKLOG.md", "INDEX.md"):
        _write(proj.records_dir / name, "- see docs/plans/p/brief.md\n")
    assert _kinds(find_citations([proj], doc)) == [("BACKLOG.md", "path"), ("FOCUS.md", "path")]


def test_a_folder_matches_every_path_below_it(ws):
    _root, proj, _other = ws
    _write(proj.records_dir / "t" / "learnings" / "r.md", RECORD.format(body="See docs/plans/p/chunks.md and [b](../../../plans/p/brief.md)."))
    found = find_citations([proj], proj.root / "docs" / "plans" / "p")
    assert [c.kind for c in found] == ["link", "path"]
    assert {c.target.name for c in found} == {"brief.md", "chunks.md"}


def test_link_text_that_is_a_path_counts_once_per_form(ws):
    _root, proj, _other = ws
    _write(proj.records_dir / "t" / "learnings" / "r.md",
           RECORD.format(body="[docs/sources/s.md](../../../sources/s.md)"))
    found = find_citations([proj], proj.root / "docs" / "sources" / "s.md")
    assert sorted(c.kind for c in found) == ["link", "path"]


def test_cross_area_link_is_found_from_the_other_area(ws):
    _root, proj, other = ws
    _write(other.records_dir / "t" / "learnings" / "r.md",
           RECORD.format(body="Evidence: [s](../../../../../proj/docs/sources/s.md)"))
    found = find_citations([proj, other], proj.root / "docs" / "sources" / "s.md")
    assert [(c.file.name, c.kind) for c in found] == [("r.md", "link")]


def test_urls_and_absolute_links_are_ignored(ws):
    _root, proj, _other = ws
    _write(proj.records_dir / "t" / "learnings" / "r.md",
           RECORD.format(body="[a](https://example.org/docs/sources/s.md) [b](/docs/sources/s.md)"))
    assert find_citations([proj], proj.root / "docs" / "sources" / "s.md") == []


def test_cli_lists_citations_across_areas_and_needs_no_existing_file(ws, capsys):
    _root, proj, other = ws
    _write(other.records_dir / "t" / "learnings" / "r.md",
           RECORD.format(body="[s](../../../../../proj/docs/sources/gone.md)"))
    assert main(["cites", "docs/sources/gone.md", "--json"]) == 0
    rows = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [(r["kind"], r["line"]) for r in rows] == [("link", 7)]
    assert rows[0]["file"].endswith("other/docs/records/t/learnings/r.md")


def test_cli_reports_none_with_the_area_count(ws, capsys):
    assert main(["cites", "docs/nothing.md"]) == 0
    assert "no citation of" in capsys.readouterr().out
