type: domain
topic: record-model
perspective: user
created: 1795980641.797587
cue: I am setting up an area that must not depend on its parent or siblings, or wonder why lint flags an upward link.
---

Decision: An area opts in to being standalone with a marker file `docs/records/STANDALONE.md` next to INDEX.md (any content; a sentence of why is enough; a reserved name, not a record). In such an area `mem lint` and `mem doctor` report every link that leaves the area's subtree as `standalone-link`: `## Edges` links, superseded_by, body links and older frontmatter `<rel>:<id>` edges. Links up into a parent area and sideways into a sibling are flagged; links down into a child area stay allowed, because knowledge that spans projects lives in the parent area and the parent may link down. The archivist knows the marker and sets no such links.
Why: A project that should stand on its own lost edges a later archivist run could set again, because the rule existed only as a record and nothing checked it. A marker file, not a field in FOCUS or INDEX: FOCUS is overwritten state and INDEX is generated. Opt-in keeps the default (home plus ancestors may be linked) unchanged. Requested by the user via a peer session.
Scope: Marked areas only. Narrows [domain_records_never_reference_another_project_2026_11_29](domain_records_never_reference_another_project_2026_11_29.md) and [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md), which allow ancestor links.
Evidence: ai_mem/records_lint.py (is_standalone, _check_standalone); tests/test_records_lint.py (standalone tests); docs/reference/record-format.md; agents/archivist.md (Write scope).

## Edges

- related: [domain_records_never_reference_another_project_2026_11_29](domain_records_never_reference_another_project_2026_11_29.md)
- related: [domain_archivist_writes_home_and_ancestors_only_2026_10_23](../../integration/decisions/domain_archivist_writes_home_and_ancestors_only_2026_10_23.md)
- related: [learning_lint_fix_linked_names_the_standalone_check_flagged_2026_11_29](../../upkeep/learnings/learning_lint_fix_linked_names_the_standalone_check_flagged_2026_11_29.md)
