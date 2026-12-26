type: learning
topic: handoff
perspective: planner
created: 1795791459.284058
cue: I want a hook to tell the main session something about a subagent result.
---

Observed: Per the Claude Code hooks docs (checked 2026-11-27), SubagentStop `additionalContext` reaches the subagent and `systemMessage` only the user. The documented route into the parent model is a PostToolUse hook on the Agent tool.
Cause: Documentation reading only; not tested in a live session.
Evidence: Claude Code hooks documentation, read 2026-11-27; shaped the design of librarian_status (merge 7892b3f).

## Edges

- related: [domain_retro_check_reminder_is_user_visible_system_message_2026_11_28](../decisions/domain_retro_check_reminder_is_user_visible_system_message_2026_11_28.md)
