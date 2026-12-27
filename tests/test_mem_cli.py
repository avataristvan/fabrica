"""Tests for the `mem` CLI (synthetic fixtures only).

Coverage -- every write the consumers make today and its `mem` replacement:

| today                              | mem                                                        |
|------------------------------------|------------------------------------------------------------|
| mem_add                            | add --id ID --type T [--topic X] [--perspective P] --text  |
| mem_link                           | link SOURCE TARGET --type EDGE [--to-area PATH]            |
| mem_boost(cue=...)                 | add --id ID --cue "..." (existing record, text kept)       |
| mem_delete                         | delete ID...                                               |
| mem_move                           | move (chunk 1b-2)                                          |
| current_focus                      | add --id current_focus --text ... (writes FOCUS.md)        |
| mem_split / mem_dream              | archivist via `mem-dream`, not `mem`                       |
"""
from __future__ import annotations

import hashlib
import subprocess
import json
import shutil

import pytest

from ai_mem.infrastructure.areas import Area, find_area, resolve_ref
from ai_mem import records_lint
from ai_mem.infrastructure import adr_markdown
from ai_mem.infrastructure.record_links import ref_for_href
from ai_mem.mem_cli import main


def _make_area(path):
    (path / "docs" / "records").mkdir(parents=True)
    return Area(path.resolve(), (path / "docs" / "records").resolve())


@pytest.fixture
def env(tmp_path, monkeypatch):
    db = tmp_path / "db"
    db.mkdir()
    monkeypatch.setenv("AI_MEM_PATH", str(db))
    monkeypatch.delenv("AI_MEM_WORKSPACE_ROOT", raising=False)
    proj = _make_area(tmp_path / "ws" / "proj")
    other = _make_area(tmp_path / "ws" / "other")
    monkeypatch.chdir(proj.root)
    return tmp_path, db, proj, other


def _tree(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob("*")) if p.is_file()}


def _record(area, entry_id):
    (path,) = area.records_dir.rglob(f"{entry_id}.md")
    return path


def _add(*args):
    return main(["add", *args])


def test_add_creates_a_record_and_prints_one_line(env, capsys):
    _, _, proj, _ = env

    assert _add("--id", "learning_a", "--type", "learning", "--topic", "tools", "--text", "Body text.") == 0

    assert capsys.readouterr().out == "added learning_a\n"
    path = _record(proj, "learning_a")
    assert path.parent.name == "learnings" and path.parent.parent.name == "tools"
    assert "Body text." in path.read_text()


def test_add_json_output(env, capsys):
    _add("--json", "--id", "learning_a", "--type", "learning", "--text", "x")

    assert json.loads(capsys.readouterr().out)["action"] == "added"


def test_add_reads_text_from_file_and_stdin(env, tmp_path, monkeypatch):
    _, _, proj, _ = env
    source = tmp_path / "body.txt"
    source.write_text("From file.")
    assert _add("--id", "learning_f", "--type", "learning", "--file", str(source)) == 0
    monkeypatch.setattr("sys.stdin", __import__("io").StringIO("From stdin."))
    assert _add("--id", "learning_s", "--type", "learning", "-") == 0

    assert "From file." in _record(proj, "learning_f").read_text()
    assert "From stdin." in _record(proj, "learning_s").read_text()


def test_add_new_id_needs_type_and_text(env, capsys):
    assert _add("--id", "learning_a", "--text", "x") == 2
    assert _add("--id", "learning_a", "--type", "learning") == 2
    assert _add("--id", "learning_a", "--type", "learning", "--text", "x", "--file", "y") == 2


def test_add_rejects_an_untyped_taxonomy_violation(env):
    assert _add("--id", "x", "--type", "fact", "--text", "x") == 2


def test_add_rejects_the_retired_todo_type_with_a_hint(env, capsys):
    assert _add("--id", "todo_x", "--type", "todo", "--text", "x") == 2
    assert "BACKLOG.md" in capsys.readouterr().err


def test_cue_only_update_changes_only_the_cue_line(env):
    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--topic", "tools", "--perspective", "dev", "--text", "Body.")
    _add("--id", "learning_a2", "--type", "learning", "--text", "Other.")
    assert main(["link", "learning_a", "learning_a2", "--type", "related"]) == 0
    path = _record(proj, "learning_a")
    before = path.read_text().splitlines()

    assert _add("--id", "learning_a", "--cue", "When  something\nhappens") == 0

    after = path.read_text().splitlines()
    assert [line for line in after if line not in before] == ["cue: When something happens"]
    assert [line for line in before if line not in after] == []


def test_cue_empty_string_clears_the_cue(env):
    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--text", "Body.")
    _add("--id", "learning_a", "--cue", "x")

    assert _add("--id", "learning_a", "--cue", "") == 0

    assert "cue:" not in _record(proj, "learning_a").read_text()


def test_existing_id_without_changes_is_a_usage_error(env):
    _add("--id", "learning_a", "--type", "learning", "--text", "Body.")

    assert _add("--id", "learning_a") == 2


def test_add_current_focus_writes_focus_md(env):
    _, _, proj, _ = env

    assert _add("--id", "current_focus", "--text", "Working on X.") == 0

    assert (proj.records_dir / "FOCUS.md").read_text().strip() == "Working on X."


def test_link_same_area_and_cross_area(env, capsys):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--id", "learning_b", "--type", "learning", "--text", "B.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")

    assert main(["link", "learning_a", "learning_b", "--type", "related"]) == 0
    assert main(["link", "learning_a", "pattern_t", "--type", "related", "--to-area", str(other.root)]) == 0

    edges = {e["target_id"] for e in _edges_of(proj, "learning_a")}
    assert edges == {"learning_b", "../other:pattern_t"}
    assert "](../../../../../other/docs/records/general/decisions/pattern_t.md)" in _record(proj, "learning_a").read_text()
    assert resolve_ref(proj, "../other:pattern_t") == (other, "pattern_t")
    assert not list(other.records_dir.rglob("learning_a.md"))


def test_link_accepts_an_already_qualified_target(env):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")

    assert main(["link", "learning_a", "../other:pattern_t", "--type", "derived_from"]) == 0


def test_link_conflicts_exit_1(env):
    _, _, _, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")

    assert main(["link", "learning_a", "missing", "--type", "related"]) == 1
    assert main(["link", "learning_a", "pattern_t", "--type", "supersedes", "--to-area", str(other.root)]) == 1


def _edges_of(area, entry_id):
    return records_lint._read(area.records_dir, _record(area, entry_id)).all_edges()


def _superseded_by(area, entry_id):
    path = _record(area, entry_id)
    return adr_markdown.parse(path.read_text(), entry_id=path.stem,
                              ref_for_href=lambda href: ref_for_href(path, area, href)).superseded_by


def test_unlink_removes_only_the_named_edge(env, capsys):
    _, _, proj, _ = env
    for entry_id in ("learning_a", "learning_b", "learning_c"):
        _add("--id", entry_id, "--type", "learning", "--text", entry_id)
    main(["link", "learning_a", "learning_b", "--type", "related"])
    main(["link", "learning_a", "learning_b", "--type", "causes"])
    main(["link", "learning_a", "learning_c", "--type", "related"])
    capsys.readouterr()

    assert main(["unlink", "learning_a", "learning_b", "--type", "causes"]) == 0

    assert capsys.readouterr().out == "unlinked learning_a --causes--> learning_b\n"
    assert _edges_of(proj, "learning_a") == [
        {"target_id": "learning_b", "edge_type": "related"}, {"target_id": "learning_c", "edge_type": "related"},
    ]
    assert main(["unlink", "learning_a", "learning_c"]) == 0
    assert main(["unlink", "learning_a", "learning_b"]) == 0
    assert "## Edges" not in _record(proj, "learning_a").read_text()


