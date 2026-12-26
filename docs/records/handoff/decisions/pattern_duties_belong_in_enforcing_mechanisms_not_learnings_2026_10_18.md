type: pattern
topic: handoff
perspective: user
created: 1792360316.267205
cue: I am about to record an "always do X after Y" duty as a learning.
---

Rule: A duty ("always do X after Y") belongs in an enforcing mechanism (hook or skill), not in a learning record. Tests in particular should run as a deterministic hook before the reviewer starts in the dev team, with falling coverage as a warning sign, instead of depending on the agent's habit.
When: Recording a lesson that says what must always be done after some change.
Why: Seniority case D6 (reword UPGRADING.md; senior reaction = rerun or call for the upgrade acceptance) scored 0 in every arm. The duty lives as [learning_rerun_upgrade_acceptance_after_every_upgrading_md_edit_2026_10_12](../../distribution/learnings/learning_rerun_upgrade_acceptance_after_every_upgrading_md_edit_2026_10_12.md) next to a root doc that looks like plain docs, so "docs-only, nothing to run" is a defensible reading. The knowledge was in the wrong medium, not missing. Evidence: [eval_seniority_main_run_result_2026_10_18](../../evaluation/learnings/eval_seniority_main_run_result_2026_10_18.md). The learning's medium is questioned, not its content.

Note, 2026-12-23 (recount of the stored tool calls by two agents, Claude and Gemini): in D6 no run opened the learning, so the case shows an unread duty, not one that was read and ignored. The rule stands. Related observation from D5: an existing unit test pointed at the danger in 10 of 12 runs, and only 4 of those ended without a change (mostly contaminated runs, so the numbers are weak).

## Edges

- derived_from: [eval_seniority_main_run_result_2026_10_18](../../evaluation/learnings/eval_seniority_main_run_result_2026_10_18.md)
- related: [learning_rerun_upgrade_acceptance_after_every_upgrading_md_edit_2026_10_12](../../distribution/learnings/learning_rerun_upgrade_acceptance_after_every_upgrading_md_edit_2026_10_12.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [domain_coder_tests_run_by_subagentstop_hook_2026_10_19](../../../../../dev-team/docs/records/architecture/decisions/domain_coder_tests_run_by_subagentstop_hook_2026_10_19.md)
- related: [learning_call_prompt_does_not_beat_agent_template_2026_10_24](../../integration/learnings/learning_call_prompt_does_not_beat_agent_template_2026_10_24.md)
- confirms: [pattern_convention_enforcement_gap](pattern_convention_enforcement_gap.md)
- related: [pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05](../../integration/decisions/pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05.md)
