type: learning
topic: recall
perspective: agent
created: 1795882560.706182
cue: You rely on the librarian having read the whole chain upward and need to check its Areas read line.
---

Observed: A librarian call made after /reload-plugins, when navigating_records.md already said "read the chain upward", read only fabrica and grepped the root; it skipped ai-architecture. The reading procedure was not followed in full.
Cause: Not tested. One possibility: the chain's INDEX files are about 152 KB / 38k tokens in total and have no cue column. Whether the reloaded plugin text was in effect is also unchecked.
Evidence: a report from a sibling session, 2026-11-28; [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](../decisions/domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md).

## Edges

- related: [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](../decisions/domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md)
- related: [domain_librarian_must_steps_stand_in_the_opening_concrete_with_example_paths_2026_12_26](../decisions/domain_librarian_must_steps_stand_in_the_opening_concrete_with_example_paths_2026_12_26.md)
- related: [learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05](../../evaluation/learnings/learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05.md)
