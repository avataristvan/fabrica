type: domain
topic: handoff
perspective: user
created: 1794774087.107025
cue: You are starting larger multi-chunk work, or deciding where plan progress lives.
---

Decision: Plans are files: docs/plans/<slug>/brief.md (what, why, the user's decisions) and chunks.md (how, status per chunk; chunk-plan). The orchestrator reads the file and spawns coders with the main-checkout path; progress lives only in chunks.md, FOCUS.md points to the plan. When done, conclusions become records and the folder is deleted. Small work needs no plan.
Why: State in a file survives sessions and keeps the handoff free of progress notes.
Scope: Multi-chunk work. A plan is never a source.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P5b).

## Edges

- derived_from: [domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15](../../upkeep/decisions/domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15.md)
- related: [domain_handoffs_and_plans_are_never_sources_2026_11_15](../../record-model/decisions/domain_handoffs_and_plans_are_never_sources_2026_11_15.md)
- related: [learning_agent_worktree_isolation_branches_from_remote_default_not_head_2026_11_05](../../development/learnings/learning_agent_worktree_isolation_branches_from_remote_default_not_head_2026_11_05.md)
- related: [learning_plan_chunk_conclusions_not_records_until_plan_closes_2026_11_15](../learnings/learning_plan_chunk_conclusions_not_records_until_plan_closes_2026_11_15.md)
