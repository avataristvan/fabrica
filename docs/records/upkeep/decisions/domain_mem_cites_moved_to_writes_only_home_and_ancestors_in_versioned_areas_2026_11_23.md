type: domain
topic: upkeep
perspective: agent
created: 1795466629.904727
cue: You are extending a mem command that rewrites records in several areas, or wonder why cites --moved-to left citations unrewritten.
---

Decision: `mem cites --moved-to` writes only in the home area and its ancestors, and there only in git-versioned areas (git is the undo). Citations in other areas and in unversioned areas are listed as "not rewritten" with the reason; `--include-unversioned` overrides the second restriction.
Why: The archivist's write scope is home plus ancestors, and batch referrer rewrites elsewhere are reported, not rewritten. Alternative rejected: rewrite in every area below --root like `mem move-area`.
Scope: `mem cites --moved-to` (`mem_cli._repoint_citations`, commit e9e0588).

## Edges

- related: [domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23](domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23.md)
- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [pattern_batch_referrer_rewrite_needs_versioned_areas_2026_10_12](pattern_batch_referrer_rewrite_needs_versioned_areas_2026_10_12.md)
- related: [learning_bulk_change_bypassing_mem_needs_backup_first_2026_11_02](../learnings/learning_bulk_change_bypassing_mem_needs_backup_first_2026_11_02.md)
- related: [domain_area_is_versioned_only_if_records_are_tracked_2026_11_27](../../record-model/decisions/domain_area_is_versioned_only_if_records_are_tracked_2026_11_27.md)
