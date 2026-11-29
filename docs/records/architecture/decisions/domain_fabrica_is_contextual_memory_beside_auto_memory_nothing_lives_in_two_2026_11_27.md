type: domain
topic: architecture
perspective: user
created: 1795818083.420581
cue: I am about to save a note, preference or lesson and must pick between auto-memory, a record or CLAUDE.md.
---

Decision: Fabrica is the contextual memory in addition to Claude Code's standard auto-memory, not a replacement. Auto-memory (~/.claude/projects/<project>/memory/) holds who the user is and how we work together: small, always loaded, collaboration preferences and private context (model-tier preference, ask before disrupting a live device connection, keystore off-limits in one project). Fabrica records hold what was decided or learned at a place, with its reason and rejected alternatives: large, bound to an area, read at boundaries by the librarian. CLAUDE.md holds what is true now and where to ask. Nothing lives in two of them.
Why: The three stores age and are read differently. An audit of 49 auto-memory files (2026-11-27) found 16 already covered by records or CLAUDE.md and 9 stale (ChromaDB/MCP era): the duplication this rule prevents. The agent proposed the split; the user set the direction ("Fabrica is the contextual memory in addition to your standard memory").
Scope: all projects using the plugin; replaces the "auto-memory holds only a pointer" consequence of the shared-memory record.
Evidence: user decision, 2026-11-27; audit of the auto-memory files the same day.

## Edges

- related: [domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27](domain_ai_mem_is_the_shared_memory_of_all_agents_user_enters_via_reflect_2026_11_27.md)
