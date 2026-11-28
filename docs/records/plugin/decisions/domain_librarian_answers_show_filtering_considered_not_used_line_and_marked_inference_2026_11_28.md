type: domain
topic: plugin
perspective: user
created: 1795890331.387218
cue: I am editing the librarian answer shape, or code or a skill that parses its answer lines.
---

Decision: Librarian answers show their filtering: an optional last line `Considered, not used: <record path (why dropped)>` for borderline candidates read and dropped (left out when there are none; never moved into Answer/Relied on), and own inference is marked in `Answer:` (e.g. "(my inference)").
Why: The user distrusted an opinionated, filtered return; Opus as caller named the same gap: "Not documented" or a short answer cannot be told apart from a careless search. Visible filtering turns "trust" into "can check". The prompt was otherwise judged mature enough for 5-series models (no over-emphasis needed).
Scope: agents/librarian.md, reference/conventions.md, skills/handoff-protocol/SKILL.md section 1. Decided by the user with the agent (Opus 5.5 as caller). Real-run check (does the line appear only for real borderline candidates) is open in BACKLOG.

## Edges

- related: [domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)
- related: [domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28](domain_convention_texts_for_other_llms_live_in_reference_conventions_and_point_do_not_copy_2026_11_28.md)
