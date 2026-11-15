type: domain
topic: workflow
perspective: user
created: 1794774083.7425
cue: You are about to write hypotheses, runs or results of a debugging or driver investigation into a handoff.
---

Decision: Experiments live at docs/experiments/<slug>/README.md with frontmatter question/status/date (setup from running on, a Result at done); statuses planned -> running -> done (frozen). Records link them in the body as evidence, not as edge targets; `mem lint` checks the frontmatter and that links resolve.
Why: Debugging and driver work rest on data; hypotheses, runs and results had no place and stayed in handoffs.
Scope: Gap: a done experiment changed later is not checked yet (BACKLOG line exists).
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md (P2); reference/documentation_map.md.

## Edges

- derived_from: [domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15](domain_documentation_map_one_place_one_lifecycle_per_kind_of_content_2026_11_15.md)
