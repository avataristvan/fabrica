type: pattern
topic: workflow
perspective: user
created: 1794267582.45139
valid_until: 1795817333.955983
cue: A candidate is generic coding know-how (mocking, patching, logging) rather than about Fabrica itself.
---

Rule: General coding knowledge does not belong in the fabrica area; it goes to the area of the role that uses it (the-coder: ai-architecture/dev-team/docs/records). When a record is moved or renamed, links inside the moving area are corrected; references from other projects are deleted, not kept.
When: Deciding the area of a candidate that is generic coding know-how (Python patchability, mocking pitfalls, logging delayed outcomes).
Why: Five such records sat in the fabrica area and were moved to dev-team. Evidence: dev-team commit 3517a48; fabrica commit 543f780.

## Edges

- superseded_by: [domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27](../../architecture/decisions/domain_area_model_agent_experience_at_root_plugin_design_in_plugin_area_stack_by_language_2026_11_27.md)
