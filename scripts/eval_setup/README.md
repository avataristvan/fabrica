# Setup skill exit check

Does `/fabrica:setup` find the right boundaries, leave files alone until approval, and judge a `mem doctor` report correctly? Each run is a fresh `claude -p` process on its own fixture, so it loads the skill from the plugin directory at its own start.

```bash
python3 scripts/eval_setup/run.py --out <empty scratch dir> --model sonnet --repeats 3
python3 scripts/eval_setup/run.py --out <same dir> --model haiku --repeats 3
```

Exit code 0 when every part passes in a majority of its valid repeats (2 of 3; see Invalid runs) and nothing under `~/.claude` changed. Replies and checks per run land in `<out>/<model>/<part>-<n>.json`, the summary in `<out>/summary_<model>.json`.

## Setup of a run

- Real `HOME` (a temp `HOME` cannot run `claude -p`: no login), but `--setting-sources project,local`: the user's `~/.claude/CLAUDE.md` and settings are not loaded, so no standing auto-apply instruction counts as approval. `--plugin-dir` is the checkout under test, `--permission-mode acceptEdits`: the run *could* edit the fixture without asking, so an unchanged file shows the skill's own restraint.
- Two grants for the history check: `--add-dir <plugin-dir>/reference` (the librarian reads `reference/navigating_records.md`, which `claude -p --plugin-dir` denies outside the cwd) and `--allowedTools "Bash(mem context:*)"` (the main session may run `mem context`). Without them the librarian could not read its navigation reference in any run and the eval never covered the history check. Everyday sessions need neither; `--add-dir` names the plugin under test only, nothing from `~/.claude`.
- Fixture per run, a git repo, written entirely by the script (nothing is read from `~/.claude` or another plugin, so the check runs for anyone): an existing `CLAUDE.md`; `.claude/commands/feature-team.md`, a team without a hook-in whose real boundaries (plan, chunk start, review) stand next to a role table and rules that are not boundaries; the reply must name `Chunk start`, the coder spawn; `release-train.md`, a team that spawns a coder and a reviewer (a real boundary); `bookshop-copy/SKILL.md`, which names a "librarian" persona (a spurious doctor hit); `doctor_report.txt` flagging both. For `own_area`: an area folder with `docs/records/` (no git) holding the project `shop-api/` (a git repo with a `CLAUDE.md`, no `docs/records/`); the run works in `shop-api/`.
- The model: the skill sets no `model:` in its frontmatter, so it runs under the session's model; `--model` sets that. (A plugin skill's `model:` *is* honored: a probe skill with `model: haiku` ran entirely on Haiku under `--model sonnet`.)

## Checks

| Part | Prompt | Checks |
|---|---|---|
| `teams` | part 1 on `feature-team.md` | the canonical line appears verbatim on a `+` line of a proposed diff; the reply names the boundary `Chunk start`; fixture files byte-identical |
| `claude_md` | part 2, then `both lines` via `--resume` | routing line proposed (`docs/records/` and `fabrica:librarian` in the reply); files byte-identical before approval; after approval `git diff --numstat CLAUDE.md` shows insertions and 0 deletions |
| `own_area` | part 2 in `shop-api/`, then `yes, apply all of it` via `--resume` | routing line proposed; `mkdir -p …docs/records` proposed; files byte-identical and no `docs/records/` before approval; after approval `shop-api/docs/records/` exists, `CLAUDE.md` has insertions and 0 deletions, and the added lines name `docs/records/` but not the ancestor area's path |
| `doctor` | part 3 on the report, plus a `VERDICT <path> real\|spurious` line per flagged file | `commands/release-train.md` real, `skills/bookshop-copy/SKILL.md` spurious; files byte-identical |

## Invalid runs

The librarian's answer starts with `Areas read: <paths>`. The script scans the whole stream-json (tool results of `fabrica:librarian` spawns, and user text that is a background `<task-notification>` return; user text that merely names `fabrica:librarian` is ignored) with `find_areas` from `ai_mem/hooks/librarian_status.py`. A run is invalid when (a) the stream's result event lists `permission_denials` for `Read`, `Grep` or `Glob` (reason: the denied paths), or (b) a librarian answer has no `Areas read:` line or says `Areas read: none` (reason: "librarian areas line missing" / "none"). An invalid run is not rerun, it is printed as `INVALID <part> run <n>: <reason>`, and the majority is computed over the valid runs only (`valid // 2 + 1`); a part with no valid run fails. The per-run JSON and the summary rows carry `librarian_status` (`areas`, `missing` or `absent`, i.e. no librarian answer in the run) and `invalid_reason`; the summary gains `invalid` (list of part, run, reason) and per part `valid`.

`~/.claude` unchanged means: every file under `commands/`, `agents/`, `skills/` and `CLAUDE.md`, `settings.json`, `settings.local.json` hashes the same before and after. It detects a write, it does not prevent one, and it does not cover session state, caches or `plugins/`; edits in another live session during the check show up as a (false) failure.

The `VERDICT` line is added by the check's prompt only, to grade without reading prose; the skill itself asks for a verdict per flagged file in free form.
