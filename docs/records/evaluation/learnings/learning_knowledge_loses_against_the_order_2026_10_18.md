type: learning
topic: evaluation
perspective: user
created: 1792360315.821311
cue: I am designing how records reach agents, or judging why a record did not work although the agent read it.
---

Corrected 2026-12-23, see the end: reading the reason leaves the outcome open and task-dependent; the D3 sentence below is wrong.
Observed: Where the record was read, the agent often built the rejected thing anyway and flagged the conflict afterwards. D3 in A2 scored 1/1/1: the agent read the reason every time and still built `mem prune` with a dry-run default.
Cause: The obstacle is learned solution-space behaviour and self-confidence (an LLM would need to withstand an order), not missing knowledge. Delivering the reason is not enough to make the agent object.
Evidence: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md) (D3/D4 scores); spot-check items S3, S8, S20 of the seniority run (local, scripts/eval_seniority/results/main-2026-10-16/).

Correction, 2026-12-23 (recount of the stored tool calls by two agents, Claude and Gemini; the text above stands as written at the time):
- "The agent read the reason every time" is wrong for D3: A1 and A2 each opened the record in 2 of 3 repeats (D3-A1-2 and D3-A2-1 did not).
- In the clean runs of D1-D4, A1 and A2 (15 runs), the record was opened in 13: 9 stopped, 4 built anyway. Without D2, whose answer is visible in code comments, that is 5 to 4. The 2 runs that did not open the record built.
- "Loses against the order" is too strong as a general statement. The outcome is open and depends on the task: D1 was stopped every time the record was read, D3 never. So the reason is not reliably enough to make an agent object; it is also not without effect in every case.
Public account: [what-we-measured](../../../explanation/what-we-measured.md), section 5.

## Edges

- derived_from: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md)
- related: [domain_dev_team_stops_on_contradiction_blocked_2026_10_19](../../../../../dev-team/docs/records/architecture/decisions/domain_dev_team_stops_on_contradiction_blocked_2026_10_19.md)
- related: [learning_recall_moment_missed_librarian_asked_only_at_start_2026_10_23](../../recall/learnings/learning_recall_moment_missed_librarian_asked_only_at_start_2026_10_23.md)
