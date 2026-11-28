type: learning
topic: evaluation
perspective: agent
created: 1795885497.93175
cue: You are deciding whether the librarian stays core, designing a cheaper plain reading path, or sizing a measurement of either.
---

Observed: In the stopped plain-path pilot (n = 1 per arm), a plain-path run cost about 0.5-0.9M total tokens (cache reads included), 2-3.5x a librarian call (about 257k total). In the asking session's own context the order reverses: the librarian costs the asker about 1.5k tokens, the plain path all of its reading. The planned 105 slots needed about 60M tokens, more than one 5-hour window. Indicative only.
Cause: The plain path reads INDEX files and cue lines of the whole chain (about 48k tokens before any record is opened) in the main context, and each turn rereads the cache; the librarian does this in a subagent.
Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md), sections Runs and Result.

## Edges

- related: [learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27](../../architecture/learnings/learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27.md)
- related: [learning_rate_limit_crash_voids_resumable_eval_run_under_never_rerun_rule_2026_11_28](learning_rate_limit_crash_voids_resumable_eval_run_under_never_rerun_rule_2026_11_28.md)
- related: [domain_librarian_stays_core_reading_procedure_is_fallback_for_llms_without_subagents_2026_11_28](../../architecture/decisions/domain_librarian_stays_core_reading_procedure_is_fallback_for_llms_without_subagents_2026_11_28.md)
