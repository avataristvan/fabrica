"""`is_versioned`: an area counts as versioned only when git tracks its docs/records (real temp repos)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess

import pytest

from ai_mem.infrastructure.area_relocation import is_versioned
from ai_mem.infrastructure.areas import find_area
from ai_mem.mem_cli import main

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git missing")


def _git(path, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    subprocess.run(["git", "-C", str(path), "-c", "commit.gpgsign=false", *args], check=True, capture_output=True, env=env)


def _area(path):
    records = path / "docs" / "records"
    records.mkdir(parents=True)
    (records / "FOCUS.md").write_text("focus\n")
    return find_area(path)


def _commit_all(path):
    _git(path, "add", "-A")
    _git(path, "commit", "-q", "-m", "x")


def test_own_repo_with_tracked_records_is_versioned(tmp_path):
    area = _area(tmp_path / "a")
    _git(area.root, "init", "-q")
    _commit_all(area.root)
    assert is_versioned(area) is True


def test_area_ignored_by_outer_allowlist_repo_is_not_versioned(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / ".gitignore").write_text("/*\n!/.gitignore\n!/CLAUDE.md\n!/docs/\n")
    area = _area(tmp_path / "proj")
    _commit_all(tmp_path)
    assert is_versioned(area) is False


@pytest.mark.parametrize("ignored", [False, True])
def test_untracked_or_ignored_records_are_not_versioned(tmp_path, ignored):
    area = _area(tmp_path / "a")
    _git(area.root, "init", "-q")
    if ignored:
        (area.root / ".gitignore").write_text("docs/records/\n")
        _commit_all(area.root)
    assert is_versioned(area) is False


def test_nested_docs_repo_inside_excluding_parent_is_versioned(tmp_path):
    area = _area(tmp_path / "a")
    _git(area.root, "init", "-q")
    (area.root / ".git" / "info" / "exclude").write_text("/docs/\n")
    _git(area.root / "docs", "init", "-q")
    _commit_all(area.root / "docs")
    assert is_versioned(area) is True


def test_no_git_is_not_versioned(tmp_path):
    assert is_versioned(_area(tmp_path / "a")) is False


def test_doctor_flag_follows_the_function(tmp_path, capsys):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / ".gitignore").write_text("/*\n!/.gitignore\n")
    area = _area(tmp_path / "proj")
    _commit_all(tmp_path)
    assert is_versioned(area) is False
    capsys.readouterr()
    assert main(["doctor", "--root", str(tmp_path), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["areas"][0]["versioned"] is False
