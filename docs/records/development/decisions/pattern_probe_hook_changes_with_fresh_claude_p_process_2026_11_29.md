type: pattern
topic: development
perspective: agent
created: 1795961615.496357
cue: You changed hook code and want to test it mid-session without restarting Claude Code.
---

Rule: Probe a hook change with a fresh `claude -p --plugin-dir <checkout>` process (add `--include-hook-events`); it loads the current hook code. Set a plugin option for the probe with `CLAUDE_PLUGIN_OPTION_<KEY>` in the environment.
When: Testing a hook change while the running session still holds the old hook code.
Why: A restart of the running session is unnecessary; the FOCUS item that said "after a Claude Code restart" was wrong on that point. The running session itself keeps its old code, so only the fresh process shows the change.

## Edges

- derived_from: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../../handoff/learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
- related: [learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28](../../evaluation/learnings/learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28.md)
