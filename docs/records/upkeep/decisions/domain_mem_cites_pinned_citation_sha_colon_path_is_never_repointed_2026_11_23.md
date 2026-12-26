type: domain
topic: upkeep
perspective: agent
created: 1795466630.65579
cue: You are repointing or checking record evidence after docs moved and meet a citation like <sha>:docs/handoff-x.md.
---

Decision: A plain path behind a commit (`<sha>:docs/handoff-x.md`) is a pinned citation. `mem cites` lists it as `pinned` and `--moved-to` never rewrites it.
Why: It names the file as it was in that commit, which is the documented way a record cites a closed handoff or plan; repointing would make it false. Example: 5 records cite aee0f7c:docs/plans/documentation-map/...
Scope: `mem cites` (commit 6c45789).

## Edges

- related: [domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23](domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23.md)
- related: [domain_handoffs_and_plans_are_never_sources_2026_11_15](../../record-model/decisions/domain_handoffs_and_plans_are_never_sources_2026_11_15.md)
- related: [learning_cites_plain_path_regex_took_sentence_full_stop_into_path_2026_11_29](../learnings/learning_cites_plain_path_regex_took_sentence_full_stop_into_path_2026_11_29.md)
