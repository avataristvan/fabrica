type: learning
topic: evaluation
perspective: agent
created: 1795885498.950468
cue: You write a resumable eval runner that never reruns invalid runs, or a run hit the API rate limit midway.
---

Observed: In the full plain-path run the account's 5-hour limit hit after 14 valid control runs; the other 91 slots were recorded `crashed` with the limit message as result text, so every plain-path arm ended with zero valid runs.
Cause: The runner's rule "an invalid run is never rerun" also covered the crash, so one limit hit voided every remaining slot. The runner did not tell a rate limit from a crash.
Evidence: [plain-path-vs-librarian](../../../experiments/plain-path-vs-librarian/README.md), section Runs. Instead: the runner must detect the limit, stop, and record nothing for the unrun slots.

## Edges

- related: [domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md)
