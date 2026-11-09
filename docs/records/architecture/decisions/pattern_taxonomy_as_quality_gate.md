type: pattern
topic: architecture
created: 1779228062.47625
---

Rule: The type taxonomy is the quality-control mechanism, not score thresholds: what may be written, and what a reader is warned about, is decided by the entry's type, never by a similarity or confidence score.
When: Designing new record types or new hook paths.
Why: A missed anti-pattern warning is worse than a false alarm, so warnings are separated from context that appears only when relevant. This kept the system useful from day one without noise.
History: the principle was born in the UserPromptSubmit hook, which fired anti-pattern and dilemma entries unconditionally and gated context injection by score (thresholds 0.58 / 0.62); that hook was retired 2026-09-13 and the `dilemma` type no longer exists. Today the gate is a write gate: `mem add` rejects types without a record file.

## Edges

- related: [domain_direction_judgment_over_scores_2026_09_20](domain_direction_judgment_over_scores_2026_09_20.md)
- related: [learning_consequence_knowledge_claim_weakened_by_fabrica_measurement_2026_11_08](../../../../../../ideas/docs/records/general/learnings/learning_consequence_knowledge_claim_weakened_by_fabrica_measurement_2026_11_08.md)
