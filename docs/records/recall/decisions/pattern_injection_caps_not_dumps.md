type: pattern
topic: recall
created: 1785501516.412131
cue: I am adding or re-enabling an automatic injection of memory into sessions, prompts or tool calls
---

Rule: Every automatic memory injection point must have a fixed cap and a quality gate, never scale with the collection's size, and be judged by frequency times size: where it fires (once per session, every prompt, every Edit/Write) matters as much as how much it injects. Growth in entry count must never translate into growth in per-session token cost.
When: Designing, extending or reintroducing any hook injection point (a push of memory content), or proposing a new session-start read moment.
Why: Capped designs cost the same at 77 or 770 entries (e.g. the-coder's session-start read returned exactly 2 hits whatever the collection size), whereas an uncapped or high-frequency push dominates the footprint: a doctor scan over 50 transcripts found a PreToolUse push on 348 Edit/Write calls injecting ~67.6k tokens, ~92% of ai-mem's whole footprint (mostly the-coder subagents; conjecture, not proven per call), and UserPromptSubmit fired up to 4 queries on every message. The linear-scaling cost that remained was mem-dream, which sends the whole collection to the consolidation prompt. Status: no automatic injection point is active any more (SessionStart prints a pointer, no content; push hooks and the Chroma stack are gone, see [domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12](../../distribution/decisions/domain_cutover_removed_mcp_server_and_chroma_stack_2026_10_12.md)); the rule is the guard for any push that gets reintroduced. Evidence: [learning_pretool_push_dominated_context_footprint_2026_09_12](../learnings/learning_pretool_push_dominated_context_footprint_2026_09_12.md), [learning_autoinject_disable_never_took_effect_2026_09_13](../learnings/learning_autoinject_disable_never_took_effect_2026_09_13.md).

## Edges

- derived_from: [learning_pretool_push_dominated_context_footprint_2026_09_12](../learnings/learning_pretool_push_dominated_context_footprint_2026_09_12.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../handoff/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
