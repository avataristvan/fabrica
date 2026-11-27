type: learning
topic: workflow
perspective: agent
created: 1793657748.289373
cue: I am about to change records in bulk across areas or repos, especially with a script that bypasses the mem CLI.
---

Observed: Git is no safety net everywhere: 5 repos do not version docs/records (a-i-d-e, kitchen-chat-mcp, post-production, looper, okularion) and 2 areas have no git at all (workspace root, ExoDeck-project/filmproduction). Other sessions leave uncommitted records in the same folders, so a commit must stage per file (a diff filter on the changed frontmatter lines worked).
Cause: Repo layout, not a fault; a script+Haiku migration without mem has no undo outside git.
Evidence: backup of the 74 deleted todos in ~/.local/share/ai-mem.bak-todos-2026-11-02/. Rule: back up before the change, stage per file.

## Edges

- related: [domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23](../../records/decisions/domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23.md)
- related: [domain_area_is_versioned_only_if_records_are_tracked_2026_11_27](../../records/decisions/domain_area_is_versioned_only_if_records_are_tracked_2026_11_27.md)
