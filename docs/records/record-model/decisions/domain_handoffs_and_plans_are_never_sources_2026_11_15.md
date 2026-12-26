type: domain
topic: record-model
perspective: user
created: 1794773515.78346
cue: I am about to file a handoff, a plan or other steering document under docs/sources/, or to cite a closed handoff as evidence.
---

Decision: A handoff or a plan is never a source. Sources (docs/sources/) are evidence: research on foreign material, measurements, the documentation of a retired system. Handoffs and plans are steering state: records are their target (a handoff points to records, never the other way round); once closed they are deleted and git keeps them; a record that needs one cites the commit (`<sha>:<path>`). Finished private plans that are not in git stay in a local, excluded folder outside docs/ (fabrica/private/), outside the documentation map. Publishing handoffs as part of the tree is no longer done.
Why: The archivist kept running into sources no record points to: two past handoffs were turned into sources on 2026-11-01, and a tidy run filed two finished private plans as sources because the map's sources row said "and past documents". Frozen does not help: a handoff is not evidence, so making it a source turns the one-way rule around.
Scope: every area; reference/documentation_map.md (sources row, already changed), docs/reference/record-format.md (Sources section, already changed), /fabrica:tidy, the archivist. User decision, 2026-11-15. Replaces the whole of the 2026-11-01 publishing decision, not only its "now sources" part, since publishing handoffs in the tree is dropped.

## Edges

- supersedes: [domain_handoffs_may_be_published_pseudonymised_after_review_2026_11_01](../../publication/decisions/domain_handoffs_may_be_published_pseudonymised_after_review_2026_11_01.md)
- confirms: [domain_handoffs_point_to_records_never_back_closed_and_deleted_2026_11_05](../../handoff/decisions/domain_handoffs_point_to_records_never_back_closed_and_deleted_2026_11_05.md)
- related: [domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15](../../handoff/decisions/domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15.md)
- related: [domain_mem_cites_pinned_citation_sha_colon_path_is_never_repointed_2026_11_23](../../upkeep/decisions/domain_mem_cites_pinned_citation_sha_colon_path_is_never_repointed_2026_11_23.md)
- related: [domain_record_cites_no_unpushed_sha_as_evidence_file_or_test_instead_2026_12_05](domain_record_cites_no_unpushed_sha_as_evidence_file_or_test_instead_2026_12_05.md)
