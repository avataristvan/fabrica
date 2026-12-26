type: learning
topic: distribution
perspective: agent
created: 1795463111.120077
cue: I am writing a rule about how Fabrica itself works that runs in other projects must obey
---

Observed: From an area outside fabrica (the workspace root, for another project's setup), neither the setup run nor the archivist found the recorded rule about areas; both claimed it was recorded nowhere. The rule lives only in fabrica's records, and for other users fabrica is a plugin whose records are not in their workspace at all.
Cause: Agent's inference, not tested: rules about how Fabrica works are invisible to retrieval outside the fabrica area, so they must travel in the skill or agent text that applies them. Cause open.
Evidence: a setup [retro] from another project ("whether sub-projects get their own records ... is recorded nowhere", records_consulted: none; evidence in that project); archivist test run 2026-11-23 with area /home/istvan/workspace returned the same claim as an open question.

## Edges

- related: [domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23](../decisions/domain_setup_gives_new_project_its_own_area_not_ancestor_2026_11_23.md)
