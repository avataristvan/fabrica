type: domain
topic: recall
perspective: agent
created: 1798309745.138241
cue: You write or shorten the prompt of an agent on a small model, or it skips a step that its instructions name.
---

Decision: For an agent on a small model (the librarian), the steps it must not skip stand in the opening of its prompt, concrete, checkable and with example paths; which records matter stays its own judgment. Here: the INDEX.md search of every area in the chain is the second step, and the answer is 1-3 sentences plus one line per record.
Why: The user asked for guardrails that are neither too open nor too tight. In 56 real haiku runs the steps in the opening were followed almost always (56 of 56, 55 of 55), a step inside the long procedure in full in only 26 of 56. In 24 comparison runs the new text raised cited expected records from 14 to 32 of 39 and full INDEX coverage from 3 to 12 of 12 runs, at equal cost.
Scope: agents/librarian.md and its reading procedure; tests/test_librarian_status_contract.py pins the second step. Limits: four questions, one model, expected records chosen towards ones without a cue, changes not tested one by one, so that the INDEX step carries the gain is an inference. An unsearched INDEX in real runs may also have been a deliberate choice after good cues.
Evidence: docs/experiments/librarian-instruction-order/README.md.

## Edges

- confirms: [learning_agent_reads_file_named_in_its_own_first_step_skips_one_named_only_in_a_reference_2026_12_23](../../../../../../docs/records/workflow/learnings/learning_agent_reads_file_named_in_its_own_first_step_skips_one_named_only_in_a_reference_2026_12_23.md)
- related: [domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28](domain_librarian_answers_show_filtering_considered_not_used_line_and_marked_inference_2026_11_28.md)
- related: [learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05](../../evaluation/learnings/learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05.md)
- related: [learning_librarian_skipped_ancestor_chain_after_reload_2026_11_28](../learnings/learning_librarian_skipped_ancestor_chain_after_reload_2026_11_28.md)
