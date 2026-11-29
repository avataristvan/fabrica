type: learning
topic: workflow
perspective: agent
created: 1794267583.172277
cue: You deleted, moved or renamed records and are about to trust that lint is clean.
---

Observed: `mem lint` checked only the `## Edges` links, not links in the body text. After the record cleanup 15 dead text links built up unnoticed; a text search found them. The new finding `link-dead` reports such links (not fixable; it hints when a record of that name lies elsewhere in the area). Its first run across all areas found one more, in a sibling area.
Cause: lint's link check covered only the Edges section (read from the code change).
Evidence: commit 543f780 (ai_mem/records_lint.py, tests test_dead_link_in_text_*).

## Edges

- related: [learning_mem_delete_ignores_incoming_references_2026_11_10](learning_mem_delete_ignores_incoming_references_2026_11_10.md)
