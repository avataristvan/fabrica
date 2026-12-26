type: pattern
topic: integration
created: 1789255454.224921
---

Rule: Memory quality is determined at write time (type tagging, anti-pattern format, reflect ritual, evidence edges, the archivist's write threshold), not by learned re-ranking at retrieval time.
When: Designing or evaluating the ai-mem retrieval pipeline.
Why: A ranker optimizes for retrieval frequency (popularity); write-time discipline enforces epistemic correctness. When the records are well maintained, simple retrieval (keyword overlap plus the librarian's judgment) is sufficient. ML complexity is only justified when the write-time gate fails at scale.
Relates to: [pattern_lightweight_as_feature](../../identity/decisions/pattern_lightweight_as_feature.md), [pattern_taxonomy_as_quality_gate](../../record-model/decisions/pattern_taxonomy_as_quality_gate.md), [ai_mem_redesign_2026_06_13](../../recall/decisions/ai_mem_redesign_2026_06_13.md).
History: until 2026-09-26 the write-time signal named here was 'confidence start value'; confidence/access_count were then dropped as trust signals in favor of confirms/supersedes/contradicts edges and a librarian agent ([domain_drop_confidence_for_evidence_and_librarian_2026_09_26](../../recall/decisions/domain_drop_confidence_for_evidence_and_librarian_2026_09_26.md)).

## Edges

- related: [pattern_lightweight_as_feature](../../identity/decisions/pattern_lightweight_as_feature.md)
- related: [domain_archivist_write_threshold_2026_10_19](domain_archivist_write_threshold_2026_10_19.md)
