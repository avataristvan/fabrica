type: learning
topic: distribution
perspective: the-coder
created: 1791833917.45286
cue: I am writing or evaluating a plugin skill and wonder which model it runs under
---

Observed: A plugin skill's `model:` frontmatter is honored (Claude Code 2.1.x). A probe skill with `model: haiku` ran entirely on haiku under `--model sonnet`; the control without `model:` used sonnet. `ai-mem:setup` deliberately sets no `model:`, so this judgment skill runs under the user's session model.
Cause: The skill's own `model:` overrides the session model; absent it, the session model applies.
Rule for evals: run a skill's eval with the model it actually runs under (its `model:`, or the narrowest session model it should work under).
Evidence: the probe runs; scripts/eval_setup/.

## Edges

- related: [learning_plugin_mechanics_verified_claude_2_1_296_2026_10_12](learning_plugin_mechanics_verified_claude_2_1_296_2026_10_12.md)