def test_unlink_supersedes_clears_both_flags_on_the_target(env):
    _, _, proj, _ = env
    _add("--id", "learning_old", "--type", "learning", "--text", "old")
    _add("--id", "learning_new", "--type", "learning", "--text", "new")
    before = _record(proj, "learning_old").read_text()
    main(["link", "learning_new", "learning_old", "--type", "supersedes"])
    assert _superseded_by(proj, "learning_old") == "learning_new"

    assert main(["unlink", "learning_new", "learning_old"]) == 0

    assert _record(proj, "learning_old").read_text() == before
    assert _edges_of(proj, "learning_new") == []


def test_unlink_removes_an_edge_to_a_deleted_record(env):
    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--id", "domain_gone", "--type", "domain", "--text", "T.")
    main(["link", "learning_a", "domain_gone", "--type", "related"])
    main(["delete", "domain_gone"])

    assert main(["unlink", "learning_a", "domain_gone"]) == 0
    assert _edges_of(proj, "learning_a") == []


def test_unlink_conflicts_exit_1(env, capsys):
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--id", "learning_b", "--type", "learning", "--text", "B.")
    main(["link", "learning_a", "learning_b", "--type", "related"])
    capsys.readouterr()

    assert main(["unlink", "missing", "learning_b"]) == 1
    assert main(["unlink", "learning_a", "learning_b", "--type", "causes"]) == 1
    assert "has no edge of type 'causes'" in capsys.readouterr().err
    assert main(["unlink", "learning_b", "learning_a"]) == 1


def test_delete_removes_and_reports_missing(env, capsys):
    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    capsys.readouterr()

    assert main(["delete", "learning_a", "learning_gone"]) == 1

    assert capsys.readouterr().out.splitlines() == ["deleted learning_a", "not found learning_gone"]
    assert not list(proj.records_dir.rglob("learning_a.md"))


def test_delete_names_the_edges_it_leaves_dangling_and_unlink_clears_them(env, capsys):
    _, _, proj, _ = env
    for entry_id, entry_type in (("domain_x", "domain"), ("learning_a", "learning"), ("learning_b", "learning")):
        _add("--id", entry_id, "--type", entry_type, "--text", entry_id)
    main(["link", "learning_a", "domain_x", "--type", "related"])
    main(["link", "learning_b", "learning_a", "--type", "related"])
    capsys.readouterr()

    assert main(["delete", "domain_x"]) == 0

    assert capsys.readouterr().out.splitlines() == ["deleted domain_x", "dangling: learning_a --related--> domain_x"]
    assert "domain_x" in _record(proj, "learning_a").read_text()  # reported, never removed by the delete
    assert main(["unlink", "learning_a", "domain_x"]) == 0
    assert main(["lint"]) == 0


def test_delete_dangling_edges_in_json(env, capsys):
    _add("--id", "domain_x", "--type", "domain", "--text", "x")
    _add("--id", "learning_a", "--type", "learning", "--text", "a")
    main(["link", "learning_a", "domain_x", "--type", "fixes"])
    capsys.readouterr()

    main(["delete", "--json", "domain_x"])

    dangling = [json.loads(line) for line in capsys.readouterr().out.splitlines()][1]
    assert (dangling["action"], dangling["source"], dangling["target"], dangling["type"]) == ("dangling", "learning_a", "domain_x", "fixes")


def test_delete_of_records_pointing_at_each_other_leaves_nothing_dangling(env, capsys):
    _add("--id", "domain_x", "--type", "domain", "--text", "x")
    _add("--id", "domain_y", "--type", "domain", "--text", "y")
    main(["link", "domain_x", "domain_y", "--type", "related"])
    main(["link", "domain_y", "domain_x", "--type", "related"])
    capsys.readouterr()

    assert main(["delete", "domain_x", "domain_y"]) == 0
    assert capsys.readouterr().out.splitlines() == ["deleted domain_x", "deleted domain_y"]


def test_delete_requires_ids(env):
    with pytest.raises(SystemExit) as exc:
        main(["delete"])
    assert exc.value.code == 2


HOSTILE_IDS = ["a:b", "../x", "a/b", "..", "*", "a?", "[ab]", "/etc/passwd", "~/x", "../other:learning_x", "", "INDEX", "FOCUS", "nl\nx", "tab\tx", " lead", "trail "]


@pytest.mark.parametrize("bad", HOSTILE_IDS)
def test_hostile_ids_are_refused_before_any_write(env, bad):
    tmp_path, _, proj, other = env
    _add("--id", "learning_ok", "--type", "learning", "--text", "ok")
    before = _tree(tmp_path / "ws")

    assert _add("--id", bad, "--type", "learning", "--text", "x") == 2
    assert main(["link", bad, "learning_ok", "--type", "related"]) == 2
    assert main(["link", "learning_ok", bad, "--type", "related", "--to-area", str(other.root)]) == 2
    assert main(["delete", "learning_ok", bad]) == 2

    assert _tree(tmp_path / "ws") == before


@pytest.mark.parametrize("target", ["/etc:x", "~/x:y", "..:*", "../a:b/c", "x:"])
def test_hostile_link_targets_are_refused(env, target):
    _add("--id", "learning_ok", "--type", "learning", "--text", "ok")

    assert main(["link", "learning_ok", target, "--type", "related"]) == 2


def test_well_formed_but_unresolvable_target_is_a_conflict(env):
    _add("--id", "learning_ok", "--type", "learning", "--text", "ok")

    assert main(["link", "learning_ok", "../../..:x", "--type", "related"]) == 1


def test_to_area_must_be_an_area(env, tmp_path):
    _add("--id", "learning_ok", "--type", "learning", "--text", "ok")
    plain = tmp_path / "plain"
    plain.mkdir()

    assert main(["link", "learning_ok", "x", "--type", "related", "--to-area", str(plain)]) == 2


def test_no_area_exits_2(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("AI_MEM_PATH", str(tmp_path))
    bare = tmp_path / "bare"
    bare.mkdir()
    monkeypatch.chdir(bare)

    assert _add("--id", "learning_a", "--type", "learning", "--text", "x") == 2
    assert "no area" in capsys.readouterr().err
    assert main(["context"]) == 2


def test_area_flag_selects_the_area(env, tmp_path):
    _, _, proj, other = env

    assert _add("--area", str(other.records_dir), "--id", "learning_a", "--type", "learning", "--text", "x") == 0

    assert list(other.records_dir.rglob("learning_a.md")) and not list(proj.records_dir.rglob("learning_a.md"))


def test_context_reports_paths(env, capsys):
    _, _, proj, _ = env

    assert main(["context", "--json"]) == 0
    info = json.loads(capsys.readouterr().out)
    assert info["area_root"] == str(proj.root)
    assert info["index"].endswith("docs/records/INDEX.md") and info["focus"].endswith("docs/records/FOCUS.md")


def test_importing_the_cli_loads_no_third_party_module():
    import subprocess
    import sys

    code = "import sys, ai_mem.mem_cli as m; bad=[n for n in ('chromadb','mcp','rank_bm25','yaml') if n in sys.modules]; print(bad); m.main(['--help'])"
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)

    assert result.returncode == 0 and result.stdout.startswith("[]")


def test_add_refuses_to_overwrite_an_unreadable_record(env):
    _, _, proj, _ = env
    broken = proj.records_dir / "learnings" / "hw.md"
    broken.parent.mkdir(parents=True)
    broken.write_text("---\nid: hw\ntype: learning\nedges: related:t1\n---\nHand-written body.\n")
    before = broken.read_text()

    assert _add("--id", "hw", "--type", "learning", "--text", "clobber") == 1

    assert broken.read_text() == before


# --- move / context --map (chunk 1b-2) ---------------------------------------------------------

def _third(tmp_path):
    return _make_area(tmp_path / "ws" / "third")


def _seed_move(proj, other, third):
    _add("--id", "learning_m", "--type", "learning", "--text", "Moved.")
    _add("--id", "learning_local", "--type", "learning", "--text", "Stays.")
    _add("--id", "learning_ref", "--type", "learning", "--text", "Refers to moved.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")
    _add("--area", str(third.root), "--id", "learning_far", "--type", "learning", "--text", "Far.")
    main(["link", "learning_m", "learning_local", "--type", "related"])
    main(["link", "learning_m", "pattern_t", "--type", "related", "--to-area", str(other.root)])
    main(["link", "learning_ref", "learning_m", "--type", "derived_from"])
    main(["link", "learning_far", "../proj:learning_m", "--type", "related", "--area", str(third.root)])


