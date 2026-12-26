type: learning
topic: evaluation
perspective: the-coder
created: 1795791460.476494
cue: I test a SubagentStop hook through claude -p --plugin-dir and see no hook event or systemMessage.
---

Observed: In three `claude -p --plugin-dir <worktree>` runs the stream-json output showed only SessionStart hook events, no SubagentStop hook event and no systemMessage.
Cause: Refuted 2026-11-28: with `--include-hook-events` and `--debug=hooks` SubagentStop fires and is visible under `--plugin-dir`; the smoke runs most likely lacked the flag (inferred). See [learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28](learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28.md). Until then this record misled the pruning pass into planning a trace log.
Evidence: chunk 2 smoke runs of librarian_status (merge 7892b3f); [hook-firing-visibility](../../../experiments/hook-firing-visibility/README.md); compare [learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05](../../distribution/learnings/learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05.md).

## Edges

- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](../../recall/decisions/domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
- related: [learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05](../../distribution/learnings/learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05.md)
- related: [learning_subagentstop_fires_for_nested_subagents_2026_10_11](../../handoff/learnings/learning_subagentstop_fires_for_nested_subagents_2026_10_11.md)
- related: [learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28](learning_include_hook_events_and_debug_hooks_show_hook_firing_in_claude_p_2026_11_28.md)
