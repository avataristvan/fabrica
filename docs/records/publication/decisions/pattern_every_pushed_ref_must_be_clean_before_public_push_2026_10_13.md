type: pattern
topic: publication
perspective: agent
created: 1791889505.517126
cue: I am about to push a repo to a public remote and it has local tags or branches from before a cleanup or squash
---

Rule: Before making a history public, every ref that is pushed must be clean, not only main. Push refs by name, never `git push --tags`; keep the pre-cleanup refs local only.
When: Squashing or rewriting before a push; any repo with rollback or release tags.
Why: A local tag that points into unpushed history publishes that whole history. v0-last-mcp pointed at 55 unsquashed commits with 57 internal files. It was rebuilt as a cleaned commit on top of origin/main (same code, internal files removed, cleaned records) and the squash was placed on top. The old refs (pre-cleanup-2026-10-13, pre-squash-2026-10-13, v0-last-mcp-unclean, the worktree-agent-* branch) stay local and are never pushed.

## Edges

- related: [domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13](domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13.md)
- related: [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../distribution/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)
- related: [learning_old_agent_worktree_branches_covered_by_pre_squash_tags_2026_10_31](../../development/learnings/learning_old_agent_worktree_branches_covered_by_pre_squash_tags_2026_10_31.md)
