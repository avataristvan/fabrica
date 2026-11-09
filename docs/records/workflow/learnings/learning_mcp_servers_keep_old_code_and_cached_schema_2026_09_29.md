type: learning
topic: workflow
created: 1790678885.521196
valid_until: 1794256677.134973
---

Observed: After a change to the persistence layer (record layout docs/records, commit d7d465b), three ai_mem.server processes from different sessions kept running with old code; every mem_add through them would have written files in the old flat layout. After a session restart a new server process was indeed running (start time after the commit, server.py contains `area` and `derived_from`), but the tool schema shown by Claude Code (ToolSearch) still showed the old schema without the `area` parameter and without `derived_from` in the mem_link enum.
Cause: MCP servers load the code only at start and are started per session; the tool schema is cached on the client side, independently of the restarted server process (exact cache mechanism not investigated). The observation 'one server process per session' holds for the CLI client; for the desktop app it is unverified and may differ.
Evidence: pgrep -af ai_mem.server on the four server processes, ps lstart vs. git log; migration f4e5122 therefore ran via the Python API.

## Edges

- contradicts: [pattern_blindtest_methodik](../../evaluation/decisions/pattern_blindtest_methodik.md)
- superseded_by: [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../architecture/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)
