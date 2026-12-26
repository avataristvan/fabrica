type: pattern
topic: upkeep
perspective: the-coder
created: 1791758108.060381
cue: About to move, rename or merge a file under docs/ or docs/reference/
---

Rule: Before moving or merging a doc, list every record that points at it (edges and Evidence/text paths) and write the list down for the archivist. Edges to a merged reference id dangle for good, because the id no longer exists as a file; only a moved doc keeps a resolvable slug.
When: Chunks that classify, move or merge files in docs/ or docs/reference/.
Why: `mem move` and lint rewrite referrers of records only, not of docs. In the docs-merge chunk the reference doc hook_system was merged into docs/hooks.md and the edge from [arch_decision_sessionstart_pull_based_2026_09_16](../../recall/decisions/arch_decision_sessionstart_pull_based_2026_09_16.md) dangled; at that time mem had no unlink, so the record had to be rewritten (`mem unlink` exists now, [domain_mem_unlink_removes_edges_2026_10_13](../../record-model/decisions/domain_mem_unlink_removes_edges_2026_10_13.md)).
Evidence: [learning_incoming_edge_list_held_in_5b2_2026_10_12](../learnings/learning_incoming_edge_list_held_in_5b2_2026_10_12.md) (the rule applied in the next docs chunk).

## Edges

- related: [pattern_check_secondary_edges_before_public_move_2026_10_12](../../publication/decisions/pattern_check_secondary_edges_before_public_move_2026_10_12.md)
- related: [domain_docs_split_into_documentation_and_sources_2026_10_10](domain_docs_split_into_documentation_and_sources_2026_10_10.md)
- related: [learning_incoming_edge_list_held_in_5b2_2026_10_12](../learnings/learning_incoming_edge_list_held_in_5b2_2026_10_12.md)
- related: [domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23](domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23.md)
