type: learning
topic: plugin
perspective: the-coder
created: 1795885525.642909
cue: You run mem lint in a linked git worktree to check a new doc or record you just wrote there.
---

Observed: In a linked worktree `mem lint` lints the main checkout (a worktree counts as its main checkout), so a new doc in the worktree is not checked. The coder checked the experiment doc by calling `ai_mem.docs_lint.check_experiment` directly.
Cause: Area resolution maps a linked worktree to its main checkout (fabrica CLAUDE.md, Map).
Evidence: chunk 3, merge e6abacf. A worktree-aware `mem lint` is in BACKLOG.
