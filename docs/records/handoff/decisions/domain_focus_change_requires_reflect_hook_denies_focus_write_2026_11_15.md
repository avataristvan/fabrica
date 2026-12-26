type: domain
topic: handoff
perspective: user
created: 1794774087.711178
valid_until: 1795885545.49047
cue: You are about to edit FOCUS.md, or wondering why a FOCUS.md write was denied.
---

Decision: A focus change means a reflect, without exception: a PreToolUse hook denies a Write/Edit of docs/records/FOCUS.md unless /fabrica:reflect ran in this session since FOCUS.md was last written. Detection uses session-keyed marker files (UserPromptExpansion for a typed reflect, PostToolUse Skill for a model-invoked one), not transcript parsing.
Why: A reflect with nothing new takes a minute; an exception for small edits dilutes the rule. Accepted gap: Bash writes bypass it; doctor's "Not concluded" catches them.
Scope: FOCUS.md only.
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P5c).

## Edges

- related: [domain_doctor_docs_and_not_concluded_sections_detect_skipped_reflect_2026_11_15](../../upkeep/decisions/domain_doctor_docs_and_not_concluded_sections_detect_skipped_reflect_2026_11_15.md)
- related: [learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05](../../distribution/learnings/learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05.md)
- related: [learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22](../learnings/learning_focus_gate_denies_second_focus_write_after_reflect_2026_11_22.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
- superseded_by: [domain_focus_gate_reminds_instead_of_denying_2026_11_28](domain_focus_gate_reminds_instead_of_denying_2026_11_28.md)
