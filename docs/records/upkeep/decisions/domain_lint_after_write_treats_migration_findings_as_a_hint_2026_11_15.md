type: domain
topic: upkeep
perspective: agent
created: 1794774083.039069
cue: You are changing what lint_after_write blocks, or a project cannot edit its old records after a plugin update.
---

Decision: lint_after_write treats migration findings (legacy-refs, bare-id) as a hint (exit 0 with additionalContext), not a block.
Why: The write has happened either way, so a block only adds pressure. A project whose plugin was updated must still be able to edit its old records until `mem lint --fix` runs there.
Scope: Migration findings only; other lint findings keep their behaviour. Replaces the blocking state described in the rollout learning.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P0); ai_mem/hooks/lint_after_write.py.

## Edges

- derived_from: [learning_record_format_change_needs_rollout_plan_per_area_2026_11_05](../../distribution/learnings/learning_record_format_change_needs_rollout_plan_per_area_2026_11_05.md)
- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](../../recall/decisions/domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
