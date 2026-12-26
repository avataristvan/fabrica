type: pattern
topic: recall
perspective: agent
created: 1790409909.376447
cue: I am adding memory for a role to consult, or tuning retrieval ranking, and wonder what will make the agent actually look.
---

Rule: What gets an agent to access memory is a trigger: an ID pointer or situation cue in the context, or a fixed call point in the prompt of the role that needs it (e.g. 'before reviewing, read the user records', '/chunk-plan asks the librarian'). Not better storage or better ranking (cosine, hybrid, confidence weighting), and not a trigger that names a category the agent must first recognise ([learning_trigger_must_name_observable_moment_2026_10_10](../learnings/learning_trigger_must_name_observable_moment_2026_10_10.md)).
When: Before time is invested in retrieval improvement (similarity formula, hybrid search, confidence-weighted ranking) instead of in trigger mechanisms; and when adding memory, the librarian or user records that an agent role should consult: name the trigger in the role's prompt.
Why: [eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md) found 0 mem_query calls in all 7 gap cases; the 3 solved cases ran exclusively via mem_get on an entry ID named in CLAUDE.md, not via similarity search (cosine hit@1 only 3/7 in the replay, and a score threshold does not separate correct from noise — correct hit at 0.20, nonsense query at 0.26). [eval_experience_index_ab_2026_09_21](../../evaluation/learnings/eval_experience_index_ab_2026_09_21.md) confirms the direction: with a SessionStart cue block, 3/3 previously unsolved cases (g2, g5, g6) went directly to the gold entry, versus 1/3 in the baseline without an index. [domain_direction_judgment_over_scores_2026_09_20](domain_direction_judgment_over_scores_2026_09_20.md) draws the architectural consequence: judgment (boost/cue/supersede) instead of a mechanical score as a protection or maturity signal, because the real bottleneck is the trigger, not the ranking of the candidates. Pushed content brought noise instead; the working pattern is pull with a fixed trigger (the reviewer template in dev-team.md and the librarian section in the workspace CLAUDE.md). The seniority run found it again: with all records in the repo they were read in only 11 of 24 runs ([eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](../../evaluation/learnings/eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md)).
Limits of the evidence: n=1 per cell, one model, self-report of the tool calls instead of instrumentation, cues were written by the same agent that knew the test questions — this is a statement of direction, not a reliable rate.

Status 2026-10-04: The cue index recommended here was retired for its context cost. The surviving trigger forms are id/records pointers in context and fixed call points in role prompts (reviewer template, the /chunk-plan librarian call). Merged 2026-11-09 from [pattern_retrieval_needs_fixed_trigger_in_role_prompt](pattern_retrieval_needs_fixed_trigger_in_role_prompt.md) (superseded).

## Edges

- related: [eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md)
- related: [eval_experience_index_ab_2026_09_21](../../evaluation/learnings/eval_experience_index_ab_2026_09_21.md)
- related: [domain_direction_judgment_over_scores_2026_09_20](domain_direction_judgment_over_scores_2026_09_20.md)
- derived_from: [eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md)
- derived_from: [eval_experience_index_ab_2026_09_21](../../evaluation/learnings/eval_experience_index_ab_2026_09_21.md)
- supersedes: [pattern_retrieval_needs_fixed_trigger_in_role_prompt](pattern_retrieval_needs_fixed_trigger_in_role_prompt.md)
- related: [eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](../../evaluation/learnings/eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md)
- related: [pattern_look_up_records_when_task_feels_trivial_2026_10_18](pattern_look_up_records_when_task_feels_trivial_2026_10_18.md)
- related: [learning_field_fixed_call_point_recalled_free_rule_skipped_2026_12_02](../learnings/learning_field_fixed_call_point_recalled_free_rule_skipped_2026_12_02.md)
- related: [learning_agents_came_across_decisions_by_telling_file_names_2026_12_23](../learnings/learning_agents_came_across_decisions_by_telling_file_names_2026_12_23.md)
- related: [learning_no_outside_memory_approach_shown_better_than_fabrica_none_tested_against_it_2026_12_26](../../identity/learnings/learning_no_outside_memory_approach_shown_better_than_fabrica_none_tested_against_it_2026_12_26.md)
- related: [pattern_lightweight_as_feature](../../identity/decisions/pattern_lightweight_as_feature.md)
