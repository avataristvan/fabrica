type: learning
topic: evaluation
perspective: agent
created: 1798024914.916064
cue: I am resuming or rerunning an agent eval that works in copies of a repo, or choosing where its run folders live.
---

Observed: The seniority measurement was paused after 55 of 96 runs and resumed with its run folders in another place: first a temporary folder, then a folder inside the real repository. Claude Code also reads instruction files from parent folders, the repository's CLAUDE.local.md names records that were answers to tasks (as it stands on 2026-12-23), and the sandbox restricted writing, not reading. Two runs typed a record id they had not listed or searched, and two A0 runs read decisions outside their own copy. Nothing in the harness reported the change.
Cause: Inferred, not logged: run folders below the real repository inherited its CLAUDE.md and CLAUDE.local.md from the parent folders.
Instead: Keep eval run folders outside any repository for the whole run, including a resume; restrict reading as well as writing; store the init event so that loaded instruction files can be seen; treat a jump in results between repeats as a warning sign.
Scope: eval harnesses that start coding agents in copies of a repo.
Evidence: [what-we-measured](../../../explanation/what-we-measured.md), section 5, correction of 2026-12-23 (recount by two agents, Claude and Gemini); harness scripts/eval_seniority/run.py.

## Edges

- derived_from: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md)
- related: [domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28](../decisions/domain_eval_arms_run_in_neutral_cwd_with_deny_rules_and_invalid_check_2026_11_28.md)
- confirms: [pattern_eval_artifacts_outside_agent_readable_corpus](../decisions/pattern_eval_artifacts_outside_agent_readable_corpus.md)
