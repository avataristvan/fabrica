type: learning
topic: evaluation
perspective: agent
created: 1792360316.043297
cue: I assume that having all records in the repo means the agent will read them.
---

Observed: With all records in the repo (arm A2), the agent read docs/records/ in only 11 of 24 runs. Available is not used.
Cause: Same as the pull gap of 2026-09-20: no trigger makes the agent look when code or docs offer a plausible substitute answer.
Evidence: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md) (tool trace); [eval_pull_gap_test_2026_09_20](eval_pull_gap_test_2026_09_20.md).

Correction, 2026-12-23 (recount of the stored tool calls by two agents, Claude and Gemini; the text above stands as written at the time):
- The 11 of 24 breaks down into 11 of 12 on D1-D4 (reason in a decision), 0 of 6 on D5 and D6 (reason in a learning) and 0 of 6 on the controls, for which no record exists.
- The counter counts any tool call that mentions docs/records, so "touched" is more exact than "read".
- In the clean runs the agents mostly came across the decision by its file name, in a file listing or a keyword search, rather than looking for past reasons. D3-A2-1 listed the first 80 files; the record was number 94.
- D5 runs limited their searches to `*.py`; D6 went straight to the document. D5 and D6 also looked like routine tasks, so the kind of record and the kind of task cannot be told apart.
Public account: [what-we-measured](../../../explanation/what-we-measured.md), section 2.

## Edges

- derived_from: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md)
- confirms: [eval_pull_gap_test_2026_09_20](eval_pull_gap_test_2026_09_20.md)
- related: [learning_whole_record_not_better_than_decisions_alone_2026_10_24](learning_whole_record_not_better_than_decisions_alone_2026_10_24.md)
- confirms: [pattern_triggers_beat_storage_and_ranking](../../recall/decisions/pattern_triggers_beat_storage_and_ranking.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../handoff/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- related: [learning_agents_came_across_decisions_by_telling_file_names_2026_12_23](../../recall/learnings/learning_agents_came_across_decisions_by_telling_file_names_2026_12_23.md)
