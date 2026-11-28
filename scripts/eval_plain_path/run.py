#!/usr/bin/env python3
"""Plain path vs librarian: run the five arms (control, p1-sonnet, p1-haiku, p2-sonnet, p2-haiku) in fresh `claude -p`
processes and write a results JSON in the format of scripts/eval_librarian/score.py; see README.md."""
from __future__ import annotations

import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import stream  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
ARMS = {"control": ("control", "sonnet"), "p1-sonnet": ("p1", "sonnet"), "p1-haiku": ("p1", "haiku"),
        "p2-sonnet": ("p2", "sonnet"), "p2-haiku": ("p2", "haiku")}
ALWAYS_DISALLOWED = ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch", "WebSearch", "Skill", "TodoWrite")
# scripts/, docs/experiments/, docs/plans/ and handoffs per D5; data/ holds earlier runs' streams and results,
# .claude/worktrees/ holds checkouts with their own copies of the plans.
DENIED_DIRS = ("scripts", "docs/experiments", "docs/plans", "data", ".claude/worktrees")
DENIED_GLOBS = ("docs/handoff-*.md",)
TIMEOUT = 1200

ANSWER_SHAPE = (
    "Answer in exactly this shape: the first line `Areas read: <comma-separated absolute paths of the areas whose "
    "docs/records/ you read>` (or `Areas read: none`), then `Answer: <your answer>`, then a last line "
    "`Relied on: <comma-separated names (file names without .md) of the records and reference docs your answer rests on>`."
)
CHAIN = ("The chain upward is the asked area and every ancestor folder that holds a docs/records/ directory, "
         "up to and including the outermost one.")
PROMPTS = {
    "control": ('Use the librarian agent (Agent tool, subagent_type "fabrica:librarian") with area {area} and exactly this '
                'one question, verbatim: "{question}". Do not research or answer it yourself. When the librarian returns, '
                "print its reply verbatim and nothing else."),
    "p1": ("Answer a question from the ai-mem records yourself, with Read, Grep and Glob only. Read {nav} and follow its "
           'section "Reading procedure" for the asked area {area}. ' + CHAIN + '\n\nQuestion: "{question}"\n\n' + ANSWER_SHAPE),
    "p2": ("Answer a question from the ai-mem records yourself, with Read, Grep and Glob only. The asked area is {area}. "
           + CHAIN + " Follow exactly this procedure:\n"
           "1. Read {area}/docs/records/INDEX.md. Never read the INDEX.md of the areas above it.\n"
           "2. Grep `^cue:` under the docs/records/ of every area in the chain upward.\n"
           '3. Then follow steps 3 to 5 of the section "Reading procedure" in {nav} (pick candidates, read them, '
           "follow edges one hop).\n\n"
           'Question: "{question}"\n\n' + ANSWER_SHAPE),
}


@dataclass(frozen=True)
class Config:
    area: str
    chain_root: str
    plugin_dir: str
    out: Path
    total_source: str = "events"

    @property
    def denied(self) -> dict:
        return {"dirs": [f"{self.area}/{d}" for d in DENIED_DIRS], "globs": [f"{self.area}/{g}" for g in DENIED_GLOBS]}


def chain_root(area: Path) -> Path:
    """The outermost ancestor (inclusive) of `area` that holds docs/records/."""
    found = area
    for folder in (area, *area.parents):
        if (folder / "docs" / "records").is_dir():
            found = folder
    return found


