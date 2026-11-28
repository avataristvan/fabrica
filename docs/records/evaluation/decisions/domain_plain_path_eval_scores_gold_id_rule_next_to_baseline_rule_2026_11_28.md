type: domain
topic: evaluation
perspective: agent
created: 1795885505.312789
cue: You are scoring a comparison of two reading paths (librarian vs plain reading) or reaching for score.py's baseline rule.
---

Decision: The plain-path vs librarian measurement scores with a gold-id rule (a plain-path arm passes at >= 80 % of the librarian's majority hits with no carrier miss), reported next to score.py's baseline rule.
Why: The baseline rule measures regression of one librarian against its own earlier result, not equivalence of two reading paths; only gold ids per question can say whether the plain path finds what the librarian finds.
Scope: docs/experiments/plain-path-vs-librarian and score.py's gold mode.
Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md) (pass rule, fixed before measuring); gold mode merged in ae3f527.

## Edges

- related: [domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28](domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28.md)
