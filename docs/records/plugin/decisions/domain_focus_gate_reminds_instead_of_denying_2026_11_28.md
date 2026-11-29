type: domain
topic: plugin
perspective: user
created: 1795885543.008512
cue: You are about to edit FOCUS.md, touch focus_gate, or wonder why a FOCUS.md write is no longer denied without a reflect.
---

Decision: focus_gate changes from a deny to a reminder on a Write/Edit of docs/records/FOCUS.md made without a /fabrica:reflect in the session (same session-keyed marker files). The rule "a focus change goes through /fabrica:reflect" stays as a convention; mem doctor (Not concluded) is the backstop. Carried out in 5a08509.
Why: No observed failure motivated the deny; the only recorded failure hit the gate itself (a denial after a reflect had run). A reminder needs no proof of a skip, per [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md). Carries over the reason of the replaced record: a reflect with nothing new takes a minute, an exception for small edits dilutes the rule; Bash writes were always an accepted gap.
Scope: FOCUS.md only.
Evidence: user decision at the Gate, 2026-11-28; bacc4f3:docs/plans/pruning-pass/brief.md; [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](../learnings/learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md).

## Edges

- supersedes: [domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15](domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15.md)
- derived_from: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- derived_from: [learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28](../../architecture/learnings/learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28.md)
- derived_from: [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](../learnings/learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md)
- related: [domain_retro_check_reminds_instead_of_blocking_2026_11_28](domain_retro_check_reminds_instead_of_blocking_2026_11_28.md)
- related: [domain_focus_gate_reminds_after_write_marker_never_consumed_2026_11_28](domain_focus_gate_reminds_after_write_marker_never_consumed_2026_11_28.md)
- related: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
