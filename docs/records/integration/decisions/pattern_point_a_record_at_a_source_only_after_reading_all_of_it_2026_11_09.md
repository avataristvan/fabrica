type: pattern
topic: integration
perspective: agent
created: 1794255596.346483
cue: You are about to add an Evidence: line or an edge to a source you have only partly read.
---

Rule: The archivist points a record at a source only after reading the whole source and once every conclusion that still holds is a record. If it read only part, it points nothing at the source and reports it as open. If nothing in a source still holds, the record that says so points to it, so the source leaves the queue.
When: Whenever a candidate cites a source, and in maintenance step 7 (sources nothing points to).
Why: Pointing a record is now what removes a source from the queue ([domain_sources_have_no_status_queue_is_derived_2026_11_09](domain_sources_have_no_status_queue_is_derived_2026_11_09.md)), so it carries the "fully read" judgment the status used to. No mechanism can verify reading, so the rule lives as a line in agents/archivist.md.

## Edges

- derived_from: [domain_sources_have_no_status_queue_is_derived_2026_11_09](domain_sources_have_no_status_queue_is_derived_2026_11_09.md)
- derived_from: [learning_archivist_closed_source_after_partial_read_2026_11_08](../learnings/learning_archivist_closed_source_after_partial_read_2026_11_08.md)
