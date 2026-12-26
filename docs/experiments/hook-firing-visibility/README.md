---
question: Do `--include-hook-events` stream-json and `--debug=hooks` show which fabrica hooks fire in a `claude -p --plugin-dir` run?
status: done
date: 2026-11-28
setup: claude 2.1.332, model haiku, plugin fabrica loaded from the main checkout via --plugin-dir (hooks unchanged since base 8b29961), one run in a throwaway area (docs/records with a one-line FOCUS.md and an empty INDEX.md), --setting-sources project,local, tools Agent Read Grep Glob Write Edit
---

# Hook firing visibility in `claude -p`

Why: the pruning pass builds a trace log only if the existing channels cannot show whether a pruning-scope hook fires (briefing conclusion 1). The trigger is [learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27](../../records/evaluation/learnings/learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27.md): three smoke runs showed only SessionStart.

## Run

One run, prompt on stdin (a prompt placed after the variadic `--allowedTools` is read as a tool name):

```
cd <scratch>/probe-area && claude -p --plugin-dir <fabrica checkout> --setting-sources project,local \
  --include-hook-events --debug=hooks --debug-file <scratch>/debug.log \
  --output-format stream-json --verbose --model haiku --allowedTools "Agent Read Grep Glob Write Edit" < prompt
```

The prompt: spawn `fabrica:librarian` once with a short question, write `hello` to `./probe.txt`, read `./docs/records/FOCUS.md` and edit one character (expect a denial, do not bypass), stop. No `/fabrica:reflect` ran in the session. Outcome: the librarian answered, `probe.txt` was written, the Edit was denied, the scratch FOCUS.md is unchanged, and the real area's `docs/records` has no changes.

## Result

Channels: S = stream-json `system` events `hook_started` / `hook_response` (they carry the event name, an output and an exit code, not the command); D = `debug.log` lines `Hooks: <Event> [<command>] ... finished with status N` (they name the module).

| Registration (hooks/hooks.json) | Fired | S | D | Evidence (shortened) |
|---|---|---|---|---|
| SessionStart `ai_mem.hook` | yes | yes | yes | S `SessionStart:startup` response with `additionalContext "[ai-mem] Area: ..."`; D `finished with status 0 (199ms)` (D shows a second SessionStart line shortly before the SubagentStop lines) |
| SubagentStop `retro_check` | yes | yes (event only) | yes | S two `SubagentStop` start/response pairs, exit 0, empty output; D `SubagentStop [... ai_mem.hooks.retro_check] finished with status 0 (134ms)` |
| SubagentStop `librarian_status` | yes | yes (event only) | yes | as above; D `SubagentStop [... ai_mem.hooks.librarian_status] finished with status 0 (134ms)` |
| UserPromptExpansion `focus_gate` | not exercised | no | no | needs a `/fabrica:reflect` slash expansion; none in this run |
| PreToolUse Write\|Edit `focus_gate` | yes | yes | yes | S `PreToolUse:Edit` response `permissionDecision: deny`, "A focus change goes through /fabrica:reflect: run it first ..."; the tool result carries the same text; D `PreToolUse:Edit [... focus_gate] finished with status 0` after `Parsed initial response ... "permissionDecision":"deny"`. `PreToolUse:Write` on probe.txt fired and allowed (exit 0, no output) |
| PostToolUse Write\|Edit `lint_after_write` | yes | yes | yes | S `PostToolUse:Write` pair exit 0; D `PostToolUse:Write [... lint_after_write] finished with status 0 (115ms)` |
| PostToolUse Skill `focus_gate` | not exercised | no | no | needs a Skill tool call (`/fabrica:reflect`); none in this run |
| Stop `reflect_reminder` | yes | yes | yes | S `Stop` response with `systemMessage "ai-mem: this session changed files. At the next boundary run /reflect ..."`; D `Stop [... reflect_reminder] finished with status 0` |
| Stop `focus_gate` | yes | yes (event only) | yes | S the empty-output `Stop` pair, exit 0 (attributed by the order in D); D `Stop [... focus_gate] finished with status 0` |

Observations:

- `--include-hook-events` does show SubagentStop under `--plugin-dir`: the earlier "not seen" reading of the three smoke runs is refuted for this setup (those runs probably lacked the flag). The learning above is a candidate for an update.
- The stream names the event but not the command. With two hooks on one event (SubagentStop, Stop) the stream alone says "two fired"; which one is told by the output text (the Stop reminder) or by `debug.log`.
- `debug.log` with `--debug=hooks` names every command and its status; it is the authoritative channel for "did this module run".
- Neither channel separates "ran and decided to do nothing" from "ran and failed silently" (hooks never write stderr and exit 0 either way): a hook that fires with empty output looks the same as one whose error was swallowed. Firing is attested; correct effect is not.
- retro_check and librarian_status fired, but their effect on the subagent (a block, a status line) is not visible here: no block occurred. Whether the block path works is a separate probe.
- The focus gate denied the Edit in a session without a prior `/fabrica:reflect`; behaviour after a reflect (see [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](../../records/handoff/learnings/learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md)) is not tested.
- One run, one model: attested, not a rate.

trace log needed: no. Every pruning-scope hook (retro_check, librarian_status, focus_gate) is attested as firing by `--debug=hooks` and, at event level, by `--include-hook-events`; the two registrations not exercised (UserPromptExpansion, PostToolUse Skill) need a `/fabrica:reflect` and are outside what this probe set out to show.
