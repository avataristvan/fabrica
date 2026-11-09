type: domain
topic: architecture
perspective: the-coder
created: 1791838318.005809
cue: I am about to look for the MCP server, daemon, Chroma/BM25 backend or mem-adr-sync export/import and wonder whether they still exist
---

Decision: The cutover (chunk 7 of the plugin plan) removed the MCP server, the daemon, the unwired push hooks, the server-only use cases, the Chroma/BM25/markdown_adr backends and the AI_MEM_BACKEND=chroma rollback, `mem-adr-sync export/import` and `mem-dream --collection/--expert` (`--area` is required). `pyproject` has `dependencies = []`. Kept: `repo_context` plus the collection mapping (for the migration only; mem-view was removed afterwards, see [domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13](domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13.md)) and the records_v1 migration with the stdlib sqlite reader and no extra. `install.py --plugin-switch` offers removal of the MCP registration and `mcp__ai-mem__*` permissions. The tag `v0-last-mcp` (local) marks the last commit with the MCP stack and is the rollback for humans. `docs/reference/chroma_rollback_backend.md` is now a short historical page pointing at that tag.
Why: Closes todo_drop_chromadb_dependency. The migration had to stay runnable on main because an external installation (auto-updating from git) ran on Chroma on 2026-10-10; that installation's state is still unknown, so the migration code stays until it is known to have migrated.
Scope: ai-mem main after the cutover. The historical page resolves todo_decide_plan_and_rollback_docs_banner_or_sources_2026_10_12 for the rollback doc; the plan docs are local working material outside the repo, so nothing is left to decide there.
Evidence: tag v0-last-mcp; docs/reference/chroma_rollback_backend.md.

Addendum 2026-10-31, in effect (done in 3c64e27, pushed): the clause "the migration code stays until it is known to have migrated" is replaced by [domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31](domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31.md). The migration, install.py (with --plugin-switch) and the upgrade guard are removed from main; the tag v1-last-upgrade-path carries them and is the path for an unmigrated installation. The reason for the clause (an auto-updating installation that may not have migrated) is what the tag answers. Kept after the removal: collection mode and the records-home fallback, only for `mem-adr-sync reindex --collection`.

## Edges

- derived_from: [domain_drop_mcp_server_for_cli_plugin_2026_10_10](domain_drop_mcp_server_for_cli_plugin_2026_10_10.md)
- related: [domain_file_backend_replaces_chroma_2026_10_04](domain_file_backend_replaces_chroma_2026_10_04.md)
- related: [domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13](domain_chunk7_followups_dream_area_only_mem_view_gone_cue_helper_2026_10_13.md)
- related: [learning_public_history_pushed_clean_2026_10_13](../../records/learnings/learning_public_history_pushed_clean_2026_10_13.md)
- related: [pattern_every_pushed_ref_must_be_clean_before_public_push_2026_10_13](../../records/decisions/pattern_every_pushed_ref_must_be_clean_before_public_push_2026_10_13.md)
- related: [domain_plugin_target_picture_implemented_and_closed_2026_10_15](domain_plugin_target_picture_implemented_and_closed_2026_10_15.md)
- related: [domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31](domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31.md)
- related: [seed_architecture](../../../../../../ideas/docs/records/general/decisions/seed_architecture.md)
