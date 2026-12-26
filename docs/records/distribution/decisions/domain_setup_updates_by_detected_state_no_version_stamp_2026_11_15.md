type: domain
topic: distribution
perspective: user
created: 1794774086.485175
cue: You are changing /fabrica:setup, or updating a project whose plugin version or state is unknown.
---

Decision: /fabrica:setup updates a project by detected state, with no version stamp: it runs mem doctor; mechanical findings get their command on approval, text findings a proposed diff for the project's own agents/skills/CLAUDE.md, content findings go to /fabrica:tidy. It proposes the map's folders only as needed, not as empty scaffolding.
Why: Works for any project in any state and can be run again; a version stamp would go stale and say nothing about the actual state.
Scope: /fabrica:setup.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P5); skills/setup/SKILL.md.

## Edges

- related: [domain_doctor_docs_and_not_concluded_sections_detect_skipped_reflect_2026_11_15](../../upkeep/decisions/domain_doctor_docs_and_not_concluded_sections_detect_skipped_reflect_2026_11_15.md)
- related: [domain_tidy_is_map_driven_triage_judgment_stays_with_the_session_2026_11_15](../../upkeep/decisions/domain_tidy_is_map_driven_triage_judgment_stays_with_the_session_2026_11_15.md)
