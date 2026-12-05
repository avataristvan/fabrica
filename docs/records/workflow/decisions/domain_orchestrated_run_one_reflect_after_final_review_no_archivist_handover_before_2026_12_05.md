type: domain
topic: workflow
perspective: user
created: 1796501711.983117
cue: You orchestrate a multi-chunk run and consider handing record candidates to the archivist or running reflect before the run ends.
---

Decision: An orchestrated run is closed like this: record candidates are collected per chunk in the plan, there is no archivist hand-over per chunk or per batch of chunks, and one /fabrica:reflect runs after the final review (or at a session or context boundary in mid-run that the session will not continue past). Rejected: the optional direct archivist call after a batch of chunks, removed from handoff protocol §4. Reading each coder's [retro] between chunks, as the superseded rule says, is not what this decision changes.
Why: The archivist integrates better over the whole run. A later review can refute a chunk's decision. Records written mid-run leave docs/records uncommitted, which collides with the next chunk's clean-checkout check.
Scope: Every orchestrator running a multi-chunk undertaking. Before the plan is deleted, each chunk's decision is checked to be a record, so conclusions do not live only in the plan.
Evidence: skills/handoff-protocol/SKILL.md §4.

## Edges

- related: [learning_mem_review_lists_only_committed_records_not_what_reflect_just_wrote_2026_12_05](../learnings/learning_mem_review_lists_only_committed_records_not_what_reflect_just_wrote_2026_12_05.md)
- supersedes: [pattern_reflect_between_chunks](../../general/decisions/pattern_reflect_between_chunks.md)
- related: [learning_plan_chunk_conclusions_not_records_until_plan_closes_2026_11_15](../learnings/learning_plan_chunk_conclusions_not_records_until_plan_closes_2026_11_15.md)
- related: [domain_reflect_runs_by_itself_user_reviews_records_at_push_2026_11_15](domain_reflect_runs_by_itself_user_reviews_records_at_push_2026_11_15.md)
- related: [learning_large_chunk_plan_held_over_one_weekend_2026_10_12](../../../../../docs/records/workflow/learnings/learning_large_chunk_plan_held_over_one_weekend_2026_10_12.md)
