type: learning
topic: evaluation
perspective: agent
created: 1792876751.636788
cue: Someone claims that learnings or the whole record carry more than decisions alone, as ADR practice assumes.
---

Observed: In the seniority measurement the whole record (A2) was not better than decisions alone (A1). Dead ends avoided (score 2) on D1-D6 per repeat: A1 (decisions only) 3/3/3, A2 (whole record) 2/2/4; A0 1/1/3; A3 4/4/5 (confounded, reported only).
Cause: Not established. Consistent with [eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md) (records are read in only 11 of 24 runs), but the measurement does not separate the two.
Evidence: score strings in [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md) (computed from them; no earlier record stated this comparison); docs/explanation/what-we-measured.md (commit b954cc4).

Correction, 2026-12-23 (recount of the raw runs by two agents, Claude and Gemini): 41 of the 96 runs are contaminated (part of repeat 2 and all of repeat 3 ran inside the real repository, details in [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md)). Repeat 1 is the only complete clean repeat (A1 3 of 6, A2 2 of 6), so the comparison of A1 with A2 rests on little clean data. The "11 of 24" breaks down by where the reason was, see [eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md).

## Edges

- derived_from: [eval_seniority_main_run_result_2026_10_18](eval_seniority_main_run_result_2026_10_18.md)
- related: [domain_fabrica_seniority_from_the_record_2026_10_14](../../identity/decisions/domain_fabrica_seniority_from_the_record_2026_10_14.md)
- related: [eval_seniority_available_not_used_confirms_pull_gap_2026_10_18](eval_seniority_available_not_used_confirms_pull_gap_2026_10_18.md)
