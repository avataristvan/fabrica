type: learning
topic: evaluation
perspective: reviewer
created: 1795817330.610618
cue: I am relying on permission_denials in the setup eval result event to detect a denied read inside the librarian subagent.
---

Observed: The setup eval reads permission_denials only from the main session's result event. Whether a denial that happens inside the librarian subagent shows up in that event has not been checked against a real denied run.
Cause: Open. Not tested; the invalid-run criterion rests on the assumption that it does.
Evidence: scripts/eval_setup/run.py; criterion in [domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md). To close: run the eval with a deliberately denied read and look at the event.

## Edges

- related: [domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md)
