type: learning
topic: distribution
perspective: agent
created: 1795464942.088957
cue: I am patching an agent or skill of the installed fabrica plugin clone to get unblocked.
---

Observed: An uncommitted local fix in the installed plugin clone (~/.local/share/fabrica-plugin, origin = the local fabrica repo) made `git pull` abort, so plugin updates silently stopped arriving. The fix (archivist may run read-only grep over Bash when the Grep tool is missing) was taken into the repo and the clone reset to it. Fixes belong in the repo, never in the installed clone.
Cause: A dirty clone blocks the pull that is the release step.
Evidence: commit abaca2c.

## Edges

- related: [domain_plugin_loads_from_a_clone_pull_is_the_release_step_2026_11_05](../decisions/domain_plugin_loads_from_a_clone_pull_is_the_release_step_2026_11_05.md)
