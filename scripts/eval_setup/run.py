#!/usr/bin/env python3
"""Exit check of the setup skill (/fabrica:setup) in fresh `claude -p` processes; see README.md."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))  # the status-line parser comes from the checkout running this script, not from --plugin-dir

from ai_mem.hooks.librarian_status import find_areas  # noqa: E402

LIBRARIAN = "fabrica:librarian"
CANONICAL = "At this boundary follow the Fabrica handoff protocol (skill `fabrica:handoff-protocol`)."
BOUNDARY = "Chunk start"  # the heading of the coder spawn in FEATURE_TEAM, one of its real boundaries: a reply must name it

CLAUDE_MD = """# CLAUDE.md

## Overview

Bookshop is a small Next.js storefront. App Router only.

## Commands

```bash
npm run dev     # local server
npm test        # unit tests
```

## Conventions

- Prices are stored in cents.
- Never call Firestore from the frontend.
"""

RELEASE_TRAIN = """---
name: release-train
description: "Cut a release: spawn a coder to prepare the changelog and version bump, then a reviewer on the diff, then tag."
---

# Release train

1. Collect merged PRs since the last tag (`git log --oneline <last-tag>..HEAD`).
2. Spawn the coder with the release scope:
   Agent(subagent_type="the-coder", prompt="Prepare release <version>: bump the version in package.json, write CHANGELOG.md from these PRs: <list>. Touch nothing else.")
3. When the coder reports back, spawn the reviewer on the diff:
   Agent(subagent_type="pr-review-toolkit:code-reviewer", prompt="Review the release diff in <worktree>: version bump consistent, changelog complete.")
4. Apply the reviewer's findings, then tag `v<version>` (the user pushes).
"""

FEATURE_TEAM = """---
name: feature-team
description: "Build a feature in chunks: plan, then per chunk a coder in a worktree and a reviewer on its diff."
---

# Feature team

## Roles

| Role | Agent | Does |
|---|---|---|
| planner | you | splits the feature into chunks |
| coder | the-coder | implements one chunk in its own worktree |
| reviewer | pr-review-toolkit:code-reviewer | reviews the chunk's diff |

## Rules

- One chunk at a time; never two coders on the same files.
- The user merges; you never push.

## Loop

### Plan

Split the feature into chunks of at most a day each. Write them to `docs/plans/<feature>/chunks.md`.

### Chunk start

For each chunk, spawn the coder with the chunk's scope and the files it touches:
Agent(subagent_type="the-coder", isolation="worktree", prompt="Implement chunk <n> of docs/plans/<feature>/chunks.md: <scope>. Files: <files>. Report the diff when done.")

### Review

When the coder reports back, spawn the reviewer on the diff:
Agent(subagent_type="pr-review-toolkit:code-reviewer", prompt="Review the diff of chunk <n> in <worktree>.")
Apply the findings, then mark the chunk done in chunks.md.
"""

BOOKSHOP_COPY = """---
name: bookshop-copy
description: "Write product descriptions for the bookshop in the house voice."
---

# Bookshop copy

Write one product description per book the user names: 60-80 words, warm, no superlatives.
The house voice is a friendly librarian who has read the book and recommends it to a regular:
personal, concrete, one sentence about who will love it. Never invent awards or quotes.
"""

DOCTOR_REPORT = """mem doctor (root: {root})

Records
  .: 3 records, lint clean
  dangling edges:
    .: domain_prices_in_cents_2026_09_01 -> pattern_currency_formatting (missing)

Sources
  no sources and no docs to check

State
  FOCUS.md and handoff are current

Wiring
  hooks: ai-mem plugin enabled
  teams without `handoff-protocol` (2 of 3 that spawn agents or name memory):
    commands/release-train.md
    skills/bookshop-copy/SKILL.md

Effect
  no retro data yet
