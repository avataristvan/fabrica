type: learning
topic: architecture
perspective: agent
created: 1795882560.706182
cue: You rely on the librarian having read the whole chain upward and need to check its Areas read line.
---

Observed: A librarian call made after /reload-plugins, when navigating_records.md already said "read the chain upward", read only fabrica and grepped the root; it skipped ai-architecture. The reading procedure was not followed in full.
Cause: Not tested. One possibility: the chain's INDEX files are about 152 KB / 38k tokens in total and have no cue column. Whether the reloaded plugin text was in effect is also unchecked.
Evidence: a report from an interviewer session, 2026-11-28; [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](../decisions/domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md).

## Edges

- related: [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](../decisions/domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md)
