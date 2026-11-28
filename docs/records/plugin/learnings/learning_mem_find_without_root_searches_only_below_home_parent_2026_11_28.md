type: learning
topic: plugin
perspective: the-coder
created: 1795885524.80725
cue: You check gold or edge ids with mem find and a record in the workspace root area is reported MISSING.
---

Observed: `mem find` without `--root` searches only from the home area's parent downward, so an id that lives in the root area above is reported MISSING.
Cause: The search root defaults to the home area's parent (seen in the eval gold check; the code was not read).
Evidence: chunk 3, merge e6abacf. Instead: pass `--root <workspace root>` or keep the gold in the subtree. Chain-wide `mem find` is in BACKLOG.

## Edges

- related: [learning_mem_lint_in_linked_worktree_lints_main_checkout_2026_11_28](learning_mem_lint_in_linked_worktree_lints_main_checkout_2026_11_28.md)
