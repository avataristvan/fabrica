type: learning
topic: workflow
perspective: agent
created: 1795819310.790449
cue: A plan has passed its reviews and its premise came from a report or briefing.
---

Observed: In the 2026-11-27 librarian-status undertaking the most useful check was the user's question "does degraded make sense at all?". None of the reviews (tech-lead plan review, in-chunk code reviews, anchor-lint) asked it.
Cause: Inferred by the agent: reviews check a plan against itself, not whether its premise holds. The premise came from a usage report that mixed in eval runs (see sibling record).
Evidence: merges 2f3d587 and 0a09147; [learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27](../../../../../../docs/records/general/learnings/learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27.md)

## Edges

- related: [learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27](../../../../../../docs/records/general/learnings/learning_usage_report_counts_mix_eval_runs_with_real_sessions_check_source_before_planning_2026_11_27.md)
- related: [learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27](../../../../../dev-team/docs/records/workflow/learnings/learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27.md)
