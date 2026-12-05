type: domain
topic: workflow
perspective: user
created: 1794774088.533262
cue: You are changing /fabrica:reflect questions, or deciding when the user reviews new records.
---

Decision: Reflect runs by itself (no questions unless it has a real one); next-step suggestions go to the bottom of BACKLOG.md. The user reviews records at the push with `mem review` (records added/changed/superseded since @{upstream}, machine paths, private names, commits a squash would orphan). Setup proposes a git pre-push reminder and never installs it unasked.
Why: In about nine of ten reflects the user has nothing to correct. The push is the last good moment to fold in fix-ups and squash; Claude Code has no push event and the user pushes from the IDE.
Scope: /fabrica:reflect, /fabrica:setup, mem review.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P5d); ai_mem/review.py.

## Edges

- related: [domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15](../../plugin/decisions/domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15.md)
- related: [learning_history_rewrite_orphans_commit_hashes_cited_in_records_2026_11_05](../../records/learnings/learning_history_rewrite_orphans_commit_hashes_cited_in_records_2026_11_05.md)
- related: [domain_orchestrated_run_one_reflect_after_final_review_no_archivist_handover_before_2026_12_05](domain_orchestrated_run_one_reflect_after_final_review_no_archivist_handover_before_2026_12_05.md)
- related: [learning_mem_review_lists_only_committed_records_not_what_reflect_just_wrote_2026_12_05](../learnings/learning_mem_review_lists_only_committed_records_not_what_reflect_just_wrote_2026_12_05.md)
