type: domain
topic: architecture
created: 1789245885.249158
cue: mem-dream aborts with "exit status 1", or a model alias or tag no longer resolves
---

Decision (fixed 2026-09-12, still in force in `ai_mem/application/dream_memory.py`, used by `mem-dream --area`): (1) `MODELS` holds unversioned aliases, `{"haiku": "haiku", "sonnet": "sonnet"}` (verified live against the real CLI), never versioned tags: no date to maintain, no bit-rot. (2) The `claude` CLI call does not use `check=True`; on a non-zero return code it raises a RuntimeError carrying the model, the exit code and stderr/stdout (or "(no output)"), and `dream_cli` prints it, so a failure shows its real cause instead of just the exit code.
Why: For causes and observation see [learning_dream_failure_hid_cause_stale_model_tag_2026_09_12](../learnings/learning_dream_failure_hid_cause_stale_model_tag_2026_09_12.md) (outdated versioned model tag as a bit-rot risk; swallowed stderr as a diagnostic blocker). The general rule: a wrapper around a subprocess must surface the child's stderr, and a pinned model identifier must be an alias.
Scope: mem-dream (the MCP handler that originally lacked the try/except is gone with the MCP server).

## Edges

- derived_from: [learning_dream_failure_hid_cause_stale_model_tag_2026_09_12](../learnings/learning_dream_failure_hid_cause_stale_model_tag_2026_09_12.md)
