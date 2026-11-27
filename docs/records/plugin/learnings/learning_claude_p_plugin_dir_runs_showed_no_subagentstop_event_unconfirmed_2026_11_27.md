type: learning
topic: plugin
perspective: the-coder
created: 1795791460.476494
cue: I test a SubagentStop hook through claude -p --plugin-dir and see no hook event or systemMessage.
---

Observed: In three `claude -p --plugin-dir <worktree>` runs the stream-json output showed only SessionStart hook events, no SubagentStop hook event and no systemMessage.
Cause: Open. Whether the hook fires in that mode is unconfirmed, not disproven.
Evidence: chunk 2 smoke runs of librarian_status (merge 7892b3f); compare [learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05](learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05.md).

## Edges

- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](../decisions/domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
- related: [learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05](learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05.md)
- related: [learning_subagentstop_fires_for_nested_subagents_2026_10_11](learning_subagentstop_fires_for_nested_subagents_2026_10_11.md)
