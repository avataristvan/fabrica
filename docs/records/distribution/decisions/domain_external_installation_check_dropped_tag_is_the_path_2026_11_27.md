type: domain
topic: distribution
perspective: user
created: 1795791474.345935
cue: I am about to verify or wait for the external installation's migration, or find a todo that still carries that check.
---

Decision: The check of the external installation (migration ChromaDB to files, plugin switch) is dropped in every context (user, 2026-11-27); nothing waits on it. The other Fabrica user is looked after by the user himself, and the migration is covered by the tag v1-last-upgrade-path.
Why: The check no longer blocks anything; the tag is the way forward for an unmigrated installation. This closes todo_verify_external_installation_migration_and_plugin_switch_2026_10_15, which survives only as a name in older records (it was never a record file here).
Scope: closing and migration questions. Replaces the "does not block closing, the user does it whenever" of the rebuild-closing decision; the clause "migration code stays until it is known to have migrated" in the cutover record and "still open" in the upgrade-path record are overtaken.

## Edges

- supersedes: [domain_rebuild_closing_scoped_to_two_todos_2026_10_15](../../development/decisions/domain_rebuild_closing_scoped_to_two_todos_2026_10_15.md)
- related: [domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31](domain_last_upgrade_path_version_is_tagged_and_named_in_readme_2026_10_31.md)
- related: [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)
