type: domain
topic: architecture
perspective: user
created: 1795882559.22422
cue: You are about to add, keep or remove a hook, or doubt whether a reminding hook needs evidence that agents skipped the step.
---

Decision: Hooks are an automatic reminder, a no-brainer. Reminding and hinting hooks (SessionStart pointers, reflect_reminder, lint_after_write as a hint) are not questioned. Only hooks that block or deny (retro_check, librarian_status, focus_gate) must justify the intervention by an observed failure; otherwise a reminder is enough. For other LLMs the reminder is a line in their instruction file; the hook is its automatic Claude Code form.
Why: Reminders rest on the measured pull gap: agents do not read records on their own (0 mem_query calls in all 7 gap cases; records read in only 11 of 24 runs). So a reminder needs no proof of a skip, a block does. This rejects the agent's earlier proposal "a hook stays only where a skip was observed" (never a record) and reconciles the convention-enforcement pattern: enforcement by reminder, not by blocking. The 2026-10-10 decision already said "check or remind, never inject"; the push hooks were removed for cost, the reminders kept.
Scope: All plugin hooks (docs/reference/hooks.md). Evidence: user decision 2026-11-28.

## Edges

- confirms: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [pattern_convention_enforcement_gap](../../general/decisions/pattern_convention_enforcement_gap.md)
- related: [pattern_injection_caps_not_dumps](pattern_injection_caps_not_dumps.md)
- related: [eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md)
- related: [eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](../../evaluation/learnings/eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md)
- related: [domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15](../../plugin/decisions/domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15.md)
- related: [learning_hook_effect_never_measured_retro_fields_missing_2026_11_28](../learnings/learning_hook_effect_never_measured_retro_fields_missing_2026_11_28.md)
- related: [domain_retro_check_reminds_instead_of_blocking_2026_11_28](../../plugin/decisions/domain_retro_check_reminds_instead_of_blocking_2026_11_28.md)
- related: [domain_focus_gate_reminds_instead_of_denying_2026_11_28](../../plugin/decisions/domain_focus_gate_reminds_instead_of_denying_2026_11_28.md)
- related: [learning_only_x_blocks_claims_must_name_the_event_2026_11_28](../../plugin/learnings/learning_only_x_blocks_claims_must_name_the_event_2026_11_28.md)
- related: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../../plugin/learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
