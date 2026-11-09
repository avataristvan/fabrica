type: domain
topic: general
perspective: user
created: 1777468396.309518
---

Decision: The design philosophy is the junior-to-expert model: the more an agent engages with a topic, the more detailed, multifaceted and strong its knowledge should become.
Why: Without it every session starts as a junior. Maturation runs through evidence, not a number (since 2026-09-26, [domain_drop_confidence_for_evidence_and_librarian_2026_09_26](../../architecture/decisions/domain_drop_confidence_for_evidence_and_librarian_2026_09_26.md)): a record matures through `confirms` edges from later records and is replaced through `supersedes`/`contradicts`, instead of rising and decaying confidence (until 2026-09-26: start 0.7, boosted above 0.9 by /reflect, lowered by dream decay). Learned ranking is not needed because write-time discipline carries the quality (the adaptive re-ranker was replaced by the confidence lifecycle in 2026-06, itself since superseded).
Scope: ai-mem / Fabrica design overall. Still missing for the full model: (1) facet expansion, where repeated use refines or splits records (coarse to granular), (2) progressive depth, where early questions return overview records and later ones prefer detail. Implementation details of the earlier stages (TTL, BM25, `[available]` gate, `last_accessed_at`) are gone with the Chroma stack ([domain_file_backend_replaces_chroma_2026_10_04](../../architecture/decisions/domain_file_backend_replaces_chroma_2026_10_04.md)).
