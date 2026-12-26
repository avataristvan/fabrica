type: domain
topic: recall
perspective: user
created: 1795791442.607175
cue: I am writing a skill or agent step that reacts to the librarian answer, or the librarian answer has no Areas read line or the wrong area.
---

Decision: The reaction rule lives once, in skills/handoff-protocol/SKILL.md section 1 ("Reacting to the areas line"). When the areas do not include the asked area, the line is missing, or `not read:` names something the question depends on: re-ask once if the cause may be transient, then tell the user and ask whether to continue without the history check. "Not documented" with a correct areas line means go on. skills/setup/SKILL.md only points to it.
Why: One home for boundary rules; a failed librarian call is retried or reported before any edit, never worked around. Section was named "Reacting to the status line" until merge 0a09147 (degraded dropped, see the areas-read decision).
Scope: every skill or team that asks the librarian.
Evidence: merge 97c56eb, reworded in merge 0a09147. Decided in the briefing (user) and shaped in review.

## Edges

- related: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- related: [domain_write_threshold_also_stated_in_handoff_protocol_2026_11_23](../../integration/decisions/domain_write_threshold_also_stated_in_handoff_protocol_2026_11_23.md)
- related: [learning_librarian_answer_must_be_in_before_first_edit_at_chunk_start_2026_10_31](../learnings/learning_librarian_answer_must_be_in_before_first_edit_at_chunk_start_2026_10_31.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../handoff/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28](../../distribution/decisions/domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28.md)
