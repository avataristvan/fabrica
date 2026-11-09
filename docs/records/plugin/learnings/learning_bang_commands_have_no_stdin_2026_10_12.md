type: learning
topic: plugin
perspective: agent
created: 1791821371.170303
cue: I am asking the user to run an interactive script via a ! command in Claude Code
---

Observed: `!` commands in Claude Code get no stdin, so `input()` raises EOFError (seen when install.py, now removed, was run via `!` during the plugin packaging).
Cause: No tty or stdin is attached to `!` commands.
Evidence: install.py run via `!`. Workaround: pipe the answers (`echo y |`) or give the script a `--yes` flag; better, ship no interactive step.

## Edges

- related: [pattern_sync_commands_only_from_main_checkout_2026_10_11](../../workflow/decisions/pattern_sync_commands_only_from_main_checkout_2026_10_11.md)
