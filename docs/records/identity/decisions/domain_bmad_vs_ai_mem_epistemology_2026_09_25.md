type: domain
topic: identity
perspective: user
created: 1790364318.133604
cue: You are comparing Fabrica with BMAD, spec-driven development or ADRs, or asking whether a choice changes the method or only storage.
---

Decision: Planning artifacts (BMAD, spec-driven development), decision records (ADR-style) and the practice that keeps them alive are three layers, not competing frameworks. Fabrica's own contribution is the third layer. The third layer serves the project-leading developer: the user, who carries the project across sessions. The records help the user and the agents alike to judge correctly. The agents' judgment about plans and decisions matures through the records instead of starting over in every cycle (the junior->senior effect, docs/sources/epistemology_framework.md), so a new session reaches the context it needs without the user supplying it again. Context is pulled, not pushed: SessionStart prints a pointer, and the librarian is asked on demand. Knowledge matures through confirms/supersedes edges. BMAD, spec-driven development and ADRs deliver artifacts at a point in time, and none of them has that lifecycle.

Why: BMAD solves context loss within a pipeline but has no feedback loop across sessions. ADRs are the closest match to a domain record and are git-native. So layers 1 and 2 stay git-native text, and layer 3 works on that text rather than on its own copy.

Rule that follows: For every architecture choice, ask "Does this change the method or only the storage?"

Evidence (user testimony, 2026-11-10): The records have already kept the user from wrong decisions, because the agent could intervene based on them. They have also helped the agent itself.

Open: The retrieval trigger. An agent has to look things up, and no storage format changes that. See [pattern_triggers_beat_storage_and_ranking](../../recall/decisions/pattern_triggers_beat_storage_and_ranking.md).

History: Two devil's-advocate objections from 2026-09-25 are settled. Team distribution is solved by records in each repo. The clash between confidence and immutable ADRs went away when confidence was dropped ([domain_drop_confidence_for_evidence_and_librarian_2026_09_26](../../recall/decisions/domain_drop_confidence_for_evidence_and_librarian_2026_09_26.md)).

## Edges

- related: [domain_superseded_flag_not_hide_2026_09_20](../../recall/decisions/domain_superseded_flag_not_hide_2026_09_20.md)
- related: [domain_fabrica_practice_not_process_pattern_language_2026_10_14](domain_fabrica_practice_not_process_pattern_language_2026_10_14.md)
- related: [domain_fabrica_kinship_with_kaizen_2026_10_14](domain_fabrica_kinship_with_kaizen_2026_10_14.md)
