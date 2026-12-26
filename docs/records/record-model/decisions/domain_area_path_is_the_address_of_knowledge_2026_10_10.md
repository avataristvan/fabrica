type: domain
topic: record-model
perspective: user
created: 1791629954.244394
---

Decision: Knowledge is addressed by the folder of its area: the nearest ancestor with docs/records/. A CLAUDE.md is not required (Navigator, 2026-10-10). It helps where sessions start in the area (charter, routing), but plays no part in addressing. Neither a collection name nor a git repo is the address. There is no catch-all level and no personal area. Every record goes to the area of its topic. Cross-cutting topics get an area of their own: a sibling area ai-architecture for how the Navigator works with AI. Machine and tooling facts (the environment area) live in the workspace root area, the docs/records/ of the folder that holds all areas (Navigator, 2026-10-11, D5 changed; first planned as a separate environment area). Whose knowledge it is goes into the record as `perspective:` ([domain_perspective_is_a_lens_not_a_location_2026_10_10](domain_perspective_is_a_lens_not_a_location_2026_10_10.md)). How areas relate is a context map, not a hierarchy of levels. Edges point at ids. References across areas are relative paths or area names, never absolute paths. The old collections (`workspace`, `global`, `subagent.*`) dissolve into areas.
Why: The Navigator decided in the ai-architecture area that collection names derived from the folder hierarchy go away, records live in the area's docs/records/, and they stay readable without the librarian ([domain_records_live_in_folder_docs_not_collection_hierarchy_2026_10_10](../../../../../docs/records/general/decisions/domain_records_live_in_folder_docs_not_collection_hierarchy_2026_10_10.md) there). Areas must be movable without a migration, and some areas are not git repos. The Navigator also wants project knowledge kept out of a shared level, while cross-cutting questions belong in their own area. CLAUDE.md is optional because records-only folders (the records home, fresh areas) are never worked in, but must still be addressable. D5 (2026-10-11): the area lookup bubbles up from a path and ends at the workspace root, so the environment records sit exactly where that walk ends. That is why the lookup needs no sibling sweep. The workspace root is still not a catch-all level: only machine and tooling facts go there, everything else goes to its topic's area.
Scope: ai-mem's `mem` CLI (`mem context` finds the area by path), the navigation reference, the archivist (picks an area by topic). Resolved with fe8403f (2026-10-31, pushed): the session-start hook finds the area by walking up from the cwd, with no environment variable; AI_MEM_WORKSPACE_ROOT is only the default search root of `mem find` and `mem lint --fix`. Update 2026-10-14 (user): Fabrica no longer has an area of its own; its records live in ai-mem's area (see [domain_framework_named_fabrica_2026_10_10](../../identity/decisions/domain_framework_named_fabrica_2026_10_10.md)).

pseudonymised for publication, 2026-10-11

## Edges

- derived_from: [learning_organizational_not_personal_memory_2026_10_10](../../identity/learnings/learning_organizational_not_personal_memory_2026_10_10.md)
- related: [domain_drop_mcp_server_for_cli_plugin_2026_10_10](../../distribution/decisions/domain_drop_mcp_server_for_cli_plugin_2026_10_10.md)
- related: [domain_agents_learn_environment_never_edit_external_2026_10_11](../../distribution/decisions/domain_agents_learn_environment_never_edit_external_2026_10_11.md)
- related: [pattern_bubble_up_lookup_stops_at_root_2026_10_11](pattern_bubble_up_lookup_stops_at_root_2026_10_11.md)
- related: [pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13](../../integration/decisions/pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13.md)
- related: [domain_repo_renamed_fabrica_folder_and_plugin_stay_2026_10_15](../../distribution/decisions/domain_repo_renamed_fabrica_folder_and_plugin_stay_2026_10_15.md)
- supersedes: [arch_workspace_root_collection_naming](arch_workspace_root_collection_naming.md)
- supersedes: [arch_expert_agent_collections](arch_expert_agent_collections.md)
- related: [domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23](../../distribution/decisions/domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23.md)
- related: [domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27](domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27.md)
- related: [domain_record_topics_are_capabilities_one_owner_per_record_2026_12_26](domain_record_topics_are_capabilities_one_owner_per_record_2026_12_26.md)
