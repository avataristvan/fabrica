type: learning
topic: integration
perspective: agent
created: 1795463111.750321
cue: I rely on the archivist to find an existing record in another area before it drops or writes a candidate
---

Observed: In an archivist test run, step 3 searched only the home area (its own `searched:` line said "workspace root area's records"), although step 3 demands every area of the map. The report template now asks for "searched: <n> of <m> areas; left out: <area> -- <reason>" so the gap shows; this is not enforced.
Cause: Not analysed; the template change makes the gap visible, it does not prevent it. Cause open.
Evidence: agents/archivist.md Report template (uncommitted 2026-11-23); archivist test run 2026-11-23. Backlog line "The archivist looks for duplicates of a candidate in other areas" is the open work.

## Edges

- related: [domain_archivist_write_threshold_2026_10_19](../decisions/domain_archivist_write_threshold_2026_10_19.md)
- related: [learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28](../../handoff/learnings/learning_recorded_failures_for_retro_check_and_focus_gate_hit_the_hook_not_a_skip_2026_11_28.md)
