type: domain
topic: integration
perspective: user
created: 1794255595.822709
cue: You are deciding how to track whether a source was worked through, or someone proposes a status or flag on evidence files.
---

Decision: Sources have no status. The archivist's queue is derived: every source in docs/sources/ that no record points to (an `Evidence: docs/sources/<slug>.md` path in a record's text, or an edge to the slug from any area) awaits the archivist; `mem doctor` (Sources) computes it on every run. `mem source --status` is removed and `mem` never writes a source. The `status:` line was removed once from the 38 existing sources (fabrica 26, workspace root 1, sibling areas 11) by user decision on 2026-11-09, as a format migration of the frontmatter: only that line was deleted, every other byte unchanged. A source's body stays frozen. This record is the authorisation the frozen-evidence rule asks for; the code still ignores a stray `status:` line.
Why: `processed` claimed "read in full, every conclusion that still holds is a record", a judgment nothing could check, and it failed in practice ([learning_archivist_closed_source_after_partial_read_2026_11_08](../learnings/learning_archivist_closed_source_after_partial_read_2026_11_08.md)). The only checkable part, "a record points to it", was already the doctor's check, so the field added nothing beyond an unverifiable claim. Alternative weighed: keep the status and tighten the archivist's rule; rejected by the user ("lass es gleich ganz abschaffen"). The librarian had named that removing the lines needed an authorising record ([domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../../distribution/decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md): frozen evidence stays unchanged unless a record allows it); the user then decided to remove them.
Scope: ai_mem/doctor_sources.py (collect_sources), ai_mem/infrastructure/source_files.py, ai_mem/mem_cli.py, docs/reference/record-format.md "Sources", reference/documentation_map.md. Replaces only the `mem source` half of [domain_mem_source_sets_status_and_link_find_reach_sources_2026_11_01](../../record-model/decisions/domain_mem_source_sets_status_and_link_find_reach_sources_2026_11_01.md); `mem link` and `mem find` reaching source slugs still holds.

## Edges

- supersedes: [domain_source_status_unprocessed_or_processed_2026_10_12](domain_source_status_unprocessed_or_processed_2026_10_12.md)
- derived_from: [learning_archivist_closed_source_after_partial_read_2026_11_08](../learnings/learning_archivist_closed_source_after_partial_read_2026_11_08.md)
- confirms: [domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../../distribution/decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md)
- related: [domain_mem_source_sets_status_and_link_find_reach_sources_2026_11_01](../../record-model/decisions/domain_mem_source_sets_status_and_link_find_reach_sources_2026_11_01.md)
- related: [domain_docs_split_into_documentation_and_sources_2026_10_10](../../upkeep/decisions/domain_docs_split_into_documentation_and_sources_2026_10_10.md)
- related: [pattern_point_a_record_at_a_source_only_after_reading_all_of_it_2026_11_09](pattern_point_a_record_at_a_source_only_after_reading_all_of_it_2026_11_09.md)
