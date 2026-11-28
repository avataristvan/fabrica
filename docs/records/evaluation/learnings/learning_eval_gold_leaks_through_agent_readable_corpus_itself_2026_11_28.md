type: learning
topic: evaluation
perspective: reviewer
created: 1795885497.042029
cue: You mine eval questions and gold ids from real sessions and wonder which paths the tested agent must be denied.
---

Observed: In review of the plain-path eval, gold mined from real sessions was found to leak through the agent-readable corpus itself (docs/sources quoting retros with records_consulted), not only through scripts/ or plans. Separately, docs/records/evaluation/ is still not on the arms' deny list although the pattern warns about gold leaking there.
Cause: The gold's origin (planner librarian answers, handoff conclusions) is quoted wherever it was once retro-reported; deny rules must cover where each question came from. Backed by the tech-lead review of the runner; not tested by a run.
Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md); extends [pattern_eval_artifacts_outside_agent_readable_corpus](../decisions/pattern_eval_artifacts_outside_agent_readable_corpus.md).

## Edges

- confirms: [pattern_eval_artifacts_outside_agent_readable_corpus](../decisions/pattern_eval_artifacts_outside_agent_readable_corpus.md)
- related: [domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28](../decisions/domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28.md)
