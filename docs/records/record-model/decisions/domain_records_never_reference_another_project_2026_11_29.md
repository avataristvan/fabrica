type: domain
topic: record-model
perspective: user
created: 1795973999.630338
cue: I am an archivist or writer about to link, cite or mention a record, path, project or commit that lives in a sibling or lower project.
---

Decision: Records never reference another project, neither linked nor mentioned: no edge, back-reference or body link to or from a sibling or lower area, no record id, path, project or session name of theirs, and no commit hash that does not exist in the area's own repo. A case from another project is described generically ("a sibling area", "evidence in a sibling area"); a related record there is only reported to the caller. Areas above the home area may still be linked.
Why: User, 2026-11-29: never references to other projects, neither mentions nor links; foreign hashes "have nothing to do with the active repo". The reason beyond that was not stated; inference by the agent, not confirmed: fabrica is public and the other projects are private.
Scope: Archivist and every hand-written record. Carried out 2026-11-29: rule in agents/archivist.md (Write scope, steps 8 and 9), 16 links and the mentions in 36+25 records removed, foreign hashes dropped, one source renamed neutrally. Narrows [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md): its exception "back-references allowed in any direction" no longer holds for sibling or lower areas.
Evidence: agents/archivist.md; commits 73877ef, 16e507d, e404a7a.

## Edges

- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [domain_standalone_area_marker_file_2026_11_29](domain_standalone_area_marker_file_2026_11_29.md)
