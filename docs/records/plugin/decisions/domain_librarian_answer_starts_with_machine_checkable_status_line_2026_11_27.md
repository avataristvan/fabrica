type: domain
topic: plugin
perspective: user
created: 1795791441.442737
valid_until: 1795817311.399267
cue: I am changing the librarian's answer format or code that parses its first line (status, areas read).
---

Decision: Every librarian answer starts with a machine-checkable line `Status: complete, areas: <paths read>` or `Status: degraded (<what/why>), areas: <paths read>`. Naming the areas lets the caller spot a wrong area.
Why: A librarian that could not read its navigation reference, or searched the wrong area, answered "Not documented" silently (a case in another project; 7 of 8 /insights denials were eval-setup runs, not real sessions). The status line makes that failure visible instead of looking like an empty history.
Scope: agents/librarian.md and everything that parses the answer (the SubagentStop hook, the setup eval). Decided by the user in the briefing (closed; af88daf:docs/handoff-2026-11-27.md), implemented in merge 97c56eb.
Evidence: agents/librarian.md; merge 97c56eb.

## Edges

- related: [learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12](../learnings/learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12.md)
- related: [learning_librarian_files_only_eval_chunk3_2026_10_11](../../evaluation/learnings/learning_librarian_files_only_eval_chunk3_2026_10_11.md)
- superseded_by: [domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)
