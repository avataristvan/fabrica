# Harness: Claude Code

What the skills and agents of this plugin mean in Claude Code. They are written with these names, so nothing needs translating here. This file is the counterpart of the other harness files: a new harness gets a file with the same rows.

| The texts say | In Claude Code |
|---|---|
| read a file | `Read` |
| search the files | `Grep`, `Glob` |
| write or edit a file | `Write`, `Edit` |
| run a command | `Bash` |
| the plugin folder | `${CLAUDE_PLUGIN_ROOT}`, expanded in skill and agent texts, not in `Bash` |
| `mem`, `mem-dream` | on the `PATH` through the plugin's `bin/` |
| call an agent | `Agent(subagent_type="fabrica:<name>", ...)` |
| wait for an agent | its report arrives in the calling session |
| return a report | the agent's last message |
| fast model | `haiku` (librarian) |
| middle model | `sonnet` (archivist, anchor-lint) |
| instruction files | `CLAUDE.md`, `~/.claude/` |
| hooks | `hooks/hooks.json`, all events ([hooks](../../docs/reference/hooks.md)) |

The model of an agent stands in its own file as `claude-model:` and is copied to `claude-agents/` by `scripts/sync_claude_agents.py`.
