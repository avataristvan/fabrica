type: domain
topic: architecture
perspective: user
created: 1795817333.089656
cue: I am choosing the area of a record: agent or Claude Code behaviour, plugin design, generic coding know-how, or a project-specific topic.
---

Decision: Area model. (a) Agents' own experience (how agents, subagents, hooks, worktrees and Claude Code behave) lives in the workspace root area. (b) A plugin's own design decisions live in the plugin's repo area (dev-team plugin design -> ai-architecture/dev-team); dev-team usage knowledge goes to the root ([domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28](domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28.md)). (c) Coding know-how (e.g. Python lessons) lives by language/stack, not by role. (d) Android environment, business-card, fp6sense and dist-ai get their own areas; their records move there out of the root and ai-architecture. (e) The workspace root holds only what pays off in all projects.
Why: A read-only evaluation (2026-11-27) found only 26 of 56 root records meet "all projects"; about 40 agent-experience records sit in ai-architecture/docs/records/general where agents in looper/WokTuna never reach them; ai-architecture/dev-team holds no plugin-design record. Settles the conflict between the role-area pattern and the archivist scope rule, which already placed agent records at the root.
Scope: area choice for every candidate. The moves themselves happen in a workspace-root session, not in the fabrica area. Consequence, settled 2026-11-28: the librarian reads the whole chain upward on every question ([domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md)).
Evidence: user decision, 2026-11-27.

## Edges

- supersedes: [pattern_generic_coding_knowledge_goes_to_the_role_area_2026_11_10](../../workflow/decisions/pattern_generic_coding_knowledge_goes_to_the_role_area_2026_11_10.md)
- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [domain_area_path_is_the_address_of_knowledge_2026_10_10](domain_area_path_is_the_address_of_knowledge_2026_10_10.md)
- related: [learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27](../learnings/learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27.md)
- related: [domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28](domain_librarian_reads_whole_ancestor_chain_not_siblings_2026_11_28.md)
- related: [domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28](domain_dev_team_usage_knowledge_lives_in_workspace_root_2026_11_28.md)
