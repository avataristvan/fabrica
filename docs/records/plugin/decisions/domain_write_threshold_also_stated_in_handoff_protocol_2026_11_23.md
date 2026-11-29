type: domain
topic: plugin
perspective: user
created: 1795463112.413206
cue: I am filling record_candidates in a [retro] block and wonder what belongs there
---

Decision: The write threshold (not derivable, would surprise; a decision needs a weighed alternative) is also stated at the source, in skills/handoff-protocol/SKILL.md next to record_candidates, plus: what was done, what is next and ideas for another project are not candidates. Doctor findings are deliberately not excluded.
Why: The user feared records turning into a general logbook; a retro in another project put session state, a next step and another project's idea into record_candidates, and the filter sat only at the archivist. Alternative weighed: also exclude doctor findings; rejected because setup part 3 and [domain_doctor_diagnoses_ritual_erosion_2026_10_10](../../architecture/decisions/domain_doctor_diagnoses_ritual_erosion_2026_10_10.md) send them to the archivist for repair.
Scope: skills/handoff-protocol/SKILL.md line 42 (uncommitted 2026-11-23); builds on [domain_archivist_write_threshold_2026_10_19](../../architecture/decisions/domain_archivist_write_threshold_2026_10_19.md).

## Edges

- related: [domain_archivist_write_threshold_2026_10_19](../../architecture/decisions/domain_archivist_write_threshold_2026_10_19.md)
- related: [domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27](domain_librarian_status_reaction_rule_lives_once_in_handoff_protocol_2026_11_27.md)