def test_move_round_trip_requalifies_and_rewrites_source_referrers(env, tmp_path, capsys):
    _, _, proj, other = env
    third = _third(tmp_path)
    _seed_move(proj, other, third)
    far_before = _tree(third.root)

    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 0
    out = capsys.readouterr().out

    assert not list(proj.records_dir.rglob("learning_m.md"))
    targets = {e["target_id"] for e in _edges_of(other, "learning_m")}
    assert "../proj:learning_local" in targets and "pattern_t" in targets and "../other:pattern_t" not in targets
    assert resolve_ref(other, "../proj:learning_local") == (proj, "learning_local")
    assert "../other:learning_m" in {e["target_id"] for e in _edges_of(proj, "learning_ref")}
    assert "learning_m" not in (proj.records_dir / "INDEX.md").read_text()
    assert "learning_m" in (other.records_dir / "INDEX.md").read_text()
    assert _tree(third.root) == far_before
    assert "report (not edited)" in out and "learning_far" in out


def test_move_dry_run_changes_nothing_and_lists_everything(env, tmp_path, capsys):
    _, _, proj, other = env
    third = _third(tmp_path)
    _seed_move(proj, other, third)
    before = (_tree(proj.root), _tree(other.root), _tree(third.root))

    assert main(["move", "learning_m", "--to-area", str(other.root), "--dry-run"]) == 0
    out = capsys.readouterr().out

    assert (_tree(proj.root), _tree(other.root), _tree(third.root)) == before
    assert out.count("would write") == 2 and "would delete" in out and "would rewrite edge" in out


def test_move_conflict_leaves_both_areas_unchanged(env, capsys):
    _, _, proj, other = env
    _add("--id", "learning_m", "--type", "learning", "--text", "Mine.")
    _add("--area", str(other.root), "--id", "learning_m", "--type", "learning", "--text", "Different.")
    before = (_tree(proj.root), _tree(other.root))

    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 1
    assert (_tree(proj.root), _tree(other.root)) == before
    assert "conflict learning_m" in capsys.readouterr().out


def test_move_refuses_to_overwrite_an_unreadable_target_file(env):
    _, _, proj, other = env
    _add("--id", "learning_m", "--type", "learning", "--text", "Mine.")
    broken = other.records_dir / "general" / "learnings" / "learning_m.md"
    broken.parent.mkdir(parents=True)
    broken.write_text("no frontmatter at all")
    before = (_tree(proj.root), _tree(other.root))

    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 1
    assert (_tree(proj.root), _tree(other.root)) == before


def test_move_refuses_symlinked_target_file_leaving_the_records_dir(env, tmp_path):
    _, _, proj, other = env
    _add("--id", "learning_m", "--type", "learning", "--text", "Mine.")
    outside = tmp_path / "outside.md"
    outside.write_text("untouched")
    link = other.records_dir / "general" / "learnings" / "learning_m.md"
    link.parent.mkdir(parents=True)
    link.symlink_to(outside)

    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 1
    assert _record(proj, "learning_m").is_file() and outside.read_text() == "untouched"


def test_move_together_keeps_mutual_edges_bare(env):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--id", "learning_b", "--type", "learning", "--text", "B.")
    main(["link", "learning_a", "learning_b", "--type", "related"])

    assert main(["move", "learning_a", "learning_b", "--to-area", str(other.root)]) == 0
    text = _record(other, "learning_a").read_text()
    assert "learning_b" in text and "../" not in text


def test_move_supersedes_across_areas_is_refused(env):
    _, _, proj, other = env
    _add("--id", "learning_old", "--type", "learning", "--text", "Old.")
    _add("--id", "learning_new", "--type", "learning", "--text", "New.")
    main(["link", "learning_new", "learning_old", "--type", "supersedes"])
    before = (_tree(proj.root), _tree(other.root))

    assert main(["move", "learning_new", "--to-area", str(other.root)]) == 1
    assert main(["move", "learning_old", "--to-area", str(other.root)]) == 1
    assert (_tree(proj.root), _tree(other.root)) == before


@pytest.mark.parametrize("bad", ["../x", "a/b", "*", "a:b", "current_focus"])
def test_move_hostile_ids_refused(env, bad):
    _, _, proj, other = env
    before = _tree(proj.root)
    assert main(["move", bad, "--to-area", str(other.root)]) == 2
    assert _tree(proj.root) == before


def test_move_same_area_and_missing_id(env):
    _, db, proj, other = env
    assert main(["move", "learning_zz", "--to-area", str(other.root)]) == 1
    assert main(["move", "learning_zz", "--to-area", str(proj.root)]) == 2


def test_context_map_aggregates_cross_area_edges_and_unresolved(env, tmp_path, capsys):
    _, _, proj, other = env
    third = _third(tmp_path)
    _seed_move(proj, other, third)
    _add("--area", str(other.root), "--id", "pattern_gone", "--type", "pattern", "--text", "G.")
    main(["link", "learning_ref", "pattern_gone", "--type", "related", "--to-area", str(other.root)])
    main(["delete", "pattern_gone", "--area", str(other.root)])
    capsys.readouterr()

    root = str(tmp_path / "ws")
    assert main(["context", "--map", "--root", root]) == 0
    out = capsys.readouterr().out
    assert "proj → other: 1 (related)" in out
    assert "third → proj: 1 (related)" in out
    assert "unresolved: proj:learning_ref --related--> ../other:pattern_gone" in out

    assert main(["context", "--map", "--root", root, "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert {(e["from"], e["to"], e["count"]) for e in data["edges"]} == {
        (str(proj.root), str(other.root), 1), (str(third.root), str(proj.root), 1)}
    assert len(data["unresolved"]) == 1


def test_context_map_lists_malformed_edges_as_unresolved(env, monkeypatch, capsys):
    from ai_mem import mem_cli

    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    real = mem_cli._repository()

    class Corrupt:  # mock: one entry carries a stored edges field that is not valid JSON
        def get_all(self, key):
            entries = real.get_all(key)
            for entry in entries:
                entry.metadata["edges"] = "{not json"
            return entries

        def get_by_ids(self, key, ids):
            return real.get_by_ids(key, ids)

    monkeypatch.setattr(mem_cli, "_repository", lambda: Corrupt())
    assert main(["context", "--map", "--root", str(proj.root)]) == 0
    assert "<malformed edges field>" in capsys.readouterr().out


def test_move_requires_scan_root_when_areas_only_share_home_or_above(env, tmp_path, monkeypatch):
    _, _, proj, other = env
    _add("--id", "learning_m", "--type", "learning", "--text", "Mine.")
    monkeypatch.setenv("HOME", str(tmp_path / "ws"))
    before = (_tree(proj.root), _tree(other.root))

    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 2
    assert main(["move", "learning_m", "--to-area", str(other.root), "--scan-root", str(tmp_path / "ws"), "--dry-run"]) == 0
    assert (_tree(proj.root), _tree(other.root)) == before


def _hand_index(area):
    (area.records_dir / "INDEX.md").write_text("# Hand-kept\n\n- [[learning_x]] with a link\n")


@pytest.mark.parametrize("argv", [
    ["add", "--id", "learning_new", "--type", "learning", "--text", "N."],
    ["add", "--id", "learning_x", "--cue", "when"],
    ["link", "learning_x", "learning_y", "--type", "related"],
    ["delete", "learning_x"],
])
def test_hand_kept_index_refuses_every_write_and_changes_nothing(env, capsys, argv):
    tmp_path, _, proj, _ = env
    _add("--id", "learning_x", "--type", "learning", "--text", "X.")
    _add("--id", "learning_y", "--type", "learning", "--text", "Y.")
    _hand_index(proj)
    before = _tree(tmp_path)
    assert main(argv) == 1
    err = capsys.readouterr().err
    assert "hand-kept" in err and "mem lint --fix" in err
    assert _tree(tmp_path) == before


def test_missing_index_is_not_hand_kept(env):
    _, _, proj, _ = env
    assert _add("--id", "learning_x", "--type", "learning", "--text", "X.") == 0
    (proj.records_dir / "INDEX.md").unlink()
    assert _add("--id", "learning_y", "--type", "learning", "--text", "Y.") == 0


def test_current_focus_is_exempt(env):
    _, _, proj, _ = env
    _add("--id", "learning_x", "--type", "learning", "--text", "X.")
    _hand_index(proj)
    assert _add("--id", "current_focus", "--text", "Now.") == 0
    assert main(["delete", "current_focus"]) == 0
    assert (proj.records_dir / "INDEX.md").read_text().startswith("# Hand-kept")


def test_lint_fix_adopts_the_area_and_the_write_then_succeeds(env):
    _, _, proj, _ = env
    _add("--id", "learning_x", "--type", "learning", "--text", "X.")
    _hand_index(proj)
    assert _add("--id", "learning_y", "--type", "learning", "--text", "Y.") == 1
    assert main(["lint", "--fix", "--area", str(proj.root)]) == 0
    assert _add("--id", "learning_y", "--type", "learning", "--text", "Y.") == 0


def test_move_into_hand_kept_target_or_out_of_hand_kept_source_is_refused(env, capsys):
    tmp_path, _, proj, other = env
    _add("--id", "learning_m", "--type", "learning", "--text", "M.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")
    _hand_index(other)
    before = _tree(tmp_path)
    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 1
    assert main(["move", "learning_m", "--to-area", str(other.root), "--dry-run"]) == 1
    assert "hand-kept" in capsys.readouterr().err
    assert _tree(tmp_path) == before
    (other.records_dir / "INDEX.md").unlink()
    _hand_index(proj)
    before = _tree(tmp_path)
    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 1
    assert _tree(tmp_path) == before


def test_move_ignores_a_hand_kept_third_area(env):
    tmp_path, _, proj, other = env
    third = _third(tmp_path)
    _add("--id", "learning_m", "--type", "learning", "--text", "M.")
    _add("--area", str(third.root), "--id", "learning_far", "--type", "learning", "--text", "Far.")
    _hand_index(third)
    assert main(["move", "learning_m", "--to-area", str(other.root)]) == 0
    assert (third.records_dir / "INDEX.md").read_text().startswith("# Hand-kept")


# --- mem find -------------------------------------------------------------------------------------------

def _write_record(area, entry_id, kind="learnings"):
    path = area.records_dir / "general" / kind / f"{entry_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nid: {entry_id}\ntype: learning\narea: general\ncreated: 2026-01-01\n---\ntext\n")
    return path


