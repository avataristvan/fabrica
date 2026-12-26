type: domain
topic: recall
perspective: user
created: 1795822725.152019
cue: I am answering a question for an area, or deciding which areas the librarian reads, or tempted to add a workspace-wide record catalogue.
---

Decision: On every question the librarian reads the whole chain upward: the asked area and every area above it, up to and including the workspace root (at least INDEX.md and the ^cue: lines of each). More general knowledge sits higher up the chain. Areas beside or below the asked one are read only along an edge.
Why: Neighbouring areas are the exception: for work on Fabrica itself their knowledge is not needed, what is needed beyond the asked area lives above it. An agent proposal, a workspace-wide record catalogue so that misplaced records in sibling areas are still found, was rejected by the user: with chain-upward reading and correct placement (agent experience at the root) it is not needed. Settles the open consequence of the area-model record ("librarian must read the root on every call") and widens it from the root to the whole chain; read scope and archivist write scope (home + ancestors) now match.
Scope: Librarian reading, as written in reference/navigating_records.md (same commit). Evidence: user decision, 2026-11-28.

## Edges

- related: [domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27](../../record-model/decisions/domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27.md)
- related: [pattern_bubble_up_lookup_stops_at_root_2026_10_11](../../record-model/decisions/pattern_bubble_up_lookup_stops_at_root_2026_10_11.md)
- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28](../../record-model/decisions/domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28.md)
- related: [learning_librarian_skipped_ancestor_chain_after_reload_2026_11_28](../learnings/learning_librarian_skipped_ancestor_chain_after_reload_2026_11_28.md)
