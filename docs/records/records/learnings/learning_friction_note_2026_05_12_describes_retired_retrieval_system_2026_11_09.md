type: learning
topic: records
perspective: agent
created: 1794255666.940926
cue: You find the 2026-05 friction note on cold start, ranker confidence and anti-pattern timing and wonder whether it still applies.
---

Observed: The source [friction-and-research](../../../sources/friction-and-research.md) (agent-perspective friction, 2026-05-12) is about the retired Chroma/MLP-ranker system: UserPromptSubmit cold start, ranker-confidence signal, session delta, contradiction detection on mem_add, 1-hop traversal budget. Its three "Done" items were hook and server code that no longer exist.
Cause: The system it describes was replaced (see [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../architecture/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)). Judged by the archivist after reading the whole file on 2026-11-09: no conclusion about the current file-based system holds from it. Its one durable point, timing (the right information before a mistake, anti-patterns at planning time rather than after the edit), is carried by the boundary pulls of the handoff protocol and [pattern_prospective_plan_validation](../../general/decisions/pattern_prospective_plan_validation.md); the open research questions (prospective-memory recall, traversal depth) were never pursued.
Evidence: docs/sources/friction-and-research.md

## Edges

- related: [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../architecture/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)