def test_find_hit_in_home_area_is_a_bare_id(env, capsys):
    _, _, proj, _ = env
    path = _write_record(proj, "x_home")
    assert main(["find", "x_home"]) == 0
    assert capsys.readouterr().out.strip() == f"x_home  {path.resolve()}"


def test_find_hit_in_ancestor_area(env, capsys):
    tmp, _, proj, _ = env
    outer = _make_area(tmp / "ws")
    path = _write_record(outer, "x_outer")
    assert main(["find", "x_outer", "--root", str(proj.root)]) == 0
    assert capsys.readouterr().out.strip() == f"..:x_outer  {path.resolve()}"


def test_find_hit_in_sibling_area(env, capsys):
    _, _, proj, other = env
    _write_record(other, "x_sib")
    assert main(["find", "x_sib"]) == 0
    assert capsys.readouterr().out.split("  ")[0] == "../other:x_sib"


def test_find_hit_in_reference_doc(env, capsys):
    _, _, proj, other = env
    doc = other.records_dir.parent / "reference" / "x_ref.md"
    doc.parent.mkdir()
    doc.write_text("plain doc\n")
    assert main(["find", "x_ref"]) == 0
    assert capsys.readouterr().out.strip() == f"../other:x_ref  {doc.resolve()}"


def test_find_lists_all_hits_home_first(env, capsys):
    _, _, proj, other = env
    _write_record(other, "x_dup")
    _write_record(proj, "x_dup")
    assert main(["find", "x_dup", "--json"]) == 0
    refs = [json.loads(line)["ref"] for line in capsys.readouterr().out.splitlines()]
    assert refs == ["x_dup", "../other:x_dup"]


def test_find_none_exits_1_and_counts_areas(env, capsys):
    assert main(["find", "x_nothing"]) == 1
    assert capsys.readouterr().out.strip() == "not found in 2 areas"


def test_find_root_comes_from_workspace_root_env(env, capsys, monkeypatch):
    tmp, _, proj, _ = env
    far = _make_area(tmp / "elsewhere" / "far")
    _write_record(far, "x_far")
    assert main(["find", "x_far"]) == 1
    capsys.readouterr()
    monkeypatch.setenv("AI_MEM_WORKSPACE_ROOT", str(tmp))
    assert main(["find", "x_far"]) == 0
    assert capsys.readouterr().out.startswith("../../elsewhere/far:x_far")


@pytest.mark.parametrize("bad", ["..", "../x", "a/b", "a:b", "x\ny", "*", "INDEX", " x"])
def test_find_refuses_hostile_ids(env, capsys, bad):
    assert main(["find", bad]) == 2
    assert capsys.readouterr().out == ""


def test_find_skips_symlink_leaving_the_records_dir_and_writes_nothing(env, capsys):
    tmp, _, proj, other = env
    secret = tmp / "secret.md"
    secret.write_text("secret\n")
    link = other.records_dir / "general" / "learnings" / "x_link.md"
    link.parent.mkdir(parents=True)
    link.symlink_to(secret)
    before = _tree(tmp)
    assert main(["find", "x_link"]) == 1
    assert _tree(tmp) == before


def test_link_error_names_where_a_missing_target_lives(env, capsys):
    _, _, proj, other = env
    _write_record(proj, "x_src")
    _write_record(other, "x_elsewhere")
    assert main(["link", "x_src", "x_elsewhere", "--type", "related"]) == 1
    err = capsys.readouterr().err
    assert "not in this area; found at ../other:x_elsewhere" in err


def test_link_error_says_found_nowhere(env, capsys):
    _, _, proj, _ = env
    _write_record(proj, "x_src")
    assert main(["link", "x_src", "x_ghost", "--type", "related"]) == 1
    assert "found nowhere" in capsys.readouterr().err


def test_find_walks_nested_areas_up_to_the_root_skipping_area_less_dirs(env, capsys):
    tmp, _, _, _ = env
    top = _make_area(tmp / "n")
    mid = _make_area(tmp / "n" / "b")
    leaf = _make_area(tmp / "n" / "b" / "plain" / "c")
    for area, entry_id in ((top, "x_top"), (mid, "x_mid")):
        _write_record(area, entry_id)
    for entry_id, ref in (("x_mid", "../..:x_mid"), ("x_top", "../../..:x_top")):
        assert main(["find", entry_id, "--area", str(leaf.root), "--root", str(top.root)]) == 0
        assert capsys.readouterr().out.startswith(ref)


def test_find_never_searches_above_the_root(env, capsys):
    tmp, _, _, _ = env
    above = _make_area(tmp / "m")
    _write_record(above, "x_above")
    root = _make_area(tmp / "m" / "r")
    leaf = _make_area(tmp / "m" / "r" / "leaf")
    assert main(["find", "x_above", "--area", str(leaf.root), "--root", str(root.root)]) == 1
    assert main(["find", "x_above", "--area", str(leaf.root), "--root", str(above.root)]) == 0
    capsys.readouterr()
    outside = _make_area(tmp / "elsewhere")
    _write_record(outside, "x_out")
    assert main(["find", "x_out", "--area", str(leaf.root), "--root", str(root.root)]) == 1


def test_find_lists_only_top_level_reference_docs(env):
    _, _, proj, other = env
    nested = other.records_dir.parent / "reference" / "sub" / "x_deep.md"
    nested.parent.mkdir(parents=True)
    nested.write_text("doc\n")
    assert main(["find", "x_deep"]) == 1


