type: domain
topic: records
perspective: agent
created: 1795466629.141974
cue: You are moving or closing a doc that records cite, in tidy or as the archivist, and need every citation of it.
---

Decision: `mem cites PATH` lists every citation of a file or folder (a relative Markdown link resolved against the citing file, or a plain path with a `/` resolved against the area root) in records, FOCUS.md and BACKLOG.md of the home area, its ancestors and all areas below --root. `mem cites OLD --moved-to NEW` repoints them.
Why: Repointing by grep cost the pilot in a sibling project about 154k tokens for 71 archivist repoints, and the archivist's Bash is limited to `mem`. Alternative rejected: keep grep in tidy and the archivist.
Scope: tidy and the archivist, whenever a doc that records cite moves. Evidence: commits 6c45789, e9e0588; `ai_mem/infrastructure/path_citations.py`; `tests/infrastructure/test_path_citations.py`; `docs/reference/cli.md` ("mem cites").

## Edges

- derived_from: [learning_tidy_on_many_files_costs_too_much_for_per_file_approval_2026_11_05](../../workflow/learnings/learning_tidy_on_many_files_costs_too_much_for_per_file_approval_2026_11_05.md)
- related: [pattern_list_incoming_edges_before_moving_or_merging_a_doc_2026_10_12](pattern_list_incoming_edges_before_moving_or_merging_a_doc_2026_10_12.md)
- related: [learning_cites_plain_path_regex_took_sentence_full_stop_into_path_2026_11_29](../learnings/learning_cites_plain_path_regex_took_sentence_full_stop_into_path_2026_11_29.md)
