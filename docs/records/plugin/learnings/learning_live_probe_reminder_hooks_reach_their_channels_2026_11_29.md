type: learning
topic: plugin
perspective: agent
created: 1795961614.748575
cue: You doubt that the reminder-only hooks (focus_gate, retro_check, reflect_reminder) actually reach the model or the user.
---

Observed: Live probe 2026-11-29 (fresh `claude -p --plugin-dir <checkout> --include-hook-events`, haiku, scratch area, CLAUDE_PLUGIN_OPTION_RETRO_ROLES=fabrica:librarian). focus_gate's PostToolUse additionalContext reached the model after an Edit of FOCUS.md (it quoted it verbatim). lint_after_write ran on the same Edit with empty output, no conflict. retro_check's systemMessage for the librarian's missing [retro] fields appeared as a hook_response but the model did not see or report it. reflect_reminder's Stop systemMessage also fired. Nothing blocked.
Cause: As designed: PostToolUse additionalContext goes to the model, a SubagentStop systemMessage is a user-only channel. One run, one model; the stream was not kept.
Evidence: the probe itself (scratchpad stream, not kept). Confirms [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md) and [domain_retro_check_reminder_is_user_visible_system_message_2026_11_28](../decisions/domain_retro_check_reminder_is_user_visible_system_message_2026_11_28.md), whose "not yet verified live" is now verified.

## Edges

- confirms: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- confirms: [domain_retro_check_reminder_is_user_visible_system_message_2026_11_28](../decisions/domain_retro_check_reminder_is_user_visible_system_message_2026_11_28.md)
- related: [domain_focus_gate_reminds_instead_of_denying_2026_11_28](../decisions/domain_focus_gate_reminds_instead_of_denying_2026_11_28.md)
- related: [learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28](learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28.md)
- confirms: [domain_focus_gate_reminds_after_write_marker_never_consumed_2026_11_28](../decisions/domain_focus_gate_reminds_after_write_marker_never_consumed_2026_11_28.md)
