type: domain
topic: distribution
perspective: agent
created: 1795885523.971964
cue: You write a paste-able convention for another LLM harness (archivist, anchor-lint, [retro], Areas read) or touch reference/conventions.md.
---

Decision: Convention texts for other LLMs live in `reference/conventions.md`, the one plugin-shipped, harness-neutral place; it links the existing format docs and the canonical text of a rule instead of restating it. For the [retro] block it names handoff-protocol section 3 canonical.
Why: One place, point rather than copy. The restated Areas-read paste had lost the `not read:` trigger and the ask-the-user step, which [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](../../recall/decisions/domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md) says live once. The [retro] convention existed in two diverging texts (skills/reflect/SKILL.md lacked records_consulted, handoff-protocol section 3 requires it); the reflect template was aligned in 8c64cad.
Scope: the fabrica plugin's reference/. Merge 173f44d. Agent decision shaped in review; the "lives once" reading is to be confirmed by the user.

## Edges

- derived_from: [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](../../recall/decisions/domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md)
- related: [domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](../../recall/decisions/domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)
- related: [domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28](../../recall/decisions/domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28.md)
- related: [learning_librarian_answer_shape_restated_in_three_texts_edits_must_sweep_paste_2026_11_28](../../recall/learnings/learning_librarian_answer_shape_restated_in_three_texts_edits_must_sweep_paste_2026_11_28.md)
- related: [domain_tool_texts_neutral_in_reference_thin_agents_one_harness_file_each_2026_12_23](../../../../../docs/records/workflow/decisions/domain_tool_texts_neutral_in_reference_thin_agents_one_harness_file_each_2026_12_23.md)