def test_link_hint_only_when_the_target_is_the_problem(env, capsys):
    _, _, proj, other = env
    _write_record(proj, "x_t")
    assert main(["link", "x_ghost_src", "x_t", "--type", "related"]) == 1
    assert "found at" not in capsys.readouterr().err


# --- move --batch (chunk 5x-a) ------------------------------------------------------------------

def _batch_file(tmp_path, *rows, name="batch.tsv"):
    path = tmp_path / name
    path.write_text("\n".join(rows) + "\n")
    return str(path)


def _row(source, entry_id, target, perspective=""):
    return "\t".join([str(source.root), entry_id, str(target.root), perspective])


def _stored_edges(area, entry_id):
    text = _record(area, entry_id).read_text()
    return {(e["target_id"], e["edge_type"]) for e in _edges_of(area, entry_id)}


def _seed_batch(env, tmp_path):
    """proj: a, b, user_u, stays (stays -> a); other: o (o -> ../proj:a); third: t, bystander (bystander -> ../proj:a)."""
    _, _, proj, other = env
    third, fourth = _third(tmp_path), _make_area(tmp_path / "ws" / "fourth")
    for area, entry_id, kind in ((proj, "learning_a", "learning"), (proj, "learning_b", "learning"), (proj, "user_u", "user"),
                                 (proj, "learning_stays", "learning"), (other, "learning_o", "learning"),
                                 (third, "learning_t", "learning"), (third, "learning_bystander", "learning")):
        _add("--area", str(area.root), "--id", entry_id, "--type", kind, "--text", f"{entry_id} text.")
    main(["link", "learning_a", "learning_b", "--type", "related"])
    main(["link", "learning_b", "../third:learning_t", "--type", "related"])
    main(["link", "learning_stays", "learning_a", "--type", "derived_from"])
    main(["link", "learning_o", "../proj:learning_a", "--type", "related", "--area", str(other.root)])
    main(["link", "learning_bystander", "../proj:learning_a", "--type", "related", "--area", str(third.root)])
    return third, fourth


def test_batch_moves_across_sources_and_targets_with_final_edges(env, tmp_path, capsys):
    _, _, proj, other = env
    third, fourth = _seed_batch(env, tmp_path)
    main(["link", "learning_t", "../proj:learning_b", "--type", "related", "--area", str(third.root)])
    batch = _batch_file(tmp_path, _row(proj, "learning_a", other, "tooling"), _row(proj, "learning_b", fourth),
                        _row(third, "learning_t", other), _row(proj, "user_u", other, "ignored"))
    bystander_before = _record(third, "learning_bystander").read_text()
    o_before = _record(other, "learning_o").read_text()

    assert main(["move", "--batch", batch]) == 0

    # a -> other, b -> fourth, t -> other: edges written against the final locations, in either direction
    assert _stored_edges(other, "learning_a") == {("../fourth:learning_b", "related")}
    assert _stored_edges(fourth, "learning_b") == {("../other:learning_t", "related")}
    assert _stored_edges(other, "learning_t") == {("../fourth:learning_b", "related")}
    # referrer inside a source area is rewritten to the final location
    assert _stored_edges(proj, "learning_stays") == {("../other:learning_a", "derived_from")}
    # a source area (third) is also rewritten: nothing references moved records there except t's neighbours
    assert _record(third, "learning_bystander").read_text() != bystander_before
    assert _stored_edges(third, "learning_bystander") == {("../other:learning_a", "related")}
    # a non-source, pre-existing target record is only reported
    assert _record(other, "learning_o").read_text() == o_before
    assert "perspective: tooling" in _record(other, "learning_a").read_text()
    assert "perspective: user" in _record(other, "user_u").read_text()
    for area, moved in ((proj, "learning_a"), (proj, "learning_b"), (third, "learning_t"), (proj, "user_u")):
        assert not list(area.records_dir.rglob(f"{moved}.md"))


def test_batch_reports_referrers_outside_the_source_areas_and_never_edits_them(env, tmp_path, capsys):
    _, _, proj, other = env
    third, fourth = _seed_batch(env, tmp_path)
    capsys.readouterr()
    before = {key: _tree(area.root) for key, area in (("other", other), ("third", third), ("fourth", fourth))}

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", fourth)), "--scan-root", str(tmp_path / "ws")]) == 0

    out = capsys.readouterr().out
    assert "report (not edited) " + str(other.root) + ":learning_o" in out
    assert _tree(other.root) == before["other"]
    assert _tree(third.root) == before["third"]  # not a source area of this batch: reported only
    assert "report (not edited) " + str(third.root) + ":learning_bystander" in out


def test_batch_dry_run_changes_nothing_and_prints_the_plan(env, tmp_path, capsys):
    _, _, proj, other = env
    _seed_batch(env, tmp_path)
    before = _tree(tmp_path / "ws")
    capsys.readouterr()

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), _row(proj, "learning_b", other)), "--dry-run"]) == 0

    assert _tree(tmp_path / "ws") == before
    out = capsys.readouterr().out
    assert "would write" in out and "would delete" in out and "would rewrite edge" in out


def test_batch_supersede_pair_moves_together_but_never_split(env, tmp_path, capsys):
    _, _, proj, other = env
    third, _ = _seed_batch(env, tmp_path)
    main(["link", "learning_a", "learning_b", "--type", "supersedes"])
    before = _tree(tmp_path / "ws")

    # one end only, or the two ends to different targets: refused, nothing changes
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other))]) == 1
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), _row(proj, "learning_b", third))]) == 1
    assert _tree(tmp_path / "ws") == before

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), _row(proj, "learning_b", other))]) == 0
    assert ("learning_b", "supersedes") in _stored_edges(other, "learning_a")


def test_batch_refuses_reference_docs_and_a_differing_record_in_the_target(env, tmp_path, capsys):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--area", str(other.root), "--id", "learning_a", "--type", "learning", "--text", "Different.")
    ref = proj.root / "docs" / "reference"
    ref.mkdir()
    (ref / "ref_doc.md").write_text("---\ntype: reference\n---\nA reference doc.\n")
    before = _tree(tmp_path / "ws")

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other))]) == 1
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "ref_doc", other))]) == 1
    assert _tree(tmp_path / "ws") == before
    assert "not records" in capsys.readouterr().out


def test_batch_rerun_is_idempotent_and_resumes_an_interrupted_run(env, tmp_path, capsys):
    _, _, proj, other = env
    third, _ = _seed_batch(env, tmp_path)
    batch = _batch_file(tmp_path, _row(proj, "learning_a", other, "tooling"), _row(proj, "learning_b", third))

    # interrupted run: the arrivals landed in the targets, the source rewrites and deletes did not
    backup = tmp_path / "proj-before"
    shutil.copytree(proj.records_dir, backup)
    assert main(["move", "--batch", batch]) == 0
    expected = _tree(tmp_path / "ws")
    shutil.rmtree(proj.records_dir)
    shutil.copytree(backup, proj.records_dir)
    assert main(["move", "--batch", batch]) == 0
    assert _tree(tmp_path / "ws") == expected
    assert not list(proj.records_dir.rglob("learning_a.md"))

    # a finished batch run again: all rows are done, nothing changes
    capsys.readouterr()
    snapshot = _tree(tmp_path / "ws")
    assert main(["move", "--batch", batch]) == 0
    assert _tree(tmp_path / "ws") == snapshot
    assert capsys.readouterr().out.count("done learning_") == 2


