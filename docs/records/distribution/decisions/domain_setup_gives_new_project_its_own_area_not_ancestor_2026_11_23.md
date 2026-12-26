type: domain
topic: distribution
perspective: user
created: 1795463110.367007
cue: I am running /fabrica:setup in a new subproject that has no docs/records yet and must choose the routing line
---

Decision: /fabrica:setup (part 2) checks with `mem context` whether the project root resolves to an ancestor area. If so it proposes `mkdir -p <project>/docs/records` and points the CLAUDE.md routing line at the project's own docs/records/, never at an ancestor's path. Sharing the ancestor (workspace) area stays possible when the user says so.
Why: Alternative weighed: let a new project share the ancestor area. Rejected, because the workspace root is the catch-all level that [domain_area_path_is_the_address_of_knowledge_2026_10_10](../../record-model/decisions/domain_area_path_is_the_address_of_knowledge_2026_10_10.md) rules out. Trigger: a setup run in a project without docs/records routed its CLAUDE.md to the workspace root's docs/records/. Decided by the user, implemented by the agent.
Scope: skills/setup/SKILL.md part 2 "Own area first" (uncommitted 2026-11-23). The archivist's write scope is unaffected ([domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)).

## Edges

- related: [domain_area_path_is_the_address_of_knowledge_2026_10_10](../../record-model/decisions/domain_area_path_is_the_address_of_knowledge_2026_10_10.md)
- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [learning_setup_own_area_held_in_eval_own_area_part_2026_11_23](../learnings/learning_setup_own_area_held_in_eval_own_area_part_2026_11_23.md)
