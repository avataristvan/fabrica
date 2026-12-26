type: pattern
topic: identity
created: 1778849285.957444
cue: I am tempted to add embeddings, a database, a learned ranker or other heavier retrieval machinery to ai-mem
---

Rule: ai-mem's lightweight design is a deliberate constraint, not a gap: record files, keyword search and INDEX.md, with no database, no embeddings, no local inference and no ML ranker.
When: Evaluating whether to add local inference, a learned ranker, a vector store or other heavier retrieval machinery.
Why: Write-time discipline (type tagging, anti-pattern format, evidence edges confirms/supersedes/contradicts, replacing the earlier confidence lifecycle, see [domain_drop_confidence_for_evidence_and_librarian_2026_09_26](../../recall/decisions/domain_drop_confidence_for_evidence_and_librarian_2026_09_26.md)) delivers high-quality retrieval without ML complexity; a well-maintained, well-cued collection needs no more. Heavier machinery is justified only when write-time discipline fails at scale (hundreds of entries with high thematic overlap). History: the rule first read "ChromaDB + cosine similarity, no ML ranker"; the Chroma/BM25 stack has since been removed altogether ([domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../distribution/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)).

## Edges

- related: [pattern_quality_at_write_time](../../integration/decisions/pattern_quality_at_write_time.md)
- related: [pattern_confidence_lifecycle](../../recall/decisions/pattern_confidence_lifecycle.md)
- related: [learning_no_outside_memory_approach_shown_better_than_fabrica_none_tested_against_it_2026_12_26](../learnings/learning_no_outside_memory_approach_shown_better_than_fabrica_none_tested_against_it_2026_12_26.md)
- related: [pattern_triggers_beat_storage_and_ranking](../../recall/decisions/pattern_triggers_beat_storage_and_ranking.md)
