type: learning
topic: plugin
perspective: agent
created: 1795379904.184475
cue: You want to update FOCUS.md after a reflect already ran in this session, or the focus gate denied a FOCUS.md Edit.
---

Observed: On 2026-11-22 the PreToolUse:Edit hook denied an Edit of docs/records/FOCUS.md ("A focus change goes through /fabrica:reflect: run it first") although /fabrica:reflect had already run earlier in the same session and a Write to FOCUS.md during that reflect had succeeded. A second reflect later in the session allowed a Write again. Items finished after the first reflect stayed in FOCUS.md until the next reflect.
Cause: Open, not tested. The agent's reading: the recorded rule is "reflect ran in this session since FOCUS.md was last written", so the reflect's own FOCUS.md write may have used up the reflect marker, making the denial the rule working as written, not a Write/Edit difference. The decision's short form "no reflect has started in the session" would then be imprecise. Alternative: the hook treats Write and Edit differently. Check the hook condition against the decision.
Evidence: session 2026-11-22 (hook error text); rule in [domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15](../decisions/domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15.md).

## Edges

- related: [domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15](../decisions/domain_focus_change_requires_reflect_hook_denies_focus_write_2026_11_15.md)
- related: [domain_focus_gate_reminds_instead_of_denying_2026_11_28](../decisions/domain_focus_gate_reminds_instead_of_denying_2026_11_28.md)
