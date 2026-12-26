type: domain
topic: record-model
perspective: user
created: 1796501712.929199
cue: You are writing the evidence of a record candidate and reach for a commit sha, or are closing a plan or handoff before a push.
---

Decision: A record cites no commit sha the remote does not have as evidence. It cites the file or test; the record's own git history shows when it was written. This holds for pinned <sha>:<path> citations of closed plans and handoffs too: if the pinned commit is unpushed, a squash kills the pin (a plan added and deleted inside the squashed range vanishes), so the record's text must carry its reason by itself, and evidence that must last is frozen as a source.
Why: A squash before the push orphans an unpushed sha. A field report relayed by another session (not verified) adds that two records cited the wrong chunk sha, from candidates written at the end of a run.
Scope: Record candidates and records from the moment they are written, not only at a cleanup before a squash; closing plans and handoffs.
Evidence: skills/reflect/SKILL.md Step 6; docs/reference/record-format.md "Sources"; reference/documentation_map.md.

## Edges

- derived_from: [learning_history_rewrite_orphans_commit_hashes_cited_in_records_2026_11_05](../learnings/learning_history_rewrite_orphans_commit_hashes_cited_in_records_2026_11_05.md)
- related: [pattern_cite_file_or_test_not_unpushed_sha_before_squash_2026_10_13](pattern_cite_file_or_test_not_unpushed_sha_before_squash_2026_10_13.md)
- related: [domain_handoffs_and_plans_are_never_sources_2026_11_15](domain_handoffs_and_plans_are_never_sources_2026_11_15.md)
