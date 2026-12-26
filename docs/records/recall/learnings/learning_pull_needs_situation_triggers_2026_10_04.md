type: learning
topic: recall
perspective: user
created: 1791138589.146879
---

Observed: In the Navigator's experience ranking and push brought misdirected noise into the context. Pull works, but only if it happens in specific situations. The Navigator's guesses for good situations are review, bugfixing, possibly while coding, and possibly sometimes as operator. Records beat ChromaDB because they become part of a repo's or project's documentation. The Navigator sees ai-mem on the way to a good Claude Code plugin.
Cause: A stored entry has no relevance of its own; it becomes relevant in a situation. A score computed without the situation cannot tell signal from noise ([eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md)), and a push fires regardless of the situation.
Evidence: the Navigator's statement in /reflect 2026-10-04; [eval_pull_gap_test_2026_09_20](../../evaluation/learnings/eval_pull_gap_test_2026_09_20.md); [learning_context_load_after_pull_switch_2026_10_04](../../evaluation/learnings/learning_context_load_after_pull_switch_2026_10_04.md).

pseudonymised for publication, 2026-10-11

## Edges

- confirms: [pattern_triggers_beat_storage_and_ranking](../decisions/pattern_triggers_beat_storage_and_ranking.md)
- confirms: [domain_records_model_replaces_chroma_2026_10_04](../../record-model/decisions/domain_records_model_replaces_chroma_2026_10_04.md)
