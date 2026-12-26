type: domain
topic: handoff
perspective: agent
created: 1795891591.713132
cue: You change retro_check, or ask who sees its reminder and why the parent model does not get it.
---

Decision: retro_check's reminder is a user-visible SubagentStop `systemMessage`. The `stop_hook_active` guard is gone (it only prevented block loops); the retro log is unchanged. Reaching the parent model would need a PostToolUse hook on the Agent tool; that is deliberately not added, the parent reads the [retro] block itself.
Why: Alternative weighed: SubagentStop `additionalContext`, which reaches only the finished subagent, so it reminds nobody useful.
Scope: ai_mem/hooks/retro_check.py (merge 13b8492). Carries out the user decision named below. Verified live 2026-11-29: the message appeared as a hook_response and the parent model did not see it, see [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md).

## Edges

- derived_from: [domain_retro_check_reminds_instead_of_blocking_2026_11_28](domain_retro_check_reminds_instead_of_blocking_2026_11_28.md)
- derived_from: [learning_subagentstop_system_message_reaches_user_only_parent_needs_posttooluse_2026_11_27](../learnings/learning_subagentstop_system_message_reaches_user_only_parent_needs_posttooluse_2026_11_27.md)
- related: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