def test_batch_row_validation(env, tmp_path, capsys):
    _, _, proj, other = env
    _seed_batch(env, tmp_path)
    before = _tree(tmp_path / "ws")
    bad_rows = {
        "too few columns": f"{proj.root}\tlearning_a",
        "too many columns": _row(proj, "learning_a", other, "x") + "\textra",
        "empty id": _row(proj, "", other),
        "hostile id": _row(proj, "../../x", other),
        "qualified id": _row(proj, "a:b", other),
        "same area": _row(proj, "learning_a", proj),
        "not an area": f"{tmp_path}\tlearning_a\t{other.root}",
        "bad perspective": _row(proj, "learning_a", other, "Not Safe"),
        "focus": _row(proj, "current_focus", other),
    }
    for name, row in bad_rows.items():
        assert main(["move", "--batch", _batch_file(tmp_path, row)]) == 2, name
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), _row(proj, "learning_a", other))]) == 2
    third = tmp_path / "ws" / "third"
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), f"{third}\tlearning_a\t{other.root}")]) == 2
    assert main(["move", "--batch", _batch_file(tmp_path, "# only a comment", "")]) == 2
    assert main(["move", "--batch", str(tmp_path / "missing.tsv")]) == 2
    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other)), "learning_b"]) == 2
    assert _tree(tmp_path / "ws") == before


def test_batch_comments_blank_lines_and_relative_paths(env, tmp_path):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")

    batch = tmp_path / "ws" / "batch.tsv"
    batch.write_text("# header\n\nproj\tlearning_a\tother\n")

    assert main(["move", "--batch", str(batch)]) == 0
    assert _record(other, "learning_a")


def test_batch_unknown_id_aborts_before_anything_is_written(env, tmp_path, capsys):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    before = _tree(tmp_path / "ws")

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other), _row(proj, "learning_zz", other))]) == 1

    assert _tree(tmp_path / "ws") == before
    assert "not found learning_zz" in capsys.readouterr().out


def test_batch_into_hand_kept_target_is_refused(env, tmp_path, capsys):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")
    _hand_index(other)
    before = _tree(tmp_path / "ws")

    assert main(["move", "--batch", _batch_file(tmp_path, _row(proj, "learning_a", other)), "--dry-run"]) == 1

    assert "hand-kept" in capsys.readouterr().err
    assert _tree(tmp_path / "ws") == before


def _source(area, slug, text):
    path = area.records_dir.parent / "sources" / f"{slug}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(text.encode())
    return path


_SOURCE = "---\ntype: research\ndate: 2026-10-01\norigin: a talk\n---\n\nA claim.\n"


def test_link_to_a_source_same_and_cross_area(env):
    _, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _source(proj, "talk_x", _SOURCE)
    _source(other, "talk_y", _SOURCE)
    before = (proj.records_dir.parent / "sources" / "talk_x.md").read_bytes()

    assert main(["link", "learning_a", "talk_x", "--type", "derived_from"]) == 0
    assert main(["link", "learning_a", "talk_y", "--type", "related", "--to-area", str(other.root)]) == 0
    targets = {edge["target_id"] for edge in _edges_of(proj, "learning_a")}
    assert targets == {"talk_x", "../other:talk_y"}
    assert (proj.records_dir.parent / "sources" / "talk_x.md").read_bytes() == before


def test_link_refuses_superseding_a_source(env):
    _, _, proj, _ = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    path = _source(proj, "talk_x", _SOURCE)
    assert main(["link", "learning_a", "talk_x", "--type", "supersedes"]) == 1
    assert path.read_text() == _SOURCE
    assert _edges_of(proj, "learning_a") == []


def test_find_hit_in_source(env, capsys):
    _, _, _, other = env
    path = _source(other, "talk_y", _SOURCE)
    assert main(["find", "talk_y"]) == 0
    assert capsys.readouterr().out.strip() == f"../other:talk_y  {path.resolve()}"


def _move_area(tmp_path, old, new, *flags):
    ws = tmp_path / "ws"
    return main(["move-area", str(ws / old), str(ws / new), "--root", str(ws), *flags])


def _linked_pair(env):
    tmp_path, _, proj, other = env
    _add("--id", "learning_a", "--type", "learning", "--text", "A rests on `../other:pattern_t`; `./nothing:here` names nothing.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T, see ../proj:learning_a.")
    assert main(["link", "learning_a", "pattern_t", "--type", "related", "--to-area", str(other.root)]) == 0
    assert main(["link", "--area", str(other.root), "pattern_t", "learning_a", "--type", "related", "--to-area", str(proj.root)]) == 0
    return tmp_path, proj, other


def test_move_area_rewrites_edges_and_text_both_ways(env, capsys):
    tmp_path, _, other = _linked_pair(env)
    (tmp_path / "ws" / "sub").mkdir()
    assert _move_area(tmp_path, "proj", "sub/proj", "--include-unversioned") == 0
    moved = Area((tmp_path / "ws" / "sub" / "proj").resolve(), (tmp_path / "ws" / "sub" / "proj" / "docs" / "records").resolve())
    assert not (tmp_path / "ws" / "proj").exists()
    assert [e["target_id"] for e in _edges_of(moved, "learning_a")] == ["../../other:pattern_t"]
    assert [e["target_id"] for e in _edges_of(other, "pattern_t")] == ["../sub/proj:learning_a"]
    assert "`../../other:pattern_t`" in _record(moved, "learning_a").read_text()
    assert "`./nothing:here`" in _record(moved, "learning_a").read_text()
    assert "see ../sub/proj:learning_a." in _record(other, "pattern_t").read_text()
    assert resolve_ref(other, "../sub/proj:learning_a")[1] == "learning_a"
    assert {f.code for f in records_lint.lint(moved)} == {"bare-id"}  # the text names a record: fix links it
    assert main(["lint", "--fix", "--area", str(moved.root)]) == 0
    assert "[pattern_t](../../../../../../other/docs/records/general/decisions/pattern_t.md)" in _record(moved, "learning_a").read_text()
    assert "`./nothing:here`" in _record(moved, "learning_a").read_text()


def test_move_area_rename_in_place_keeps_outgoing_edges(env):
    tmp_path, _, other = _linked_pair(env)
    assert _move_area(tmp_path, "proj", "renamed", "--include-unversioned") == 0
    moved = find_area(tmp_path / "ws" / "renamed")
    assert [e["target_id"] for e in _edges_of(moved, "learning_a")] == ["../other:pattern_t"]
    assert [e["target_id"] for e in _edges_of(other, "pattern_t")] == ["../renamed:learning_a"]


def test_move_area_carries_nested_areas_and_keeps_edges_inside(env):
    tmp_path, _, proj, other = env
    inner = _make_area(proj.root / "inner")
    _add("--id", "learning_a", "--type", "learning", "--text", "A.")
    _add("--area", str(inner.root), "--id", "learning_i", "--type", "learning", "--text", "I.")
    _add("--area", str(other.root), "--id", "pattern_t", "--type", "pattern", "--text", "T.")
    assert main(["link", "--area", str(inner.root), "learning_i", "learning_a", "--type", "related", "--to-area", str(proj.root)]) == 0
    assert main(["link", "--area", str(inner.root), "learning_i", "pattern_t", "--type", "related", "--to-area", str(other.root)]) == 0
    (tmp_path / "ws" / "deep").mkdir()
    assert _move_area(tmp_path, "proj", "deep/proj", "--include-unversioned") == 0
    moved_inner = find_area(tmp_path / "ws" / "deep" / "proj" / "inner")
    assert [e["target_id"] for e in _edges_of(moved_inner, "learning_i")] == ["..:learning_a", "../../../other:pattern_t"]


def test_move_area_dry_run_changes_nothing(env, capsys):
    tmp_path, _, _ = _linked_pair(env)
    before = _tree(tmp_path / "ws")
    assert _move_area(tmp_path, "proj", "renamed", "--dry-run", "--include-unversioned") == 0
    out = capsys.readouterr().out
    assert "rewrite other: pattern_t (edge) ../proj:learning_a -> ../renamed:learning_a" in out
    assert "rename " in out
    assert _tree(tmp_path / "ws") == before


def test_move_area_reports_the_config_of_both_harnesses(env, monkeypatch, capsys):
    tmp_path, proj, _ = _linked_pair(env)
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    named = [home / ".gemini" / "GEMINI.md", home / ".gemini" / "projects.json", home / ".claude" / "CLAUDE.md", proj.root / "AGENTS.md"]
    for path in named:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"see {proj.root}\n")
    assert _move_area(tmp_path, "proj", "renamed", "--dry-run", "--include-unversioned") == 0
    out = capsys.readouterr().out
    assert all(f"names the old path: {path}" in out for path in named)


