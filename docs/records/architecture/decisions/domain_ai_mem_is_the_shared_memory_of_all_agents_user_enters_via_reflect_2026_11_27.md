type: domain
topic: architecture
perspective: user
created: 1795817331.841873
cue: I am deciding where a lesson lives, or tempted to keep notes in Claude Code auto-memory instead of records.
---

Decision: ai-mem is the shared memory of the main session and of all (sub)agents, like a Bauhaus: one workshop all agents learn in. The user's own part enters through /reflect (Step 3 answers -> archivist, perspective: user) and comes back through the librarian. Consequence the user accepted as a question: Claude Code's own auto-memory folder (~/.claude/projects/.../memory/) is a parallel store; it should hold nothing of its own beyond a pointer to the records.
Why: One store that every role reads and writes through the same procedure; a second private store would split what agents learn.
Scope: all roles and projects using the plugin; /reflect, archivist, librarian. The accepted consequence about auto-memory is stated as an open question, not yet implemented.
Evidence: user decision, 2026-11-27.

## Edges

- related: [learning_organizational_not_personal_memory_2026_10_10](../learnings/learning_organizational_not_personal_memory_2026_10_10.md)
