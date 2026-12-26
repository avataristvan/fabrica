type: domain
topic: integration
perspective: user
created: 1795818084.135089
cue: I am filling record_candidates in a [retro] block and have findings about mem doctor, hooks or the Fabrica wiring.
---

Decision: `record_candidates` in `[retro]` blocks carry project knowledge only. Findings about the Fabrica setup, `mem doctor` or wiring are not candidates of the project; they go to the fabrica area or the setup skill.
Why: User correction (2026-11-23, found in another project's auto-memory): setup findings in a project's candidates put plugin knowledge into the wrong area. Checked 2026-11-27: skills/reflect/SKILL.md, skills/handoff-protocol/SKILL.md and skills/setup/SKILL.md do not say this (setup even routes the doctor's record findings into record_candidates), so the rule is only in this record.
Scope: all roles that write a [retro] block. Open for the caller: the reflect and handoff-protocol skills could state it, and setup's own record_candidates line may need a different target.
Evidence: user correction, 2026-11-23.
