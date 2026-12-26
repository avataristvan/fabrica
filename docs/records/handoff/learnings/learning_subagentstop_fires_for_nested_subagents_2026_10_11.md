type: learning
topic: handoff
perspective: the-coder
created: 1791738289.748743
cue: I am designing a role check or retro check that must hold across subagent spawn levels (a subagent spawning subagents)
---

Observed: SubagentStop fires for nested subagents too. On 2026-10-11 an Explore agent spawned by the-coder produced its own SubagentStop event with agent_type Explore and the same session_id as its parent.
Cause: The harness emits SubagentStop per subagent, regardless of who spawned it. So a hook can check every level directly.
Evidence: observed in a live session (probe transcript not kept); ai_mem/hooks/retro_check.py checks each stop directly. Consequence: the fallback planned for the check (a reviewer_records_consulted field in the-coder's retro) is not needed.

## Edges

- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27](../../evaluation/learnings/learning_claude_p_plugin_dir_runs_showed_no_subagentstop_event_unconfirmed_2026_11_27.md)
