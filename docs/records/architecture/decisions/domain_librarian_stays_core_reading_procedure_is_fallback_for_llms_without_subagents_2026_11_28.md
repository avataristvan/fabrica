type: domain
topic: architecture
perspective: user
created: 1795890330.51272
cue: I wonder whether to replace librarian calls with direct reading, or whether the librarian is optional in Fabrica.
---

Decision: The librarian stays the core of Fabrica; the reading procedure (reference/navigating_records.md) is its documented fallback for LLMs without subagents. The plain-path measurement is sufficient as it stands (105 planned runs were already large; the pilot was stopped).
Why: In the pilot a plain-path run cost about 0.5-0.9M tokens, all in the reader's own context, against about 1.5k for the asker with the librarian. The user's distrust was about an invisible filter; that is addressed by making the filter visible (see the Considered-not-used decision), not by reading oneself.
Scope: whole plugin; the BACKLOG item "Settle whether the librarian is the core" is closed by this. Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md).

## Edges

- derived_from: [learning_plain_path_costs_more_total_tokens_than_librarian_call_pilot_2026_11_28](../../evaluation/learnings/learning_plain_path_costs_more_total_tokens_than_librarian_call_pilot_2026_11_28.md)
- related: [domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28](../../plugin/decisions/domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28.md)
