type: domain
topic: handoff
perspective: agent
created: 1795974000.435879
cue: A skill or team writes docs/handoff-<date>.md with its own headings and lint_after_write reports handoff-shape.
---

Decision: The handoff's form belongs to the documentation map (fabrica); a producer's template, such as an interviewer's briefing, must fit inside it. The map defines the parts, not the language: German headings (Schlussfolgerungen, Offene Punkte) count as Conclusions and Open points. What a fresh session would have to guess is an open point (a marked item), not a fifth section.
Why: Settled between two sessions on the user's instruction to settle it where the format is owned, after the handoff lint flagged a briefing written by a producer in a sibling area. Alternative weighed: let each producer keep its own sections and loosen the lint; rejected, the format stays in one place.
Scope: Every skill or team that writes docs/handoff-*.md; lint `handoff-shape`.
Evidence: ai_mem/docs_lint.py _HANDOFF_SECTIONS, reference/documentation_map.md, tests/test_docs_lint.py.

## Edges

- derived_from: [domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15](../../upkeep/decisions/domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15.md)
- related: [domain_handoff_has_four_sections_work_goes_into_experiment_or_plan_2026_11_15](domain_handoff_has_four_sections_work_goes_into_experiment_or_plan_2026_11_15.md)
