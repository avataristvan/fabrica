type: pattern
topic: general
perspective: agent
created: 1781307523.670864
cue: I am designing a workflow whose correctness rests on an agent or human habit instead of a hook or code gate.
---

Rule: Convention-only workflows degrade silently under time pressure — nothing enforces the loop except discipline. If the system gets less useful when the convention is skipped, the convention is load-bearing and should be enforced by tooling (hook, skill, lint), not policy.
When: Designing any system where correctness depends on a human or agent practice (commit rituals, review gates, reflection steps, [retro] blocks) rather than a code gate.
Why: Skipped steps accumulate invisibly; the degradation is self-reinforcing (sparse data -> weak injections -> less motivation to maintain the loop). ai-mem's own assessment of 2026-05-08 named convention fragility its primary operational risk: orchestrator-only writes, [retro] blocks, upward propagation and mem_dream were convention-enforced, not code-enforced, and mem_dream had no automatic trigger (cause not analysed; source [dev_stack_assessment_2026_05](../../../../../../docs/sources/dev_stack_assessment_2026_05.md); formerly the learning [anti_pattern_convention_fragility_ai_mem_2026_10_04](../learnings/anti_pattern_convention_fragility_ai_mem_2026_10_04.md), now superseded by this record).

Concrete instance: The Plan->Code->Reflect loop and ai-mem practices have no code enforcement. A skipped Reflect step means learnings are lost permanently. The system's value is directly proportional to loop adherence. The answer taken since: hooks enforce THAT a ritual happens, roles decide HOW ([domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)); a duty belongs in a hook or skill, not in a learning ([pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18](../../architecture/decisions/pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md)); a rule that must hold before an action belongs in CLAUDE.md ([pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05](../../workflow/decisions/pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05.md)).

## Edges

- supersedes: [anti_pattern_convention_fragility_ai_mem_2026_10_04](../learnings/anti_pattern_convention_fragility_ai_mem_2026_10_04.md)
- related: [pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18](../../architecture/decisions/pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05](../../workflow/decisions/pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
