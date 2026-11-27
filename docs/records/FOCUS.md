Fabrica 0.1.0: the method (docs/fabrica/) and the plugin fabrica@fabrica that implements it (memory part ai-mem: package ai_mem, command mem). The repository is in a presentable state: README with a runnable quick start, glossary, English-only agent texts. Handoffs and plans are state, never sources ([domain_handoffs_and_plans_are_never_sources_2026_11_15](records/decisions/domain_handoffs_and_plans_are_never_sources_2026_11_15.md)).

Now: the rollout the galaxy pilot produced (plugin pull, /fabrica:setup update, /fabrica:tidy) for the remaining areas (ai-architecture, briefing-interviewer, …); tidy repoints moved docs with `mem cites --moved-to` instead of grep, so its first real run there is also the test of that command. The documentation map is done; its decisions are records ([domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15](workflow/decisions/domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15.md)).

Next:
- Ratify or reverse the two decisions taken while the user was away in the librarian status line work: the degraded notice is user-visible only, and degraded covers only the librarian's own read scope (both records say ratification is pending).
- README for the first impression: the problem first, then the practice, the plugin and the honest measurement report ([domain_public_face_experience_report_not_launch_2026_10_24](architecture/decisions/domain_public_face_experience_report_not_launch_2026_10_24.md)).
- Keep docs/explanation/how-fabrica-built-itself.md current when a new chain is worth showing.

Committed, awaiting a real run: the Observed/Cause rule and the short archivist interim report ([pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24](architecture/decisions/pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24.md), [pattern_archivist_report_is_an_interim_message_2026_10_24](architecture/decisions/pattern_archivist_report_is_an_interim_message_2026_10_24.md)); the archivist's `searched:` line (one line per candidate, no "none" lines, edges counted).

Rules that hold: pseudonymise in place, paths area-relative, `<workspace>` in docs and fixtures, no person named in ids or bodies. Push is the user's; local-only tags and branches are never pushed.

Backlog: BACKLOG.md.