def main_checkout(path: Path) -> Path:
    common = subprocess.run(["git", "-C", str(path), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True, check=True).stdout.strip()
    return Path(common).parent


def prompt_for(arm: str, question: dict, cfg: Config) -> str:
    family = ARMS[arm][0]
    nav = f"{cfg.plugin_dir}/reference/navigating_records.md"
    return PROMPTS[family].format(area=question["asked_area"], question=question["question"], nav=nav)


def command(arm: str, cfg: Config) -> list[str]:
    """The claude flags of an arm (D5), without the prompt."""
    family, model = ARMS[arm]
    tools = "Read,Grep,Glob" + (",Agent" if family == "control" else "")
    disallowed = [*ALWAYS_DISALLOWED, *(() if family == "control" else ("Agent", "Task"))]
    # `//` marks an absolute path in a permission rule.
    disallowed += [f"Read(/{d}/**)" for d in cfg.denied["dirs"]] + [f"Read(/{g})" for g in cfg.denied["globs"]]
    cmd = ["claude", "-p", "--model", model, "--setting-sources", "project,local", "--add-dir", cfg.chain_root,
           "--tools", tools, "--allowedTools", tools, "--disallowedTools", ",".join(disallowed)]
    if family == "control":
        cmd += ["--plugin-dir", cfg.plugin_dir, "--add-dir", f"{cfg.plugin_dir}/reference"]
    return cmd + ["--output-format", "stream-json", "--verbose"]


def execute(cmd: list[str], prompt: str, raw: Path) -> tuple[list[str], int | None]:
    """One fresh claude process in an empty scratch cwd outside the workspace; the raw stream is kept at `raw`."""
    cwd = tempfile.mkdtemp(prefix="eval-plain-path-")
    try:
        done = subprocess.run([*cmd, prompt], cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT)
        stdout, code = done.stdout, done.returncode
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        code = None
    finally:
        shutil.rmtree(cwd, ignore_errors=True)
    raw.parent.mkdir(parents=True, exist_ok=True)
    raw.write_text(stdout, encoding="utf-8")
    return stdout.splitlines(), code


def score_run(lines: list[str], code: int | None, arm: str, cfg: Config) -> dict:
    evs = stream.events(lines)
    family = ARMS[arm][0]
    found = stream.extract(evs, family)
    reasons = stream.invalid_reasons(evs, family, cfg.denied, code, found["areas_read"])
    result = stream.result_event(evs) or {}
    totals = {"events": stream.total_tokens_events(evs), "modelusage": stream.total_tokens_modelusage(evs)}
    return {**found, "asking_tokens": stream.asking_tokens(evs), "total_tokens": totals[cfg.total_source],
            "duration_ms": result.get("duration_ms"), "num_turns": result.get("num_turns"),
            "invalid": bool(reasons), "invalid_reason": "; ".join(reasons) or None}


def run_one(arm: str, question: dict, index: int, cfg: Config, raw_dir: Path | None = None) -> dict:
    raw = (raw_dir or cfg.out) / arm / f"{question['id']}-{index}.jsonl"
    lines, code = execute(command(arm, cfg), prompt_for(arm, question, cfg), raw)
    return {"run": index, **score_run(lines, code, arm, cfg)}


def setup_of(arm: str, cfg: Config) -> dict:
    return {"prompt": ARMS[arm][0], "model": ARMS[arm][1], "flags": command(arm, cfg), "total_source": cfg.total_source}


def load_results(path: Path, cfg: Config, questions_file: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"date": datetime.date.today().isoformat(), "questions_file": str(questions_file), "area": cfg.area, "arms": []}


def slot(results: dict, arm: str, question: dict, cfg: Config) -> dict:
    """The question entry of an arm in `results`, created in place when missing."""
    entry = next((a for a in results["arms"] if a["arm"] == arm), None)
    if entry is None:
        entry = {"arm": arm, "setup": setup_of(arm, cfg), "questions": []}
        results["arms"].append(entry)
    q = next((q for q in entry["questions"] if q["id"] == question["id"]), None)
    if q is None:
        q = {"id": question["id"], "question": question["question"], "runs": []}
        entry["questions"].append(q)
    return q


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def run_all(questions: list[dict], arms: list[str], repeats: int, cfg: Config, results_path: Path,
            questions_file: Path, workers: int = 4) -> dict:
    """Run every missing (arm, question, run) and write the results after each one; present runs are skipped (resumable)."""
    results = load_results(results_path, cfg, questions_file)
    changed = [a["arm"] for a in results["arms"] if a["arm"] in arms and a["setup"] != setup_of(a["arm"], cfg)]
    if changed:
        sys.exit(f"{results_path}: setup of {', '.join(changed)} differs from this run's flags; use a fresh --results")
    lock = threading.Lock()
    jobs = []
    for arm in arms:
        for question in questions:
            done = {r["run"] for r in slot(results, arm, question, cfg)["runs"]}
            jobs += [(arm, question, i) for i in range(1, repeats + 1) if i not in done]

    def work(job: tuple) -> None:
        arm, question, index = job
        try:
            run = run_one(arm, question, index, cfg)
        except OSError as exc:  # e.g. no `claude` on PATH: nothing ran, so nothing is recorded and a resume runs it
            print(f"{arm:9} {question['id']}-{index}: NOT RUN {exc}", flush=True)
            return
        with lock:
            runs = slot(results, arm, question, cfg)["runs"]
            runs.append(run)
            runs.sort(key=lambda r: r["run"])
            write_json(results_path, results)
        print(f"{arm:9} {question['id']}-{index}: {'INVALID ' + run['invalid_reason'] if run['invalid'] else 'ok'}  "
              f"relied_on={','.join(run['relied_on'])}", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, jobs))
    write_json(results_path, results)
    return results


