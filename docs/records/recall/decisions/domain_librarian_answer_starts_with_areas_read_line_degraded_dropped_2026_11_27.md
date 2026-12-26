type: domain
topic: recall
perspective: user
created: 1795817310.496216
cue: I am changing the librarian answer format, code that parses its first line, or I want to bring back a degraded status.
---

Decision: The librarian's answer starts with `Areas read: <absolute area paths | none>`, then `Answer:` / `Relied on:`. `degraded` and `Status: complete/degraded` are dropped. Unreadable or out-of-scope material is named inside Answer: as `not read: <what> (<why>)`. What survives: the hook ai_mem.hooks.librarian_status blocks once on a missing line (then a systemMessage); the one-home reaction rule in handoff-protocol section 1 ("Reacting to the areas line"): areas do not include the asked area, line missing, or `not read:` about something the question depends on -> re-ask once if transient, then ask the user; and invalid eval runs (not rerun, listed with reason, majority over valid runs). New eval invalid criterion: a Read/Grep/Glob entry in the result event's permission_denials, or a missing or `none` areas line.
Why: The real everyday failure (a session in another project: wrong area) is visible in the areas list. Unreadable in-scope files occurred practically only in `claude -p` evals, and the SubagentStop notice for degraded was never observed under --plugin-dir. Decided by the user, 2026-11-27.
Scope: agents/librarian.md, skills/handoff-protocol/SKILL.md, ai_mem/hooks/librarian_status.py, scripts/eval_setup/run.py. Replaces the Status-line format and the degraded scope rule.
Evidence: merge 0a09147 (chunk 5); agents/librarian.md; skills/handoff-protocol/SKILL.md; scripts/eval_setup/run.py.

## Edges

- supersedes: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- supersedes: [domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27](domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27.md)
- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
- related: [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md)
- related: [domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../../evaluation/decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md)
- related: [learning_status_line_regex_quadratic_on_hostile_line_cap_and_reject_2026_11_27](../learnings/learning_status_line_regex_quadratic_on_hostile_line_cap_and_reject_2026_11_27.md)
- related: [learning_setup_eval_librarian_extractor_counts_only_agent_results_and_guards_message_shape_2026_11_27](../../evaluation/learnings/learning_setup_eval_librarian_extractor_counts_only_agent_results_and_guards_message_shape_2026_11_27.md)
- related: [learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27](../../identity/learnings/learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27.md)
- related: [learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27](../../../../../../docs/records/general/learnings/learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27.md)
- related: [domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28](../../distribution/decisions/domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28.md)
- related: [domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28](domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28.md)
