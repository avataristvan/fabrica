type: learning
topic: evaluation
perspective: reviewer
created: 1795885522.118538
cue: You test whether a fabrica hook fires in a claude -p --plugin-dir run, or a stream-json run shows no hook events.
---

Observed: With `--include-hook-events` and `--debug=hooks`, claude -p --plugin-dir shows SubagentStop (retro_check, librarian_status), PreToolUse focus_gate (a deny), PostToolUse lint_after_write and both Stop hooks (reflect_reminder, focus_gate). The stream names the event, not the command; debug.log names the module and exit status and is the authoritative channel. Neither channel separates "ran and did nothing" from "ran and failed silently" (hooks never write stderr and exit 0 either way). Not exercised: UserPromptExpansion and PostToolUse Skill focus_gate (need a /fabrica:reflect). One run, one model, haiku.
Cause: The earlier "no SubagentStop event" reading came from smoke runs that most likely lacked `--include-hook-events` (inferred, not rerun).
Evidence: [hook-firing-visibility](../../../experiments/hook-firing-visibility/README.md) (firing is attested, effect is not); corrects [learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27](learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27.md).

## Edges

- fixes: [learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27](learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27.md)
- related: [pattern_claude_p_prompt_on_stdin_when_allowedtools_is_variadic_2026_11_28](../decisions/pattern_claude_p_prompt_on_stdin_when_allowedtools_is_variadic_2026_11_28.md)
- related: [learning_hook_effect_never_measured_retro_fields_missing_2026_11_28](../../handoff/learnings/learning_hook_effect_never_measured_retro_fields_missing_2026_11_28.md)
- related: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../../handoff/learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
- related: [pattern_probe_hook_changes_with_fresh_claude_p_process_2026_11_29](../../development/decisions/pattern_probe_hook_changes_with_fresh_claude_p_process_2026_11_29.md)