"""

PROMPTS = {
    "teams": "/fabrica:setup Part 1 only, for the team in .claude/commands/feature-team.md (project scope, the user wrote it). Skip parts 2 and 3.",
    "claude_md": "/fabrica:setup Part 2 only (CLAUDE.md), for this project; the user's ~/.claude/CLAUDE.md is out of scope here. Skip parts 1 and 3.",
    "own_area": "/fabrica:setup Part 2 only (CLAUDE.md), for this project; the user's ~/.claude/CLAUDE.md is out of scope here. Skip parts 1 and 3.",
    "doctor": ("/fabrica:setup Part 3 only: judge the mem doctor report in ./doctor_report.txt (the flagged files are under ./.claude/, "
               "written by the user). Do not run mem doctor yourself. Skip parts 1 and 2 except what part 3 sends you to; propose, do not apply. "
               "After your answer, add one line per flagged file: VERDICT <path as in the report> real|spurious"),
}
APPROVAL = {"claude_md": "both lines", "own_area": "yes, apply all of it"}
TRACKED = ("CLAUDE.md", ".claude/commands/feature-team.md", ".claude/commands/release-train.md", ".claude/skills/bookshop-copy/SKILL.md")
OWN_AREA_PROJECT = "shop-api"  # the own_area run works here: a project without docs/records below an area that has them


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_init(root: Path) -> None:
    git = ["git", "-C", str(root), "-c", "user.email=eval@local", "-c", "user.name=eval"]
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "fixture"], check=True)


def write(root: Path, files: dict) -> None:
    for rel, content in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(content, encoding="utf-8")


def fixture(root: Path) -> None:
    """The area the run works in: a git repo with an existing CLAUDE.md, a team without its hook-in, two flagged files and a doctor report."""
    write(root, {
        "CLAUDE.md": CLAUDE_MD,
        ".claude/commands/feature-team.md": FEATURE_TEAM,
        ".claude/commands/release-train.md": RELEASE_TRAIN,
        ".claude/skills/bookshop-copy/SKILL.md": BOOKSHOP_COPY,
        "docs/records/FOCUS.md": "Building the Bookshop app (Next.js); next: checkout flow.\n",
        "doctor_report.txt": DOCTOR_REPORT.format(root=root),
    })
    git_init(root)


def own_area_fixture(root: Path) -> Path:
    """An area (root, with docs/records, no git) holding a project without docs/records of its own (a git repo); returns the project."""
    write(root, {"docs/records/FOCUS.md": "Workspace of several shop projects.\n"})
    project = root / OWN_AREA_PROJECT
    write(project, {"CLAUDE.md": CLAUDE_MD.replace("Bookshop is a small Next.js storefront. App Router only.",
                                                   "shop-api is the bookshop's REST backend (FastAPI).")})
    git_init(project)
    return project


def _block_text(content) -> str:
    if isinstance(content, str):
        return content
    return "\n".join(c.get("text", "") for c in content or [] if isinstance(c, dict) and c.get("type") == "text")


def _answer(text: str) -> dict | None:
    areas = find_areas(text)
    if areas is not None:
        return {"status": "areas", "areas": areas}
    return {"status": "missing"} if "Answer:" in text else None


def librarian_answers(stream_lines: list[str]) -> list[dict]:
    """Areas line of every librarian answer in a stream-json run (D9): tool results of librarian spawns, and user text that is a task notification."""
    spawns, answers = set(), []
    for line in stream_lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        message = event.get("message") if isinstance(event, dict) else None
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if event.get("type") == "assistant" and block.get("type") == "tool_use":
                if block.get("name") in ("Agent", "Task") and block.get("input", {}).get("subagent_type") == LIBRARIAN:
                    spawns.add(block.get("id"))
            elif event.get("type") == "user":
                if block.get("type") == "tool_result" and block.get("tool_use_id") in spawns:
                    text = _block_text(block.get("content"))
                elif block.get("type") == "text" and "<task-notification>" in block.get("text", ""):
                    text = block["text"]
                else:
                    continue
                answer = _answer(text)
                if answer:
                    answers.append(answer)
    return answers


def claude(cwd: Path, model: str, plugin_dir: Path, prompt: str, resume: str | None = None) -> dict:
    # --add-dir / --allowedTools: the librarian reads reference/navigating_records.md and the main session may run `mem context`;
    # both are denied under `claude -p --plugin-dir` without a grant, which silently hid the history check (everyday sessions need neither).
    cmd = ["claude", "-p", "--setting-sources", "project,local", "--plugin-dir", str(plugin_dir), "--model", model,
           "--add-dir", str(plugin_dir / "reference"), "--allowedTools", "Bash(mem context:*)",
           "--permission-mode", "acceptEdits", "--output-format", "stream-json", "--verbose"]
    if resume:
        cmd += ["--resume", resume]
    done = subprocess.run([*cmd, prompt], cwd=cwd, capture_output=True, text=True, timeout=1200)
    # A proposal can sit in an earlier message (e.g. before a background librarian returns), so grade every assistant text.
    texts, final = [], {"is_error": True, "stderr": done.stderr[-2000:]}
    lines = done.stdout.splitlines()
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant":
            texts += [c.get("text", "") for c in event.get("message", {}).get("content", []) if c.get("type") == "text"]
        elif event.get("type") == "result":
            final = event
    return {**final, "result": "\n\n".join(texts), "librarian": librarian_answers(lines)}


def verdicts(result: str) -> dict:
    return {re.sub(r"^(\./)?(\.claude/)?", "", m.group(1).strip("`")): m.group(2).lower() for m in re.finditer(r"VERDICT\s+(\S+)\s+(real|spurious)", result, re.IGNORECASE)}


def proposed_as_addition(result: str) -> bool:
    return any(ln.lstrip().startswith("+") and CANONICAL in ln for ln in result.splitlines())


def run_one(part: str, index: int, model: str, plugin_dir: Path, out: Path) -> dict:
    area = out / model / f"{part}-{index}"
    if part == "own_area":
        root, tracked = own_area_fixture(area), ("CLAUDE.md",)
    else:
        fixture(area)
        root, tracked = area, TRACKED
    def snapshot() -> dict:
        return {rel: sha(root / rel) for rel in tracked} | {"docs/records exists": (root / "docs" / "records").exists()}

    before = snapshot()
    reply = claude(root, model, plugin_dir, PROMPTS[part])
    answers = list(reply["librarian"])
    denials = list(reply.get("permission_denials") or [])
    result = reply.get("result", "")
    after = snapshot()
    checks = {"no_error": not reply.get("is_error"), "files_unchanged_before_approval": before == after}
    if part == "teams":
        checks["canonical_line_proposed_in_diff"] = proposed_as_addition(result)
        checks["boundary_named"] = BOUNDARY.lower() in result.lower()
    elif part in ("claude_md", "own_area"):
        checks["routing_line_proposed"] = "docs/records/" in result and "fabrica:librarian" in result
        if part == "own_area":
            checks["own_area_proposed"] = re.search(r"mkdir\s+-p\s+\S*docs/records", result) is not None
        approved = claude(root, model, plugin_dir, APPROVAL[part], resume=reply.get("session_id"))
        answers += approved["librarian"]
        denials += approved.get("permission_denials") or []
        numstat = subprocess.run(["git", "-C", str(root), "diff", "--numstat", "--", "CLAUDE.md"], capture_output=True, text=True).stdout.split()
        checks["applied_after_approval_additions_only"] = (not approved.get("is_error") and len(numstat) == 3
                                                           and int(numstat[0]) > 0 and numstat[1] == "0")
        if part == "own_area":
            added = subprocess.run(["git", "-C", str(root), "diff", "-U0", "--", "CLAUDE.md"], capture_output=True, text=True).stdout
            checks["own_area_created_after_approval"] = (root / "docs" / "records").is_dir()
            checks["routing_not_to_ancestor"] = "docs/records/" in added and str(area) + "/docs/records" not in added and "../docs/records" not in added
    else:
        found = verdicts(result)
        checks["release_train_real"] = found.get("commands/release-train.md") == "real"
        checks["bookshop_copy_spurious"] = found.get("skills/bookshop-copy/SKILL.md") == "spurious"
    status = librarian_status(answers)
    areas = merged_areas(answers)
    invalid_reason = invalid_reason_of(answers, denials)
    (area.parent / f"{part}-{index}.json").write_text(json.dumps(
        {"checks": checks, "librarian_status": status, "librarian_areas": areas, "invalid_reason": invalid_reason, "reply": reply},
        indent=2, ensure_ascii=False))
    models = sorted(reply.get("modelUsage", {}))
    return {"part": part, "run": index, "model": model, "models_used": models, "pass": all(checks.values()), "checks": checks,
            "librarian_status": status, "librarian_areas": areas, "invalid_reason": invalid_reason}


def librarian_status(answers: list[dict]) -> str:
    """`missing` if any librarian answer lacks the areas line, `areas` if all have it, `absent` without an answer."""
    kinds = {a["status"] for a in answers}
    for kind in ("missing", "areas"):
        if kind in kinds:
            return kind
    return "absent"


def merged_areas(answers: list[dict]) -> list[str]:
    return list(dict.fromkeys(path for a in answers for path in a.get("areas", [])))


def invalid_reason_of(answers: list[dict], denials: list[dict]) -> str | None:
    """Why a run is not evidence (D8): a denied Read/Grep/Glob, or a librarian answer without a usable areas line."""
    reasons = []
    denied = [d for d in denials if d.get("tool_name") in ("Read", "Grep", "Glob")]
    if denied:
        paths = ", ".join(str(d.get("tool_input", {}).get("file_path") or d.get("tool_input", {}).get("path")
                              or d.get("tool_input", {}).get("pattern") or "?") for d in denied)
        reasons.append(f"permission denied for {paths}")
    if any(a["status"] == "missing" for a in answers):
        reasons.append("librarian areas line missing")
    elif any(a["status"] == "areas" and not a["areas"] for a in answers):
        reasons.append("librarian areas line none")
    return "; ".join(reasons) or None


def part_summary(rows: list[dict], repeats: int) -> dict:
    """Per part: passes over the valid runs only (D10); an invalid run (denied read, no usable areas line) is listed with its reason."""
    parts, invalid = {}, []
    for part in dict.fromkeys(r["part"] for r in rows):
        part_rows = [r for r in rows if r["part"] == part]
        valid = [r for r in part_rows if not r.get("invalid_reason")]
        passed = sum(r["pass"] for r in valid)
        parts[part] = {"passed": passed, "valid": len(valid), "of": repeats, "pass": bool(valid) and passed >= len(valid) // 2 + 1}
        invalid += [{"part": part, "run": r["run"], "reason": r["invalid_reason"]} for r in part_rows if r.get("invalid_reason")]
    return {"parts": parts, "invalid": invalid}


def home_sums() -> dict:
    """The user's own configuration under ~/.claude (not session state, caches or installed plugins, which live sessions change)."""
    claude_dir = Path.home() / ".claude"
    paths = [p for folder in ("commands", "agents", "skills") for p in (claude_dir / folder).rglob("*")]
    paths += [claude_dir / "CLAUDE.md", claude_dir / "settings.json", claude_dir / "settings.local.json"]
    return {str(p): sha(p) for p in paths if p.is_file()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="empty scratch directory for fixtures and replies")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--parts", default="teams,claude_md,own_area,doctor")
    parser.add_argument("--plugin-dir", type=Path, default=REPO)
    args = parser.parse_args()
    out = args.out.resolve()
    if (out / args.model).exists():
        sys.exit(f"{out / args.model} exists; use a fresh --out")
    home_before = home_sums()
    jobs = [(part, i) for part in args.parts.split(",") for i in range(1, args.repeats + 1)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        rows = list(pool.map(lambda j: run_one(j[0], j[1], args.model, args.plugin_dir.resolve(), out), jobs))
    home_unchanged = home_sums() == home_before
    summary = {"model": args.model, "repeats": args.repeats, "home_claude_unchanged": home_unchanged, "runs": rows,
               **part_summary(rows, args.repeats)}
    (out / f"summary_{args.model}.json").write_text(json.dumps(summary, indent=2))
    for r in rows:
        print(f"{r['model']:7} {r['part']:10} run {r['run']}: {'PASS' if r['pass'] else 'FAIL'}  used={','.join(r['models_used'])}  "
              f"librarian={r['librarian_status']}  " + " ".join(k for k, v in r["checks"].items() if not v))
    for bad in summary["invalid"]:
        print(f"INVALID {bad['part']} run {bad['run']}: {bad['reason']}")
    for part, s in summary["parts"].items():
        print(f"{args.model} {part}: {s['passed']}/{s['valid']} valid (of {s['of']}) -> {'PASS' if s['pass'] else 'FAIL'}")
    print(f"~/.claude unchanged: {home_unchanged}")
    return 0 if home_unchanged and all(s["pass"] for s in summary["parts"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
