type: domain
topic: distribution
perspective: the-coder
created: 1791838318.005809
cue: I am about to look for the MCP server, daemon, Chroma/BM25 backend or mem-adr-sync export/import and wonder whether they still exist
---

Decision: The cutover (chunk 7 of the plugin plan) removed the MCP server, the daemon, the unwired push hooks, the server-only use cases, the Chroma/BM25/markdown_adr backends and the AI_MEM_BACKEND=chroma rollback, `mem-adr-sync export/import` and `mem-dream --collection/--expert` (`--area` is required). `pyproject` has `dependencies = []`. Kept: `repo_context` plus the collection mapping (for the migration only; mem-view was removed afterwards, see [domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13](../../integration/decisions/domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13.md)) and the records_v1 migration with the stdlib sqlite reader and no extra. `install.py --plugin-switch` offers removal of the MCP registration and `mcp__ai-mem__*` permissions. The tag `v0-last-mcp` (local) marks the last commit with the MCP stack and is the rollback for humans. `docs/reference/chroma_rollback_backend.md` is now a short historical page pointing at that tag.
Why: Closes todo_drop_chromadb_dependency. The migration had to stay runnable on main because an external installation (auto-updating from git) ran on Chroma on 2026-10-10; that installation's state is still unknown, so the migration code stays until it is known to have migrated.
Scope: ai-mem main after the cutover. The historical page resolves todo_decide_plan_and_rollback_docs_banner_or_sources_2026_10_12 for the rollback doc; the plan docs are local working material outside the repo, so nothing is left to decide there.
Evidence: tag v0-last-mcp; docs/reference/chroma_rollback_backend.md.

Addendum 2026-10-31, in effect (done in 3c64e27, pushed): the clause "the migration code stays until it is known to have migrated" is replaced by [domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31](domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31.md). The migration, install.py (with --plugin-switch) and the upgrade guard are removed from main; the tag v1-last-upgrade-path carries them and is the path for an unmigrated installation. The reason for the clause (an auto-updating installation that may not have migrated) is what the tag answers. Kept after the removal: collection mode and the records-home fallback, only for `mem-adr-sync reindex --collection`.

## Edges

- derived_from: [domain_drop_mcp_server_for_cli_plugin_2026_10_10](domain_drop_mcp_server_for_cli_plugin_2026_10_10.md)
- related: [domain_file_backend_replaces_chroma_2026_10_04](../../record-model/decisions/domain_file_backend_replaces_chroma_2026_10_04.md)
- related: [domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13](../../integration/decisions/domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13.md)
- related: [pattern_every_pushed_ref_must_be_clean_before_public_push_2026_10_13](../../publication/decisions/pattern_every_pushed_ref_must_be_clean_before_public_push_2026_10_13.md)
- related: [domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31](domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31.md)
- related: [learning_friction_note_2026_05_12_describes_retired_retrieval_system_2026_11_09](../../recall/learnings/learning_friction_note_2026_05_12_describes_retired_retrieval_system_2026_11_09.md)
- supersedes: [bm25_saturating_transform_2026_07_31](../../recall/decisions/bm25_saturating_transform_2026_07_31.md)
- supersedes: [learning_bm25_minmax_floors_irrelevant_top_hit_2026_07_31](../../recall/learnings/learning_bm25_minmax_floors_irrelevant_top_hit_2026_07_31.md)
- supersedes: [userprompt_hook_threshold_recalibration_2026_07_31](../../recall/learnings/userprompt_hook_threshold_recalibration_2026_07_31.md)
- supersedes: [daemon_concurrency_and_embedding_cache_2026_08_23](../../recall/decisions/daemon_concurrency_and_embedding_cache_2026_08_23.md)
- supersedes: [daemon_embedding_cache_per_key_locking_2026_08_23](../../recall/decisions/daemon_embedding_cache_per_key_locking_2026_08_23.md)
- supersedes: [learning_daemon_latency_and_record_access_race_2026_08_23](../../recall/learnings/learning_daemon_latency_and_record_access_race_2026_08_23.md)
- supersedes: [fix_workspace_collection_catchall_2026_07_31](../../record-model/decisions/fix_workspace_collection_catchall_2026_07_31.md)
- supersedes: [learning_workspace_collection_catchall_dumped_unrelated_entries_2026_07_31](../../record-model/learnings/learning_workspace_collection_catchall_dumped_unrelated_entries_2026_07_31.md)
- supersedes: [fix_workspace_focus_false_negative](../../recall/learnings/fix_workspace_focus_false_negative.md)
- supersedes: [learning_hooks_do_not_inherit_mcp_env_2026_07_03](../learnings/learning_hooks_do_not_inherit_mcp_env_2026_07_03.md)
- supersedes: [antipattern_ai_mem_path_via_mcp_env_misses_hooks](../../evaluation/decisions/antipattern_ai_mem_path_via_mcp_env_misses_hooks.md)
- supersedes: [learning_mcp_servers_keep_old_code_and_cached_schema_2026_09_29](../learnings/learning_mcp_servers_keep_old_code_and_cached_schema_2026_09_29.md)
- supersedes: [pattern_persistence_migration_bypasses_mcp](../../record-model/decisions/pattern_persistence_migration_bypasses_mcp.md)
- supersedes: [learning_autoinject_disable_never_took_effect_2026_09_13](../../recall/learnings/learning_autoinject_disable_never_took_effect_2026_09_13.md)
- supersedes: [learning_pretool_push_dominated_context_footprint_2026_09_12](../../recall/learnings/learning_pretool_push_dominated_context_footprint_2026_09_12.md)
- related: [domain_external_installation_check_dropped_tag_is_the_path_2026_11_27](domain_external_installation_check_dropped_tag_is_the_path_2026_11_27.md)
