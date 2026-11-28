# Plain path vs librarian: the runner

Runs the measurement of [`docs/experiments/plain-path-vs-librarian/`](../../docs/experiments/plain-path-vs-librarian/README.md):
does an asking session that reads the records itself find what the librarian finds, and at what cost?
The experiment holds the question, the pass rule and the results; this file says how to run it.
Scoring is `scripts/eval_librarian/score.py --gold <questions> <results>`.

## Run

```bash
python3 scripts/eval_plain_path/run.py --questions scripts/eval_plain_path/questions.json --pilot
python3 scripts/eval_plain_path/run.py --questions scripts/eval_plain_path/questions.json --repeats 3
```

| Flag | Default | Meaning |
|---|---|---|
| `--questions` | (required) | questions JSON: `area`, `questions[]` with `id`, `question`, `asked_area`, `origin`, `gold`, `carriers` |
| `--arms` | all five | `control`, `p1-sonnet`, `p1-haiku`, `p2-sonnet`, `p2-haiku` |
| `--repeats` | 3 | runs per arm and question |
| `--only` | all | comma-separated question ids |
| `--out` | `<main checkout>/data/runs/plain-path-vs-librarian/<today>` | raw stream-json, one `<arm>/<q>-<run>.jsonl` per run (never committed: `data/` is gitignored) |
| `--results` | `<out>/results.json` | results JSON to write or extend |
| `--plugin-dir` | the main checkout | plugin the control arm loads; the navigation reference is read from its `reference/` |
| `--total-source` | `events` | total tokens summed over assistant events (subagents included) or taken from the result event's `modelUsage` |
| `--workers` | 4 | parallel `claude` processes |
| `--pilot` | off | q1 × every arm × 1 run, outside the results: prints both total-token sources, whether the user's `CLAUDE.md` shows in the stream, the tools offered, the models used and every permission denial split into main session and subagent |

A run already present in the results file (same arm, question and run number) is skipped, so an interrupted
measurement is resumed by running the same command again; invalid runs are present too, so they are never rerun.
A resume whose flags differ from an arm's stored `setup` is refused. A process that cannot start (no `claude` on
the PATH) is reported and not recorded. Results are written after every run.

## Arms

- `control`: a sonnet session spawns `fabrica:librarian` (its own model) and prints the handback verbatim. The answer
  is taken from the handback in the stream (tool result of the spawn, or a task notification), not from the echo.
- `p1-*`: the asking session itself reads `reference/navigating_records.md` and follows its "Reading procedure".
- `p2-*`: the asking session reads only the asked area's `INDEX.md`, greps `^cue:` in every area of the chain upward,
  then follows steps 3 to 5 of the reference.

Every arm answers `Areas read: …` / `Answer: …` / `Relied on: …`. `gold` and `carriers` never reach a prompt.

## Environment

Each run is a fresh `claude -p` in an empty temporary directory outside the workspace, with
`--setting-sources project,local`, `--add-dir <chain root>` (the outermost area above the questions' area),
`--tools Read,Grep,Glob` (plus `Agent` for control) and `--output-format stream-json --verbose`. Models are the bare
aliases `sonnet` and `haiku`. The control arm adds `--plugin-dir <plugin dir>` and `--add-dir <plugin dir>/reference`.

`--disallowedTools` denies `Bash Write Edit NotebookEdit WebFetch WebSearch Skill TodoWrite`, for the plain-path arms
also `Agent Task`, and reading the answer keys under the questions' area: `scripts/`, `docs/experiments/`,
`docs/plans/`, `docs/handoff-*.md`, `data/` (earlier runs) and `.claude/worktrees/` (checkouts with their own copies),
written as `Read(//<absolute path>/**)`.

## Invalid runs

A run is invalid (kept in the results with `invalid_reason`, excluded by the scorer, never rerun) when:

- the `claude` process exits non-zero, times out or leaves no `result` event (`crashed: <exit code>`);
- any `tool_use` in the stream, including the librarian subagent's, has a `file_path`, `path`, `glob` or (Glob only)
  `pattern` argument under one of the denied paths (relative ones resolved against the tool's `path`), or a Grep
  result lists a file there, match or context line (`answer-key path touched`);
- a plain-path arm calls `Agent` or `Task` (`agent-spawn in plain-path arm`);
- a Read, Grep or Glob outside the denied paths was denied (`corpus read denied`: the run could not read the corpus);
- the answer has no `Areas read:` line (`no-areas-line`) or says `Areas read: none` (`areas-none`).

A missing `Relied on:` line is a format break (`format_break: true`), scored as an empty list, not invalid.

## relied_on extraction

From the last `Relied on:` line of the answer: a `(plus non-record docs: …)` list is promoted, other parentheticals
dropped, then per comma-separated name the basename without `.md` (`FOCUS` becomes `FOCUS.md`); `none` is empty.
Reference docs count by file stem.

## Tests

`tests/test_eval_plain_path.py` runs on synthetic stream-json with `subprocess.run` replaced; no API call.
