type: domain
topic: integration
perspective: user
created: 1792761669.127496
cue: I am an archivist about to write a record whose topic belongs to a nested, sibling or other project area.
---

Decision: The archivist writes only into its home area and the areas above it, up to the root (e.g. the workspace root `../..`, which holds global and agent knowledge). Edges and back-references stay within those same areas. Areas below the home area and sibling or other project areas are never written to, never linked and never mentioned (no edge, back-reference or body link, no record path or project name in a record's text). A record whose topic belongs to an area below or beside is not written but reported as "not written: belongs to <area>", for a session in that area to pick up.
Why: User, 2026-10-23: global = the workspace root area; agents' records (today ai-mem-records/subagent.the-coder) move to workspace/docs/records; "wenn ich im Root oder einem Project mit subprojects bin, darf der archivist nicht down-bubblen". The scope follows from the folder hierarchy, so no machine-local topology file (considered: $AI_MEM_PATH/write_scope.json) is needed. Cost accepted: findings about a sub-area's topic made from above are deferred, not written. This narrows [pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13](pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13.md) (which routes by topic) to "route by topic, but only upward; otherwise report"; judged related, not a contradiction. Narrowed by the user's decision of 2026-11-29: the original exception "back-references allowed in any direction" (and the 2026-10-23 allowance for other projects when a subproject session needs changes) is withdrawn, see [domain_records_never_reference_another_project_2026_11_29](../../record-model/decisions/domain_records_never_reference_another_project_2026_11_29.md).
Scope: Archivist writes. Enforced in `mem` (refuse writes outside home + ancestors) and stated in agents/archivist.md, both done by the coding session. Depends on the ai-mem-records migration (handed to the session in the workspace root, 2026-10-23; see [domain_records_home_stays_for_migration_2026_10_13](../../record-model/decisions/domain_records_home_stays_for_migration_2026_10_13.md)).

pseudonymised for publication, 2026-10-31

## Edges

- related: [pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13](pattern_findings_about_outside_files_go_to_their_topic_area_2026_10_13.md)
- related: [domain_records_home_stays_for_migration_2026_10_13](../../record-model/decisions/domain_records_home_stays_for_migration_2026_10_13.md)
- related: [domain_archivist_write_threshold_2026_10_19](domain_archivist_write_threshold_2026_10_19.md)
- related: [domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23](../../distribution/decisions/domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23.md)
- related: [domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23](../../upkeep/decisions/domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23.md)
- related: [domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27](../../record-model/decisions/domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27.md)
- related: [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](../../recall/decisions/domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md)
- related: [domain_records_never_reference_another_project_2026_11_29](../../record-model/decisions/domain_records_never_reference_another_project_2026_11_29.md)
- related: [domain_standalone_area_marker_file_2026_11_29](../../record-model/decisions/domain_standalone_area_marker_file_2026_11_29.md)
