type: learning
topic: distribution
perspective: agent
created: 1795464941.338537
cue: I am deciding whether to trust that /fabrica:setup gives a new subproject its own area.
---

Observed: In eval_setup's new own_area part (sonnet, 3/3), in a project without docs/records below an area, setup proposed `mkdir -p shop-api/docs/records`, created it after approval, and the routing line named `docs/records/`, not the ancestor. The other parts (teams, claude_md, doctor) passed 3/3 each, ~/.claude unchanged. haiku not run.
Cause: The setup step "own area first" holds under sonnet.
Evidence: commit bf325a8; eval run 2026-11-23 (sonnet, 3 repeats).

## Edges

- confirms: [domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23](../decisions/domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23.md)
- related: [domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23](../../evaluation/decisions/domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23.md)
