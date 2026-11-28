type: domain
topic: plugin
perspective: user
created: 1795885542.076722
cue: You touch retro_check, or wonder why a subagent with a missing [retro] field is no longer blocked.
---

Decision: retro_check changes from a block to a reminder: it keeps firing and logging (so mem doctor's Effect section keeps counting), but no longer stops a subagent with a missing [retro] field. `learned: nothing` stays a valid answer; a missing field is an omission that gets a reminder. Carried out in 13b8492.
Why: No recorded skip motivated the block; the recorded failures hit the hook itself. Anchor-lint's 36 stops show retro fields missing 100 % despite the block. Per [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md), a block needs an observed failure, a reminder does not.
Scope: retro_check (docs/reference/hooks.md). Supersedes the "must block" of [pattern_retro_learned_nothing_is_valid_2026_10_11](pattern_retro_learned_nothing_is_valid_2026_10_11.md) and the blocking part of [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md); the rest of that record (hooks only check or remind) holds.
Evidence: user decision at the Gate, 2026-11-28; bacc4f3:docs/plans/pruning-pass/brief.md; [learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28](../../architecture/learnings/learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28.md).

## Edges

- supersedes: [pattern_retro_learned_nothing_is_valid_2026_10_11](pattern_retro_learned_nothing_is_valid_2026_10_11.md)
- derived_from: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- derived_from: [learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28](../../architecture/learnings/learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28.md)
- derived_from: [learning_hook_effect_never_measured_retro_fields_missing_2026_11_28](../../architecture/learnings/learning_hook_effect_never_measured_retro_fields_missing_2026_11_28.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [domain_retro_check_reminder_is_user_visible_system_message_2026_11_28](domain_retro_check_reminder_is_user_visible_system_message_2026_11_28.md)
