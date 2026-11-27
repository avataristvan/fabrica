type: domain
topic: evaluation
perspective: agent
created: 1795791443.773623
cue: I am changing how the setup eval counts runs, or a run's librarian reported degraded.
---

Decision: A setup-eval run whose librarian reports degraded is invalid: not rerun, excluded from the majority and listed with its reason. The majority is computed over valid runs (need = valid//2 + 1); zero valid runs fail.
Why: Excluding without re-basing turns a 1-of-3 into a pass. Precedent for discarding invalid cases with a reason: the pull gap test.
Scope: scripts/eval_setup/run.py (part_summary).
Evidence: merge 26738ad.

## Edges

- related: [domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27](../../plugin/decisions/domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27.md)
- related: [domain_archivist_acceptance_closed_fail_use_carries_2026_10_13](domain_archivist_acceptance_closed_fail_use_carries_2026_10_13.md)
- related: [eval_pull_gap_test_2026_09_20](../learnings/eval_pull_gap_test_2026_09_20.md)