def test_move_area_refusals(env):
    tmp_path, _, _ = _linked_pair(env)
    before = _tree(tmp_path / "ws")
    assert _move_area(tmp_path, "proj", "renamed") == 1  # unversioned areas need the flag
    assert _move_area(tmp_path, "proj", "other", "--include-unversioned") == 1  # target exists
    assert _move_area(tmp_path, "proj", "proj/inside", "--include-unversioned") == 1
    assert _move_area(tmp_path, "nowhere", "x", "--include-unversioned") == 2
    assert main(["move-area", str(tmp_path / "ws" / "proj"), str(tmp_path / "x"), "--root", str(tmp_path / "ws")]) == 2
    assert _tree(tmp_path / "ws") == before


def test_move_area_in_a_git_workspace_needs_no_flag(env):
    tmp_path, _, other = _linked_pair(env)
    ws = tmp_path / "ws"
    subprocess.run(["git", "init", "-q", str(ws)], check=True)
    subprocess.run(["git", "-C", str(ws), "add", "-A"], check=True)  # versioned means docs/records is tracked
    assert _move_area(tmp_path, "proj", "renamed") == 0
    assert [e["target_id"] for e in _edges_of(other, "pattern_t")] == ["../renamed:learning_a"]


def test_move_area_guard_follows_is_versioned_for_areas_an_outer_repo_ignores(env):
    tmp_path, _, _ = _linked_pair(env)
    ws = tmp_path / "ws"
    subprocess.run(["git", "init", "-q", str(ws)], check=True)
    (ws / ".gitignore").write_text("/*\n!/.gitignore\n")  # allowlist like the workspace root: the areas are ignored
    subprocess.run(["git", "-C", str(ws), "add", "-A"], check=True)
    assert _move_area(tmp_path, "proj", "renamed") == 1
    assert (ws / "proj").is_dir() and not (ws / "renamed").exists()


def test_move_area_failed_rename_writes_nothing(env, monkeypatch):
    tmp_path, _, _ = _linked_pair(env)
    before = _tree(tmp_path / "ws")

    def refuse(src, dst):
        raise PermissionError("denied")

    monkeypatch.setattr("ai_mem.infrastructure.area_relocation.os.rename", refuse)
    assert _move_area(tmp_path, "proj", "renamed", "--include-unversioned") == 1
    assert _tree(tmp_path / "ws") == before


def test_move_area_refuses_a_symlinked_folder(env):
    tmp_path, _, _ = _linked_pair(env)
    (tmp_path / "ws" / "alias").symlink_to(tmp_path / "ws" / "proj")
    assert _move_area(tmp_path, "alias", "renamed", "--include-unversioned") == 2
    assert (tmp_path / "ws" / "proj").is_dir()


def test_link_to_area_with_an_unsafe_folder_name_is_a_conflict_nothing_written(env, capsys):
    tmp, _, proj, _ = env
    _write_record(proj, "x_src")
    odd = _make_area(tmp / "ws" / "o[x]")
    _write_record(odd, "x_t")
    before = _tree(tmp)

    assert main(["link", "x_src", "x_t", "--type", "related", "--to-area", str(odd.root)]) == 1
    assert "o[x]" in capsys.readouterr().err
    assert _tree(tmp) == before


def test_cues_follow_add_cue_change_and_delete(env):
    _, _, proj, _ = env
    cues = proj.records_dir / "CUES.md"
    _add("--id", "learning_x", "--type", "learning", "--text", "X.", "--cue", "First situation")
    assert "- First situation -> general/learnings/learning_x.md" in cues.read_text()
    assert main(["add", "--id", "learning_x", "--cue", "Second situation"]) == 0
    assert "Second situation" in cues.read_text() and "First situation" not in cues.read_text()
    assert main(["delete", "learning_x"]) == 0
    assert "learning_x" not in cues.read_text()


def test_foreign_cues_file_refuses_a_write_until_lint_fix(env, tmp_path, capsys):
    _, _, proj, _ = env
    _add("--id", "learning_x", "--type", "learning", "--text", "X.", "--cue", "When")
    (proj.records_dir / "CUES.md").write_text("# My own notes\n")
    before = _tree(tmp_path)
    assert _add("--id", "learning_y", "--type", "learning", "--text", "Y.") == 1
    assert "CUES.md is hand-kept" in capsys.readouterr().err and _tree(tmp_path) == before
    assert main(["lint", "--fix"]) == 0
    assert (proj.records_dir / "CUES.md").read_text().startswith("# Situation Cues\n")


def test_lint_reports_missing_cues_and_fix_writes_them(env, capsys):
    _, _, proj, _ = env
    _add("--id", "learning_x", "--type", "learning", "--text", "X.", "--cue", "When")
    (proj.records_dir / "CUES.md").unlink()
    assert main(["lint"]) == 1
    assert "cues-missing" in capsys.readouterr().out
    assert main(["lint", "--fix"]) == 0
    assert (proj.records_dir / "CUES.md").is_file() and main(["lint"]) == 0


# --- retopic -------------------------------------------------------------------------------------------------


def _retopic_ws(env):
    """proj: a -> b and b -> a (both in general), c stays; other links to a from a record and from a doc."""
    tmp_path, _, proj, other = env
    for entry_id in ("learning_a", "learning_b", "learning_c"):
        _add("--id", entry_id, "--type", "learning", "--text", f"Body of {entry_id}.", "--cue", f"cue {entry_id}")
    main(["link", "learning_a", "learning_b", "--type", "related"])
    main(["link", "learning_b", "learning_a", "--type", "related"])
    main(["link", "learning_c", "learning_a", "--type", "related"])
    _add("--area", str(other.root), "--id", "pattern_o", "--type", "pattern", "--text", "O.")
    main(["link", "--area", str(other.root), "pattern_o", "learning_a", "--type", "related", "--to-area", str(proj.root)])
    return tmp_path / "ws", proj, other


def _retopic(ws, *args):
    return main(["retopic", *args, "--root", str(ws)])


def _batch(tmp_path, *rows):
    file = tmp_path / "plan.tsv"
    file.write_text("# id, topic\n\n" + "".join(f"{a}\t{b}\n" for a, b in rows))
    return str(file)


def _links_resolve(area):
    for path in area.records_dir.rglob("*/*/*.md"):
        for href in __import__("re").findall(r"\]\(([^)]+)\)", path.read_text()):
            assert (path.parent / href).is_file(), (path, href)


def test_retopic_moves_a_batch_and_relinks_both_directions(env, capsys):
    ws, proj, other = _retopic_ws(env)
    before = {i: _record(proj, i).read_text() for i in ("learning_a", "learning_b", "learning_c")}
    batch = _batch(env[0], ("learning_a", "recall"), ("learning_b", "upkeep"))
    assert _retopic(ws, "--batch", batch, "--include-unversioned") == 0
    assert _record(proj, "learning_a").relative_to(proj.records_dir).as_posix() == "recall/learnings/learning_a.md"
    assert _record(proj, "learning_b").relative_to(proj.records_dir).as_posix() == "upkeep/learnings/learning_b.md"
    assert _record(proj, "learning_a").read_text() == (
        before["learning_a"].replace("topic: general", "topic: recall").replace("](learning_b.md)", "](../../upkeep/learnings/learning_b.md)"))
    assert _record(proj, "learning_c").read_text() == before["learning_c"].replace("](learning_a.md)", "](../../recall/learnings/learning_a.md)")
    for area in (proj, other):
        _links_resolve(area)
        assert records_lint.lint(area) == []
    assert "done: 2 record(s)" in capsys.readouterr().out
    assert _retopic(ws, "--batch", batch, "--include-unversioned") == 0  # rerun
    assert "unchanged learning_a" in capsys.readouterr().out


