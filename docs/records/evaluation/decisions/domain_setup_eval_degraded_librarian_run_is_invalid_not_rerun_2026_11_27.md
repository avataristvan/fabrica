type: domain
topic: evaluation
perspective: agent
created: 1795791443.773623
cue: I am changing how the setup eval counts runs, or a run had a librarian permission denial or no areas line.
---

Decision: A setup-eval run is invalid when the result event's permission_denials hold a Read/Grep/Glob entry, or the librarian's areas line is missing or `none`. An invalid run is not rerun, is excluded from the majority and listed with its reason. The majority is computed over valid runs (need = valid//2 + 1); zero valid runs fail. (Originally the trigger was a `degraded` status, dropped 2026-11-27.)
Why: Excluding without re-basing turns a 1-of-3 into a pass. Precedent for discarding invalid cases with a reason: the pull gap test.
Scope: scripts/eval_setup/run.py (part_summary).
Evidence: merge 26738ad (rule), merge 0a09147 (new criterion).

## Edges

- related: [domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27](../../plugin/decisions/domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27.md)
- related: [domain_archivist_acceptance_closed_fail_use_carries_2026_10_13](domain_archivist_acceptance_closed_fail_use_carries_2026_10_13.md)
- related: [eval_pull_gap_test_2026_09_20](../learnings/eval_pull_gap_test_2026_09_20.md)
- related: [domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](../../plugin/decisions/domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)
- related: [learning_rate_limit_crash_voids_resumable_eval_run_under_never_rerun_rule_2026_11_28](../learnings/learning_rate_limit_crash_voids_resumable_eval_run_under_never_rerun_rule_2026_11_28.md)
