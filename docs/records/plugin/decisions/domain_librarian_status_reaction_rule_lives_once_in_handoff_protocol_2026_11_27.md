type: domain
topic: plugin
perspective: user
created: 1795791442.607175
cue: I am writing a skill or agent step that reacts to the librarian answer, or the librarian came back degraded or without a status line.
---

Decision: The reaction rule lives once, in skills/handoff-protocol/SKILL.md section 1 ("Reacting to the status line"). On degraded, a missing status line, or areas not matching the asked area: re-ask once if the cause may be transient, then tell the user and ask whether to continue without the history check. A complete status with "Not documented" means go on. skills/setup/SKILL.md only points to it.
Why: One home for boundary rules; a failed librarian call is retried or reported before any edit, never worked around.
Scope: every skill or team that asks the librarian.
Evidence: merge 97c56eb. Decided in the briefing (user) and shaped in review.

## Edges

- related: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- related: [domain_write_threshold_also_stated_in_handoff_protocol_2026_11_23](domain_write_threshold_also_stated_in_handoff_protocol_2026_11_23.md)
- related: [learning_librarian_answer_must_be_in_before_first_edit_at_chunk_start_2026_10_31](../../workflow/learnings/learning_librarian_answer_must_be_in_before_first_edit_at_chunk_start_2026_10_31.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
