Fabrica 0.1.0: the method (docs/fabrica/) and the plugin fabrica@fabrica that implements it (memory part ai-mem: package ai_mem, command mem). The repository is in a presentable state: README with a runnable quick start, glossary, English-only agent texts. Handoffs and plans are state, never sources ([domain_handoffs_and_plans_are_never_sources_2026_11_15](records/decisions/domain_handoffs_and_plans_are_never_sources_2026_11_15.md)).

Now: Fabrica for LLMs across instances and for other LLMs (no dependence on Claude Code features where a convention suffices; [domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27](architecture/decisions/domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27.md)), in this order; briefing: [handoff-2026-11-28](../handoff-2026-11-28.md):
- Measure the plain path against the librarian: reading INDEX.md and the cues of the chain upward directly vs. a librarian call, on 5–10 real questions from the record history (answer quality, time, tokens). An LLM without subagents only has the plain path.
- A pruning pass (plan docs/plans/pruning-pass/; a hook trace log only if a hook's firing is in doubt and `claude --debug` does not show it): for every mechanism that runs on its own at a boundary, and every format another LLM must produce, the observed failure it prevents, and whether it is Claude-Code-bound or pure convention; mechanisms without an observed failure are proposed for removal, the user decides.

Next:
- README for the first impression: the problem first, then the practice, the plugin and the honest measurement report ([domain_public_face_experience_report_not_launch_2026_10_24](architecture/decisions/domain_public_face_experience_report_not_launch_2026_10_24.md)).
- Keep docs/explanation/how-fabrica-built-itself.md current when a new chain is worth showing.

Committed, awaiting a real run: the Observed/Cause rule and the short archivist interim report ([pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24](architecture/decisions/pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24.md), [pattern_archivist_report_is_an_interim_message_2026_10_24](architecture/decisions/pattern_archivist_report_is_an_interim_message_2026_10_24.md)); the archivist's `searched:` line (one line per candidate, no "none" lines, edges counted).

Rules that hold: pseudonymise in place, paths area-relative, `<workspace>` in docs and fixtures, no person named in ids or bodies. Push is the user's; local-only tags and branches are never pushed.

Backlog: BACKLOG.md.
