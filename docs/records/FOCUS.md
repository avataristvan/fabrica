Fabrica 0.1.0: the method (docs/fabrica/) and the plugin fabrica@fabrica that implements it (memory part ai-mem: package ai_mem, command mem). The repository is in a presentable state: README with a runnable quick start, glossary, English-only agent texts. Handoffs and plans are state, never sources ([domain_handoffs_and_plans_are_never_sources_2026_11_15](records/decisions/domain_handoffs_and_plans_are_never_sources_2026_11_15.md)).

Now: Fabrica for LLMs across instances and for other LLMs (no dependence on Claude Code features where a convention suffices; [domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27](architecture/decisions/domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27.md)):
- Carry out the pruning pass's decided rows ([docs/plans/pruning-pass/brief.md](../plans/pruning-pass/brief.md)) with a new chunk plan: retro_check's block and focus_gate's deny become reminders (the hooks keep firing; the conventions in [reference/conventions.md](../../reference/conventions.md) and handoff-protocol stay); in the same plan, align the reflect skill's [retro] template with handoff-protocol §3 and fix handoff-protocol's stale anchor-lint path.

Next:
- README for the first impression: the problem first, then the practice, the plugin and the honest measurement report ([domain_public_face_experience_report_not_launch_2026_10_24](architecture/decisions/domain_public_face_experience_report_not_launch_2026_10_24.md)).
- Keep docs/explanation/how-fabrica-built-itself.md current when a new chain is worth showing.

Committed, awaiting a real run: the Observed/Cause rule and the short archivist interim report ([pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24](architecture/decisions/pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24.md), [pattern_archivist_report_is_an_interim_message_2026_10_24](architecture/decisions/pattern_archivist_report_is_an_interim_message_2026_10_24.md)); the archivist's `searched:` line (one line per candidate, no "none" lines, edges counted).

Rules that hold: pseudonymise in place, paths area-relative, `<workspace>` in docs and fixtures, no person named in ids or bodies. Push is the user's; local-only tags and branches are never pushed.

Backlog: BACKLOG.md.
