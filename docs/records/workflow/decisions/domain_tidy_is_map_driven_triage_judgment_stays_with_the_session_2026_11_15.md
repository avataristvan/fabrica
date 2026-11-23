type: domain
topic: workflow
perspective: user
created: 1794774085.734243
cue: You are changing /fabrica:tidy, or deciding who judges where a handoff or loose doc part belongs.
---

Decision: /fabrica:tidy is map-driven triage: for each part of a handoff or loose doc it proposes a target from the map, applies docs moves on approval, hands record candidates to the archivist after checking them against the records (librarian), deletes a handoff whose parts are all placed, and repoints evidence to the experiment or to `<sha>:<path>`. Judgment stays with the session that knows the content; the skill only carries the map.
Why: The skill cannot know the content; the session can. Carrying only the map keeps the skill small and project-neutral.
Scope: /fabrica:tidy. Cost at scale: see the tidy learning.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P4); skills/tidy/SKILL.md.

## Edges

- derived_from: [domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15](domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15.md)
- related: [learning_tidy_on_many_files_costs_too_much_for_per_file_approval_2026_11_05](../learnings/learning_tidy_on_many_files_costs_too_much_for_per_file_approval_2026_11_05.md)
- related: [domain_tidy_may_repoint_whole_moves_with_mem_cites_everything_else_goes_to_archivist_2026_11_23](domain_tidy_may_repoint_whole_moves_with_mem_cites_everything_else_goes_to_archivist_2026_11_23.md)
