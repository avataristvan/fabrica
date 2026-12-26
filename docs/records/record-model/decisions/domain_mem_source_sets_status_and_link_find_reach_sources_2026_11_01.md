type: domain
topic: record-model
perspective: agent
created: 1793524156.530212
cue: You want a record to point at a docs/sources slug with mem link, or to list sources with mem find.
---

Decision: `mem link` accepts a source slug (docs/sources/<slug>.md) as target (not for supersedes) and `mem find` lists sources. The command `mem source SLUG --status processed|unprocessed`, added with them, was removed on 2026-11-09 ([domain_sources_have_no_status_queue_is_derived_2026_11_09](../../integration/decisions/domain_sources_have_no_status_queue_is_derived_2026_11_09.md)): sources have no status, and pointing a record at one is what takes it out of the doctor's queue.
Why: The archivist may write only through mem, so the doctor's source queue could not be closed by it; on 2026-11-01 six sources had to be flipped by hand. Before, a record could point at a source only through an Evidence path in its text. An edge to the slug closes the queue without any write to the source.
Scope: records and sources of every area mem reaches. Evidence: bf4c3b0, tests/test_mem_cli.py test_source_*. Closes todo_mem_link_and_find_resolve_source_slugs_2026_10_12.

## Edges

- related: [domain_source_status_unprocessed_or_processed_2026_10_12](../../integration/decisions/domain_source_status_unprocessed_or_processed_2026_10_12.md)
- related: [domain_sources_have_no_status_queue_is_derived_2026_11_09](../../integration/decisions/domain_sources_have_no_status_queue_is_derived_2026_11_09.md)
