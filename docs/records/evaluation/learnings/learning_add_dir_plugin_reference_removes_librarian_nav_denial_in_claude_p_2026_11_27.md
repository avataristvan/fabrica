type: learning
topic: evaluation
perspective: the-coder
created: 1795791461.058646
cue: The librarian is denied its navigation reference in a claude -p --plugin-dir eval run.
---

Observed: Under `claude -p --plugin-dir`, `--add-dir <plugin>/reference` removes the librarian's nav-reference denial (smoke runs confirmed). Everyday installed sessions need no permission change.
Cause: Confirms the diagnosis of the earlier record (non-interactive run reading the plugin root from outside the cwd) and adds the eval remedy.
Evidence: chunk 3 smoke runs (merge 26738ad).

## Edges

- confirms: [learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12](../../recall/learnings/learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12.md)