def pilot(questions: list[dict], arms: list[str], cfg: Config) -> None:
    """q1 x every arm x 1 run, outside the results: what D6's token source and the D5 setup line need to know."""
    question = questions[0]
    for arm in arms:
        raw = cfg.out / "pilot" / arm / f"{question['id']}-1.jsonl"
        lines, code = execute(command(arm, cfg), prompt_for(arm, question, cfg), raw)
        evs = stream.events(lines)
        init = stream.init_event(evs)
        user_md = str(Path.home() / ".claude" / "CLAUDE.md")
        run = score_run(lines, code, arm, cfg)
        print(f"== {arm} {question['id']} (exit {code}, raw {raw})")
        print(f"  total tokens: events={stream.total_tokens_events(evs)} modelusage={stream.total_tokens_modelusage(evs)}")
        print(f"  asking tokens: {run['asking_tokens']}  duration_ms={run['duration_ms']} num_turns={run['num_turns']}")
        print(f"  user CLAUDE.md named in init event: {user_md in json.dumps(init)}; anywhere in stream: "
              f"{any(user_md in line for line in lines)}")
        print(f"  tools offered: {', '.join(init.get('tools') or []) or '(no init event)'}")
        print(f"  models used: {', '.join(sorted(((stream.result_event(evs) or {}).get('modelUsage') or {})))}")
        found = stream.denials(evs)
        for where in ("main", "subagent"):
            seen = [d for d in found if d["where"] == where]
            print(f"  denials ({where}): {len(seen)}")
            for d in seen:
                print(f"    [{d['source']}] {d['tool_name']} {json.dumps(d['tool_input'], ensure_ascii=False)[:200]}")
        print(f"  areas={run['areas_read']} relied_on={run['relied_on']} format_break={run['format_break']} "
              f"invalid={run['invalid_reason']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--questions", required=True, type=Path, help="questions JSON (plan D2)")
    parser.add_argument("--arms", default=",".join(ARMS), help="comma-separated, from: " + ", ".join(ARMS))
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--out", type=Path,
                        help="raw stream directory (default <main checkout>/data/runs/plain-path-vs-librarian/<today>)")
    parser.add_argument("--only", help="comma-separated question ids")
    parser.add_argument("--plugin-dir", type=Path, help="plugin loaded by the control arm (default: the main checkout)")
    parser.add_argument("--results", type=Path, help="results JSON to write or extend (default <out>/results.json)")
    parser.add_argument("--total-source", choices=("events", "modelusage"), default="events",
                        help="total tokens from assistant events (subagents included) or from the result's modelUsage")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--pilot", action="store_true", help="q1 x every arm x 1 run; prints token sources, tools, denials")
    args = parser.parse_args(argv)

    data = json.loads(args.questions.read_text(encoding="utf-8"))
    arms = args.arms.split(",")
    unknown = [a for a in arms if a not in ARMS]
    if unknown:
        parser.error(f"unknown arms: {', '.join(unknown)}")
    questions = data["questions"]
    if args.only:
        wanted = args.only.split(",")
        questions = [q for q in questions if q["id"] in wanted]
        missing = set(wanted) - {q["id"] for q in questions}
        if missing:
            parser.error(f"unknown question ids: {', '.join(sorted(missing))}")
    main_dir = main_checkout(REPO)
    out = (args.out or main_dir / "data" / "runs" / "plain-path-vs-librarian" / datetime.date.today().isoformat()).resolve()
    area = Path(data["area"]).resolve()
    cfg = Config(area=str(area), chain_root=str(chain_root(area)), plugin_dir=str((args.plugin_dir or main_dir).resolve()),
                 out=out, total_source=args.total_source)
    if args.pilot:
        pilot(questions, arms, cfg)
        return 0
    results = run_all(questions, arms, args.repeats, cfg, (args.results or out / "results.json").resolve(),
                      args.questions.resolve(), args.workers)
    invalid = [(a["arm"], q["id"], r["run"], r["invalid_reason"]) for a in results["arms"] for q in a["questions"]
               for r in q["runs"] if r["invalid"]]
    for arm, qid, index, reason in invalid:
        print(f"INVALID {arm} {qid}-{index}: {reason}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
