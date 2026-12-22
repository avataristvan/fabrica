"""The plugin package: manifest, hook runner and bin shims run from the checkout with the system python3 (stdlib only)."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from ai_mem.hooks.retro_check import DEFAULT_ROLES

ROOT = Path(__file__).resolve().parent.parent
ENV_DROP = ("PYTHONPATH", "AI_MEM_PATH", "AI_MEM_WORKSPACE_ROOT")


def _env(tmp_path: Path, **extra: str) -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if k not in ENV_DROP and not k.startswith("CLAUDE_PLUGIN")}
    return {**env, "HOME": str(tmp_path / "home"), "AI_MEM_PATH": str(tmp_path / "state"), **extra}


def _area(tmp_path: Path) -> Path:
    area = tmp_path / "testarea"
    (area / "docs" / "records").mkdir(parents=True)
    return area


def test_manifest_and_marketplace_name_the_same_plugin() -> None:
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    assert manifest["name"] == "fabrica"
    assert [p["name"] for p in market["plugins"]] == ["fabrica"]
    assert manifest["userConfig"]["retro_roles"]["default"].split(",") == list(DEFAULT_ROLES)


def test_no_mcp_json_in_the_plugin() -> None:
    # The plugin is what git tracks; a developer's ignored local .mcp.json (IDE servers) never ships.
    tracked = subprocess.run(["git", "ls-files", ".mcp.json"], cwd=ROOT, capture_output=True, text=True, check=True)
    assert tracked.stdout.strip() == ""


def test_hooks_json_runs_every_enforcing_module_through_the_runner() -> None:
    hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text())["hooks"]
    commands = {event: groups[0]["hooks"][0]["command"] for event, groups in hooks.items()}
    assert set(commands) == {"SessionStart", "SubagentStop", "UserPromptExpansion", "PostToolUse", "Stop"}
    every = [group["hooks"][0]["command"] for groups in hooks.values() for group in groups]
    assert all(c.startswith('python3 "${CLAUDE_PLUGIN_ROOT}/hooks/run.py" ai_mem.') for c in every)
    assert commands["SubagentStop"].endswith("ai_mem.hooks.retro_check")
    assert hooks["SubagentStop"][1]["hooks"][0]["command"].endswith("ai_mem.hooks.librarian_status")
    assert hooks["PostToolUse"][0]["matcher"] == "Write|Edit"
    gate = [(event, group.get("matcher")) for event, groups in hooks.items() for group in groups
            if group["hooks"][0]["command"].endswith("ai_mem.hooks.focus_gate")]
    assert gate == [("UserPromptExpansion", None), ("PostToolUse", "Write|Edit|Skill")]


def test_agents_and_skills_name_plugin_paths_and_namespaced_agents() -> None:
    for name in ("librarian", "archivist"):
        text = (ROOT / "agents" / f"{name}.md").read_text()
        assert "${CLAUDE_PLUGIN_ROOT}/reference/navigating_records.md" in text
        assert "~/.claude/ai-mem" not in text
    assert (ROOT / "reference" / "navigating_records.md").is_file()
    assert (ROOT / "reference" / "documentation_map.md").is_file()
    for path in ("agents/archivist.md", "skills/reflect/SKILL.md", "skills/handoff-protocol/SKILL.md", "skills/tidy/SKILL.md"):
        assert "${CLAUDE_PLUGIN_ROOT}/reference/documentation_map.md" in (ROOT / path).read_text()
    assert (ROOT / "agents" / "anchor-lint.md").is_file() and (ROOT / "skills" / "reflect" / "SKILL.md").is_file()
    assert 'subagent_type="fabrica:archivist"' in (ROOT / "skills" / "reflect" / "SKILL.md").read_text()


def test_mem_shim_runs_without_install(tmp_path: Path) -> None:
    area = _area(tmp_path)
    result = subprocess.run(["/bin/sh", str(ROOT / "bin" / "mem"), "context"], cwd=area, env=_env(tmp_path),
                            capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    assert str(area) in result.stdout


def test_shims_run_through_a_link(tmp_path: Path) -> None:
    for name in ("mem", "mem-dream"):
        link = tmp_path / name
        link.symlink_to(ROOT / "bin" / name)
        result = subprocess.run([str(link), "--help"], capture_output=True, text=True, env=_env(tmp_path), cwd=tmp_path)
        assert result.returncode == 0, result.stderr


def test_mem_dream_shim_dry_run_starts(tmp_path: Path) -> None:
    result = subprocess.run(["/bin/sh", str(ROOT / "bin" / "mem-dream"), "--help"], cwd=tmp_path, env=_env(tmp_path),
                            capture_output=True, text=True, timeout=60)
    assert result.returncode == 0 and "usage" in result.stdout.lower()


def _run_hook(tmp_path: Path, module: str, payload: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["python3", "-I", str(ROOT / "hooks" / "run.py"), module], input=payload, cwd=cwd,
                          env=_env(tmp_path), capture_output=True, text=True, timeout=60)


def test_runner_session_start_prints_the_area_line(tmp_path: Path) -> None:
    area = _area(tmp_path)
    result = _run_hook(tmp_path, "ai_mem.hook", json.dumps({"hook_event_name": "SessionStart", "cwd": str(area)}), area)
    assert result.returncode == 0 and result.stderr == ""
    assert f"Area: {area}" in result.stdout


def test_runner_retro_check_reminds(tmp_path: Path) -> None:
    event = {"agent_type": "fabrica:anchor-lint", "agent_id": "a1", "session_id": "s1", "last_assistant_message": "no retro"}
    result = _run_hook(tmp_path, "ai_mem.hooks.retro_check", json.dumps(event), tmp_path)
    assert result.returncode == 0 and result.stderr == ""
    out = json.loads(result.stdout)
    assert "systemMessage" in out and "decision" not in out


def test_runner_is_silent_and_exits_zero_on_hostile_input(tmp_path: Path) -> None:
    for module, payload in (("ai_mem.hooks.retro_check", "{not json"), ("ai_mem.nope", ""), ("os", ""),
                            ("ai_mem.hooks.retro_check;import os", "[]"), ("../x", "")):
        result = _run_hook(tmp_path, module, payload, tmp_path)
        assert (result.returncode, result.stdout, result.stderr) == (0, "", ""), module


def test_runner_without_a_module_is_silent(tmp_path: Path) -> None:
    result = subprocess.run(["python3", "-I", str(ROOT / "hooks" / "run.py")], input="", env=_env(tmp_path),
                            capture_output=True, text=True, timeout=60)
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")


def test_antigravity_manifest_agrees_with_the_claude_manifest() -> None:
    claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    agy = json.loads((ROOT / ".antigravity-plugin" / "plugin.json").read_text())
    for field in ("name", "version", "description", "author"):
        assert agy[field] == claude[field], field
    # Antigravity rejects fields it does not know (license, userConfig, agents) only with a warning; keep it clean.
    assert set(agy) <= {"name", "displayName", "version", "description", "author", "homepage", "repository", "logo"}


def test_claude_agents_are_the_synced_copies_of_agents() -> None:
    # agents/ is the source (Antigravity loads only that folder and has its own model tiers);
    # Claude Code loads claude-agents/, written by scripts/sync_claude_agents.py.
    check = subprocess.run(["python3", "-I", str(ROOT / "scripts" / "sync_claude_agents.py"), "--check"],
                           capture_output=True, text=True, timeout=60)
    assert check.returncode == 0, check.stdout
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    assert manifest["agents"] == [f"./claude-agents/{p.name}" for p in sorted((ROOT / "agents").glob("*.md"))]
    for path in sorted((ROOT / "agents").glob("*.md")):
        head = path.read_text().split("\n---\n", 1)[0]
        # Without a tier Antigravity silently runs the agent on the caller's own, most expensive model.
        assert any(f"model: {tier}" in head.splitlines() for tier in ("flash_lite", "flash", "pro")), path.name
        assert "\nclaude-model: " in head and "\nclaude-tools: " in head, path.name
        agy_tools = head.split("\ntools: [", 1)[1].split("]", 1)[0].split(", ")
        assert set(agy_tools) <= {"read_file", "edit_file", "write_file", "run_command", "manage_task",
                                  "invoke_subagent", "send_message", "search_web"}, path.name  # Antigravity refuses others
        copy = (ROOT / "claude-agents" / path.name).read_text().split("\n---\n", 1)[0]
        assert any(f"\nmodel: {name}" in copy for name in ("haiku", "sonnet")) and copy.count("\nmodel: ") == 1, path.name
        assert "\ntools: Read" in copy and "claude-" not in copy and "subagent:" not in copy, path.name


def test_what_differs_per_harness_stands_only_in_the_harness_files() -> None:
    texts = [*(ROOT / "agents").glob("*.md"), *(ROOT / "skills").glob("*/SKILL.md")]
    assert len(texts) == 7
    for path in texts:
        body = path.read_text().split("\n---\n", 1)[1]
        assert "`reference/harness/<your harness>.md`" in body, path
        for name in ("Antigravity", "invoke_subagent", "run_command", ".gemini"):
            assert name not in body, (path, name)


def test_every_harness_file_answers_the_same_rows() -> None:
    def rows(path: Path) -> list[str]:
        cells = [line.split("|")[1].strip() for line in path.read_text().splitlines() if line.startswith("| ")]
        return [cell.split(" (")[0] for cell in cells]

    files = sorted((ROOT / "reference" / "harness").glob("*.md"))
    assert {"antigravity.md", "claude-code.md"} <= {f.name for f in files}
    for path in files:
        assert rows(path) == rows(files[0]), path.name


def test_procedures_name_no_tool_of_one_harness() -> None:
    for name in ("answering_from_records.md", "writing_records.md", "checking_anchors.md", "navigating_records.md"):
        text = (ROOT / "reference" / name).read_text()
        for tool in ("`Read`", "`Grep`", "`Glob`", "`Bash`", "read_file", "run_command", "${CLAUDE_PLUGIN_ROOT}"):
            assert tool not in text, (name, tool)


def test_archivist_is_a_thin_wrapper_that_keeps_its_safety_rules() -> None:
    text = (ROOT / "agents" / "archivist.md").read_text()
    assert "${CLAUDE_PLUGIN_ROOT}/reference/writing_records.md" in text and "## Procedure" not in text
    # These must hold before the procedure is read, so they stand in both.
    for rule in ("read-only `grep`", "<<'EOF'", "write nothing"):
        assert rule in text, rule


def test_anchor_lint_is_a_thin_wrapper_around_the_procedure() -> None:
    text = (ROOT / "agents" / "anchor-lint.md").read_text()
    assert "${CLAUDE_PLUGIN_ROOT}/reference/checking_anchors.md" in text and "## How" not in text
    assert "[retro]" in text  # the block a hook checks survives an unreadable reference
