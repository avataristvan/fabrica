type: domain
topic: handoff
perspective: user
created: 1791788120.855459
cue: I am designing or changing how the anchor-lint agent checks a coder against its decisions and todos
---

Decision: ai-mem ships `anchor-lint`, an own agent for the linting part of a review: one verdict per anchor (held / violated / not applicable), the anchor list copied verbatim from the caller's chunk entry. The caller passes the what; the agent fixes the how. It runs beside the standard code reviewer, which stays unchanged.
Why: The standard reviewer keeps its job and format (external agents are never edited, no foreign output format). Distance: the coder never judges the anchors itself.
Scope: the `anchor-lint` agent (agents/anchor-lint.md). It goes live once a user record gives it a yardstick for what counts as a good review. How a team's review step uses it is knowledge of the user's environment and lives outside ai-mem.

## Edges

- related: [domain_librarian_at_review_handoff_2026_10_10](../../recall/decisions/domain_librarian_at_review_handoff_2026_10_10.md)
- related: [domain_agents_learn_environment_never_edit_external_2026_10_11](../../distribution/decisions/domain_agents_learn_environment_never_edit_external_2026_10_11.md)
- related: [domain_anchor_lint_reads_the_cue_list_itself_even_when_passed_a_librarian_answer_2026_12_23](../../recall/decisions/domain_anchor_lint_reads_the_cue_list_itself_even_when_passed_a_librarian_answer_2026_12_23.md)
