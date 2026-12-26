type: learning
topic: handoff
perspective: the-coder
created: 1795885531.973461
cue: You argue that a blocking hook is justified by an "observed failure", or draft a plan that cites one.
---

Observed: In the pruning-pass inventory every recorded failure for retro_check and focus_gate is a failure of the hook itself (e.g. the focus gate denying after a reflect); none is a skip the hook prevented. The briefing's claim "no observed failure is recorded for the archivist" was wrong: two failures of the archivist agent are recorded.
Cause: "Observed failure" mixes two kinds: failures that motivated a mechanism and failures that hit it. The two archivist failures are the first kind (motivation for a mechanism), the retro_check and focus_gate ones the second. Inferred from the inventory by the coder.
Evidence: bacc4f3:docs/plans/pruning-pass/brief.md; [learning_archivist_closed_source_after_partial_read_2026_11_08](../../integration/learnings/learning_archivist_closed_source_after_partial_read_2026_11_08.md); [learning_archivist_searched_only_home_area_in_step_3_2026_11_23](../../integration/learnings/learning_archivist_searched_only_home_area_in_step_3_2026_11_23.md); [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md). Plans should state which kind (BACKLOG: plan template).

## Edges

- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- related: [learning_hook_effect_never_measured_retro_fields_missing_2026_11_28](learning_hook_effect_never_measured_retro_fields_missing_2026_11_28.md)
