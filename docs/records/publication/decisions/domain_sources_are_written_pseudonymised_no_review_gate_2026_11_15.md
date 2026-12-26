type: domain
topic: publication
perspective: user
created: 1794772844.075771
cue: I am about to write or commit a docs/sources file, or to keep one gitignored until the user has reviewed it.
---

Decision: Sources (docs/sources/) are pseudonymised or anonymised as written; personal data never goes into a source. No gate of the kind "the user reviews before commit" or "gitignored until released" is relied on to make a source safe.
Why: The user (2026-11-15) rarely or never reviews sources before commit, at most skims them, so such a gate protects nothing; the source has to be safe as written. This resolves a conflict: docs/reference/record-format.md (section Sources) says sources with private matter stay gitignored until the user releases them, while the old chunk plan said there is no ignore mechanism and the user reviews each source. Internal working material (plans, target pictures, raw streams) may still stay local through .git/info/exclude; that is a decision about the material, not a review gate for sources.
Scope: every area's docs/sources/. Refines [domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13](domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13.md) and [domain_internal_material_judged_by_content_and_references_2026_10_31](domain_internal_material_judged_by_content_and_references_2026_10_31.md); contradicts neither.

## Edges

- related: [domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13](domain_records_public_pseudonymised_internal_material_stays_local_2026_10_13.md)
- related: [domain_internal_material_judged_by_content_and_references_2026_10_31](domain_internal_material_judged_by_content_and_references_2026_10_31.md)