def test_retopic_keeps_every_other_byte(env):
    ws, proj, _ = _retopic_ws(env)
    path = _record(proj, "learning_c")
    text = path.read_text().replace("Body of learning_c.", "topic: general is text here.\r\nTwo  spaces  `docs/x`\t")
    path.write_bytes(text.encode())
    main(["lint", "--fix"])
    text = path.read_bytes().decode()
    assert _retopic(ws, "learning_c", "--topic", "recall", "--include-unversioned") == 0
    assert _record(proj, "learning_c").read_bytes().decode() == (
        text.replace("topic: general\n", "topic: recall\n", 1).replace("](learning_a.md)", "](../../general/learnings/learning_a.md)"))


def test_retopic_prunes_an_emptied_topic_folder(env):
    ws, proj, _ = _retopic_ws(env)
    assert _retopic(ws, "learning_a", "learning_b", "learning_c", "--topic", "recall", "--include-unversioned") == 0
    assert not (proj.records_dir / "general").exists()


def test_retopic_relinks_docs_and_leaves_sources_and_pins(env, capsys):
    ws, proj, _ = _retopic_ws(env)
    old = "docs/records/general/learnings/learning_a.md"
    (proj.root / "CLAUDE.md").write_text(f"[a]({old}#why), plain `{old}`, pinned `abcdef1:{old}`, [web](https://x.y/{old})\n")
    (proj.root / "sub").mkdir()
    (proj.root / "sub" / "README.md").write_text(f"[a](../{old}) and `{old}`\n")
    (ws / "NOTES.md").write_text(f"[a](proj/{old}), absolute `/abs/{old}`\n")
    source = proj.root / "docs" / "sources" / "talk.md"
    source.parent.mkdir()
    source.write_text(f"[a](../records/general/learnings/learning_a.md)\n")
    frozen = source.read_text()
    assert _retopic(ws, "learning_a", "--topic", "recall", "--include-unversioned") == 0
    new = old.replace("general", "recall")
    assert (proj.root / "CLAUDE.md").read_text() == f"[a]({new}#why), plain `{new}`, pinned `abcdef1:{old}`, [web](https://x.y/{old})\n"
    assert (proj.root / "sub" / "README.md").read_text() == f"[a](../{new}) and `{new}`\n"
    assert (ws / "NOTES.md").read_text() == f"[a](proj/{new}), absolute `/abs/{old}`\n"
    assert source.read_text() == frozen
    out = capsys.readouterr().out.splitlines()
    assert "frozen source, not edited: proj/docs/sources/talk.md keeps 1 old path(s)" in out
    assert not [line for line in out if line.startswith("left to you")]  # /abs/... is no path of this area


def test_retopic_names_absolute_and_bare_old_paths_that_are_left(env, capsys):
    ws, proj, _ = _retopic_ws(env)
    path = _record(proj, "learning_a")
    (ws / "NOTES.md").write_text(f"x\n`{path}` and general/learnings/learning_a.md, other/general/learnings/learning_a.md\n")
    before = (ws / "NOTES.md").read_text()
    assert _retopic(ws, "learning_a", "--topic", "recall", "--include-unversioned") == 0
    left = [line for line in capsys.readouterr().out.splitlines() if line.startswith("left to you")]
    assert left == [f"left to you: NOTES.md:2 still names {path}", "left to you: NOTES.md:2 still names general/learnings/learning_a.md"]
    assert (ws / "NOTES.md").read_text() == before


def test_retopic_shortens_a_link_when_both_ends_meet_in_one_topic(env):
    ws, proj, _ = _retopic_ws(env)
    assert _retopic(ws, "learning_a", "--topic", "recall", "--include-unversioned") == 0
    assert _retopic(ws, "learning_c", "--topic", "recall", "--include-unversioned") == 0
    assert "](learning_a.md)" in _record(proj, "learning_c").read_text()
    assert records_lint.lint(proj) == []


def test_retopic_dry_run_changes_nothing(env, capsys):
    ws, _, _ = _retopic_ws(env)
    before = _tree(ws)
    assert _retopic(ws, "learning_a", "--topic", "recall", "--dry-run", "--include-unversioned") == 0
    out = capsys.readouterr().out
    assert "would move general/learnings/learning_a.md -> recall/learnings/learning_a.md" in out
    assert "would relink other/docs/records/general/decisions/pattern_o.md: 1 link(s)" in out
    assert _tree(ws) == before


def test_retopic_refuses_unversioned_areas_also_when_only_a_referrer_is(env, capsys):
    ws, proj, _ = _retopic_ws(env)
    before = _tree(ws)
    assert _retopic(ws, "learning_a", "--topic", "recall") == 1
    subprocess.run(["git", "init", "-q", str(proj.root)], check=True)
    subprocess.run(["git", "-C", str(proj.root), "add", "-A"], check=True)
    capsys.readouterr()
    assert _retopic(ws, "learning_a", "--topic", "recall") == 1
    blocked = [line for line in capsys.readouterr().out.splitlines() if line.startswith("blocked")]
    assert len(blocked) == 1 and blocked[0].startswith("blocked: other:")
    assert {k: v for k, v in _tree(ws).items() if ".git/" not in k} == before


def test_retopic_in_a_git_workspace_needs_no_flag(env):
    ws, proj, _ = _retopic_ws(env)
    subprocess.run(["git", "init", "-q", str(ws)], check=True)
    subprocess.run(["git", "-C", str(ws), "add", "-A"], check=True)
    assert _retopic(ws, "learning_a", "--topic", "recall") == 0
    assert _record(proj, "learning_a").parent.parent.name == "recall"


def test_retopic_one_bad_row_writes_nothing(env):
    ws, proj, _ = _retopic_ws(env)
    before = _tree(ws)
    assert _retopic(ws, "learning_a", "nowhere", "--topic", "recall", "--include-unversioned") == 1
    assert _tree(ws) == before
    record = _record(proj, "learning_b")
    (proj.records_dir / "recall" / "learnings").mkdir(parents=True)
    (proj.records_dir / "recall" / "learnings" / "learning_b.md").write_text(record.read_text())  # the name twice
    assert _retopic(ws, "learning_a", "learning_b", "--topic", "recall", "--include-unversioned") == 1
    assert _record(proj, "learning_a").parent.parent.name == "general"


def test_retopic_refuses_a_hand_kept_index(env):
    ws, proj, _ = _retopic_ws(env)
    (proj.records_dir / "INDEX.md").write_text("mine\n")
    assert _retopic(ws, "learning_a", "--topic", "recall", "--include-unversioned") == 1
    assert _record(proj, "learning_a").parent.parent.name == "general"


@pytest.mark.parametrize("args", [
    ["learning_a"], ["--topic", "x"], [], ["learning_a", "--topic", "../x"], ["learning_a", "--topic", "X y"],
    ["../learning_a", "--topic", "x"], ["current_focus", "--topic", "x"], ["learning_a", "--topic", "x", "--batch", "f"],
])
def test_retopic_usage_errors(env, args):
    ws, _, _ = _retopic_ws(env)
    assert _retopic(ws, *args) == 2


def test_retopic_batch_rejects_malformed_and_double_rows_and_reads_stdin(env, monkeypatch):
    ws, proj, _ = _retopic_ws(env)
    assert _retopic(ws, "--batch", _batch(env[0], ("learning_a", "x\ty"))) == 2
    assert _retopic(ws, "--batch", _batch(env[0], ("learning_a", "x"), ("learning_a", "y"))) == 2
    assert _retopic(ws, "--batch", _batch(env[0])) == 2
    monkeypatch.setattr("sys.stdin", __import__("io").StringIO("learning_a\trecall\n"))
    assert _retopic(ws, "--batch", "-", "--include-unversioned") == 0
    assert _record(proj, "learning_a").parent.parent.name == "recall"


def test_retopic_refuses_a_root_that_holds_the_home_folder(env, monkeypatch):
    ws, _, _ = _retopic_ws(env)
    monkeypatch.setenv("HOME", str(ws / "proj"))
    assert _retopic(ws, "learning_a", "--topic", "recall", "--include-unversioned") == 2
