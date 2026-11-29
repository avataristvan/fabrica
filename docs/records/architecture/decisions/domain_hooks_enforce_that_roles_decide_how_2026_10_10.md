type: domain
topic: architecture
perspective: user
created: 1791630404.488933
---

Decision: Hooks enforce THAT a ritual happens. Roles decide HOW. Planned hooks: SubagentStop checks that a [retro] block carries records_consulted and record_candidates. `mem lint` runs when records changed. At session end, a reminder to run /reflect when work was done. These hooks never inject record content. They only check or remind.
Why: ai-mem's main operational risk is convention fragility: orchestrator-only writes, [retro] blocks and mem_dream are kept by convention, not code ([anti_pattern_convention_fragility_ai_mem_2026_10_04](../../general/learnings/anti_pattern_convention_fragility_ai_mem_2026_10_04.md) in collection `workspace`, from [dev_stack_assessment_2026_05](../../../../../../docs/sources/dev_stack_assessment_2026_05.md)). The plugin direction (archivist, handoffs, /reflect, handoff protocol) adds more convention. Judgment cannot be code-enforced, but call points can. This is not the retired push hooks: those injected content regardless of the situation, these enforce a ritual. Organisations keep the ADR ritual alive the same way, with PR templates and CI checks rather than good intentions.
Scope: plugin hooks/, the [retro] contract, `mem lint`; see docs/reference/hooks.md for the shipped hooks. Measure whether the hooks raise the rate of non-'none' records_consulted and record_candidates.
Note 2026-11-28: the blocking part for retro_check is superseded by [domain_retro_check_reminds_instead_of_blocking_2026_11_28](../../plugin/decisions/domain_retro_check_reminds_instead_of_blocking_2026_11_28.md) (user, at the Gate): retro_check reminds, it no longer blocks. "Only check or remind, never inject" holds.

## Edges

- related: [domain_archivist_who_what_how_2026_10_10](domain_archivist_who_what_how_2026_10_10.md)
- related: [domain_reflect_yields_handoff_and_record_candidates_2026_10_10](domain_reflect_yields_handoff_and_record_candidates_2026_10_10.md)
- derived_from: [learning_organizational_not_personal_memory_2026_10_10](../learnings/learning_organizational_not_personal_memory_2026_10_10.md)
- related: [pattern_retro_learned_nothing_is_valid_2026_10_11](../../plugin/decisions/pattern_retro_learned_nothing_is_valid_2026_10_11.md)
- related: [pattern_hook_stdin_is_untrusted_2026_10_11](../../plugin/decisions/pattern_hook_stdin_is_untrusted_2026_10_11.md)
- related: [pattern_lint_hook_reports_codes_only_2026_10_11](../../plugin/decisions/pattern_lint_hook_reports_codes_only_2026_10_11.md)
- related: [learning_subagentstop_fires_for_nested_subagents_2026_10_11](../../plugin/learnings/learning_subagentstop_fires_for_nested_subagents_2026_10_11.md)
- related: [pattern_uninstall_matches_hooks_by_module_marker_2026_10_11](../../plugin/decisions/pattern_uninstall_matches_hooks_by_module_marker_2026_10_11.md)
- related: [pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18](pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md)
- related: [domain_coder_tests_run_by_subagentstop_hook_2026_10_19](../../../../../dev-team/docs/records/architecture/decisions/domain_coder_tests_run_by_subagentstop_hook_2026_10_19.md)
- derived_from: [pattern_convention_enforcement_gap](../../general/decisions/pattern_convention_enforcement_gap.md)
- related: [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](../../plugin/decisions/domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- related: [learning_hook_effect_never_measured_retro_fields_missing_2026_11_28](../learnings/learning_hook_effect_never_measured_retro_fields_missing_2026_11_28.md)
- related: [domain_retro_check_reminds_instead_of_blocking_2026_11_28](../../plugin/decisions/domain_retro_check_reminds_instead_of_blocking_2026_11_28.md)
