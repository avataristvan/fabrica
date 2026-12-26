type: domain
topic: evaluation
perspective: agent
created: 1795885506.20454
cue: You are building or running an eval where the tested agent could read the answer key (questions, gold ids, earlier streams, plan copies).
---

Decision: Eval arms run in a neutral scratch cwd with read-deny rules on everything that holds answers during the run (scripts/, docs/experiments/, docs/plans/, handoffs, earlier run data, .claude/worktrees/ plan copies), Grep results (match and context lines) are checked as well as arguments, and every tool_use path is checked after the fact: a run that touched a denied path is invalid, not rerun.
Why: [pattern_eval_artifacts_outside_agent_readable_corpus](pattern_eval_artifacts_outside_agent_readable_corpus.md) was "not implemented, no tooling"; this is the first tooling. Deny rules alone are not enough: a Grep can surface answers in match lines, and plan copies sit in worktrees.
Scope: eval harnesses, first used by the plain-path runner (chunk 2, merge e5eb69b).
Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md), section Arms.

## Edges

- derived_from: [pattern_eval_artifacts_outside_agent_readable_corpus](pattern_eval_artifacts_outside_agent_readable_corpus.md)
- related: [learning_eval_resume_in_another_folder_changed_what_agents_saw_2026_12_23](../learnings/learning_eval_resume_in_another_folder_changed_what_agents_saw_2026_12_23.md)
