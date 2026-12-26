type: pattern
topic: record-model
perspective: agent
created: 1795981219.825571
cue: I am adding a content rule for records (a lint check) while --fix, mem link or the archivist also write links.
---

Rule: A rule restricting what a record may contain is enforced in every path that writes that content, not only in the lint check.
When: Adding a lint check on links or text; list the writers first (`--fix` bare-name linking, `_repoint_edges`, `_relink_section`, `mem link`, the archivist) and gate each.
Why: The standalone rule existed only as a check on existing links, while the bare-name linker chose targets across all areas and broke it; the repoint paths are still unchecked (open in BACKLOG.md).

## Edges

- derived_from: [learning_lint_fix_linked_names_the_standalone_check_flagged_2026_11_29](../../upkeep/learnings/learning_lint_fix_linked_names_the_standalone_check_flagged_2026_11_29.md)
