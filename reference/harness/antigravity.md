# Harness: Antigravity

The skills and agents of this plugin use Claude Code's names. In Antigravity read them as follows.

| The texts say | In Antigravity |
|---|---|
| read a file (`Read`) | `read_file` |
| search the files (`Grep`, `Glob`) | read-only `grep` and `find` through `run_command` |
| write or edit a file (`Write`, `Edit`) | `write_file`, `edit_file` |
| run a command (`Bash`) | `run_command` |
| the plugin folder (`${CLAUDE_PLUGIN_ROOT}`) | not expanded. It is the folder above the `skills/` paths in your system prompt, by default `~/.gemini/config/plugins/fabrica` |
| `mem`, `mem-dream` | on the `PATH` through the plugin's `bin/`, which comes last there: another installed `mem` wins, unless you link this one into `~/.local/bin` ([README](../../README.md#try-it)). Fallback: `<plugin folder>/bin/mem`, `<plugin folder>/bin/mem-dream` |
| call an agent (`Agent(subagent_type="fabrica:<name>", ...)`) | `invoke_subagent` with the agent `<name>`. Leave out `model="haiku"` or `model="sonnet"`: the agent's own file sets the tier |
| wait for an agent | it runs in the background and reports with a message after your turn. Say in one line what waits on it and end the turn |
| return a report | an agent sends its whole report to the caller with `send_message` |
| fast model | `flash` (librarian) |
| middle model | `flash` (archivist, anchor-lint); `pro` if its judgement proves too weak |
| instruction files (`CLAUDE.md`, `~/.claude/`) | `AGENTS.md` or `GEMINI.md`, `~/.gemini/` |
| hooks | `hooks.json` at the plugin root; no event for the end of a subagent ([hooks](../../docs/reference/hooks.md#antigravity)) |

**Limits for agents.** `run_command` replaces only the tools an agent has in Claude Code. The librarian and anchor-lint use it for nothing but read-only `grep` and `find`; the archivist also for the `mem` and `mem-dream` commands its text names.

`mem-dream` calls the `claude` CLI unless `AI_MEM_DREAM_COMMAND` names another one ([reference](../../docs/reference/cli.md#mem-dream)).
