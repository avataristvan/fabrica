type: domain
topic: handoff
perspective: agent
created: 1795891590.840831
cue: You change focus_gate, or wonder why a second FOCUS.md write in a session gets no reminder after one reflect.
---

Decision: focus_gate reminds after the write: PostToolUse `Write|Edit` returns `additionalContext` naming /fabrica:reflect, and the write stands. Its PreToolUse and Stop registrations are gone. The reflect marker means "a reflect started in this session" and no write consumes it, so one reflect silences the reminder for every later FOCUS.md write in that session (accepted trade-off). Markers older than 7 days are pruned when a new reflect is marked.
Why: A non-deny PreToolUse output needs an allow (which skips the permission prompt) or an unverified field. The Stop re-arm caused the only recorded false positive. Alternative weighed and rejected: PreToolUse additionalContext plus the Stop re-arm.
Scope: ai_mem/hooks/focus_gate.py, hooks/hooks.json, tests/hooks/test_focus_gate.py (merge 5a08509). Carries out the user decision named below. Verified live 2026-11-29: the additionalContext reached the model after an Edit of FOCUS.md, see [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md).

## Edges

- derived_from: [domain_focus_gate_reminds_instead_of_denying_2026_11_28](domain_focus_gate_reminds_instead_of_denying_2026_11_28.md)
- fixes: [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](../learnings/learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md)
- related: [learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29](../learnings/learning_live_probe_reminder_hooks_reach_their_channels_2026_11_29.md)
