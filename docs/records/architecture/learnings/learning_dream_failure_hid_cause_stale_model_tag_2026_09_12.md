type: learning
topic: architecture
created: 1790678547.177738
cue: mem-dream aborts with only "exit status 1", or a model alias or tag no longer resolves
---

Observed: `mem_dream(collection="repo.ai-mem")` (then the MCP tool, now `mem-dream --area`) failed with only: "Command '['claude', '--print', '--model', 'claude-sonnet-4-6']' returned non-zero exit status 1." and no hint why. A manual `claude --print --model claude-sonnet-4-6` with a trivial prompt still ran (exit 0): the CLI still resolved the old tag.
Cause 1 (real and stale, not proven to be THE trigger of this failure): `dream_memory.py` had `"sonnet": "claude-sonnet-4-6"` hard-wired, an outdated versioned model tag. Bit-rot risk: whenever a tag is retired, the dream breaks silently.
Cause 2 (the diagnostic blocker): the CLI call used `subprocess.run(..., capture_output=True, check=True)`. `check=True` raises `CalledProcessError`, whose `str()` is only "returned non-zero exit status N"; stderr/stdout, where the claude CLI's real error lives (auth error, rate limit, prompt too large), was never read.
Evidence: manual reproduction with exit 0 (both aliases verified against the real CLI); no tests depended on the old values. Fix and its current state: [fix_dream_stale_model_id_and_swallowed_stderr_2026_09_12](../decisions/fix_dream_stale_model_id_and_swallowed_stderr_2026_09_12.md).
