type: domain
topic: plugin
perspective: agent
created: 1795791442.027521
valid_until: 1795817312.365693
cue: I am deciding which librarian answers count as degraded, e.g. when asked about code, CLAUDE.md or a doctor report.
---

Decision: `degraded` covers only the librarian's own read scope: its navigation reference, the asked area's docs/records/ (or a record/edge target it needs), an asked area without docs/records/. Material outside that scope (code, .claude/, CLAUDE.md, a doctor report) is named in Answer: as "not read (outside the records scope): ..." and the status stays complete. Orchestrator decision while the user was away; ratification pending.
Why: With the broader rule every question that mentioned non-record files was degraded, and the setup eval's doctor part could never be valid (two smoke runs). The briefing defines the silent failure as an unreadable nav reference or a wrong area. Rejected: degraded for any "not read" case.
Scope: agents/librarian.md status rules and what the hook and the eval treat as invalid.
Evidence: merge 2f3d587; chunk 3 and 4 smoke runs.

## Edges

- related: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- related: [learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05](../../evaluation/learnings/learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05.md)
- related: [learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27](../../../../../dev-team/docs/records/workflow/learnings/learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27.md)
- superseded_by: [domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)
