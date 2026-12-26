type: domain
topic: evaluation
perspective: user
created: 1795464940.596137
cue: I am writing or changing an eval or check that needs a realistic team, agent or config as fixture.
---

Decision: Evals ship their own fixtures and read nothing from the user's ~/.claude or from another plugin. scripts/eval_setup/run.py now uses a synthetic feature-team.md (plan / chunk start / review boundaries next to a role table and rules); the --dev-team option is gone.
Why: The eval copied ~/.claude/commands/dev-team.md; once the dev-team became its own plugin the file vanished and the eval aborted before any run (it would never have run for another user either). Alternative weighed: repoint --dev-team to the dev-team plugin's skills/dev-team/SKILL.md; the user rejected it because Fabrica should be agent- and plugin-agnostic.
Scope: Every eval and check script in this repo; evidence commit bf325a8 (scripts/eval_setup/run.py, README.md).

## Edges

- related: [learning_setup_own_area_held_in_eval_own_area_part_2026_11_23](../../distribution/learnings/learning_setup_own_area_held_in_eval_own_area_part_2026_11_23.md)
