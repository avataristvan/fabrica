type: domain
topic: recall
perspective: agent
created: 1795791443.197253
cue: I am changing the SubagentStop librarian_status hook or adding a hook that checks a subagent answer.
---

Decision: The SubagentStop hook ai_mem.hooks.librarian_status blocks once when the `Areas read:` line is missing (stop_hook_active guard). A line still missing after the retry gets a user-visible systemMessage, never a second block. It writes no state, acts only for agent_type fabrica:librarian, and counts a non-string message of the checked agent as a missing line, not as silence. Since 2026-11-27 (user) there is no degraded status to check; `not read:` is handled by the caller's reaction rule.
Why: A missing line may be a one-off lapse, so one retry is worth it; blocking again would only loop. Retrying cannot fix an unreadable file, which is why that case was never a block.
Scope: ai_mem/hooks/librarian_status.py.
Evidence: ai_mem/hooks/librarian_status.py; docs/reference/hooks.md; merge 7892b3f; format change in merge 0a09147.

## Edges

- related: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- related: [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md)
- related: [pattern_hook_stdin_is_untrusted_2026_10_11](../../development/decisions/pattern_hook_stdin_is_untrusted_2026_10_11.md)
- related: [domain_retro_default_roles_only_plugin_shipped_agents_2026_10_12](../../handoff/decisions/domain_retro_default_roles_only_plugin_shipped_agents_2026_10_12.md)
- related: [domain_lint_after_write_treats_migration_findings_as_a_hint_2026_11_15](../../upkeep/decisions/domain_lint_after_write_treats_migration_findings_as_a_hint_2026_11_15.md)
- derived_from: [learning_subagentstop_system_message_reaches_user_only_parent_needs_posttooluse_2026_11_27](../../handoff/learnings/learning_subagentstop_system_message_reaches_user_only_parent_needs_posttooluse_2026_11_27.md)
- related: [learning_only_x_blocks_claims_must_name_the_event_2026_11_28](../../handoff/learnings/learning_only_x_blocks_claims_must_name_the_event_2026_11_28.md)
