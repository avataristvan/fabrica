type: domain
topic: recall
perspective: agent
created: 1797985865.550455
cue: You change what anchor-lint reads, or want it to rely on the librarian answer it was passed.
---

Decision: anchor-lint does not ask the librarian again when it was passed an answer, but it reads the area's CUES.md (else INDEX.md) itself and opens every record that could apply. The user approved the first version, which only dropped the second librarian call.
Why: With only that version and an incomplete answer, Gemini's flash model missed one of three violations it had found before. With its own look at the cue list all three were found in 8 of 8 runs on Claude and 2 of 2 on Gemini, with no librarian call.
Scope: the anchor-lint agent. Evidence: reference/checking_anchors.md, agents/anchor-lint.md.

## Edges

- derived_from: [learning_agent_given_another_agents_lookup_answer_still_needs_its_own_look_at_the_cues_2026_12_23](../../../../../../docs/records/workflow/learnings/learning_agent_given_another_agents_lookup_answer_still_needs_its_own_look_at_the_cues_2026_12_23.md)
- related: [domain_review_is_skill_with_anchor_lint_agent_2026_10_12](../../handoff/decisions/domain_review_is_skill_with_anchor_lint_agent_2026_10_12.md)
