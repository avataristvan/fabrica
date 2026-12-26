type: anti-pattern
topic: evaluation
created: 1790700222.841447
valid_until: 1794256676.075588
---

Tried: Setting `env: {AI_MEM_PATH: /tmp/blind}` in the MCP server entry of `~/.claude.json` to run a blind test without the real DB.
Failed because: The `env` parameter applies only to the MCP server subprocess. Hooks (`ai_mem.hook`, `ai_mem.userprompt_hook`, `ai_mem.posttool_hook`) inherit the system environment from Claude Code -- they read the real DB path ([learning_hooks_do_not_inherit_mcp_env_2026_07_03](../../distribution/learnings/learning_hooks_do_not_inherit_mcp_env_2026_07_03.md)). In addition it was observed that Claude Code reuses the MCP server process after a session restart, so env changes only took effect after a complete restart of the app -- in which client this was observed is not recorded; [learning_mcp_servers_keep_old_code_and_cached_schema_2026_09_29](../../distribution/learnings/learning_mcp_servers_keep_old_code_and_cached_schema_2026_09_29.md) saw a new server process per session in the CLI (process reuse is therefore client-dependent or unverified).
Instead: Prefix the hook commands themselves with AI_MEM_PATH and restart completely -- see [pattern_blindtest_methodik](pattern_blindtest_methodik.md).

## Edges

- related: [learning_hooks_do_not_inherit_mcp_env_2026_07_03](../../distribution/learnings/learning_hooks_do_not_inherit_mcp_env_2026_07_03.md)
- related: [pattern_blindtest_methodik](pattern_blindtest_methodik.md)
- superseded_by: [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../distribution/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)
