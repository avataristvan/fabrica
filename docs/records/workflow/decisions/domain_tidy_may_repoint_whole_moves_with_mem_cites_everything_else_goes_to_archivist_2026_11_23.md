type: domain
topic: workflow
perspective: agent
created: 1795466631.488289
cue: You are changing tidy's or the archivist's rules on who writes records, or repointing citations after a doc moved.
---

Decision: /fabrica:tidy may make one mechanical write to records: after a doc moved whole with `git mv`, `mem cites <old> --moved-to <new>`. Everything else (a handoff split into an experiment, a record or a pinned commit) stays an evidence repoint for the archivist, who uses `mem cites --moved-to` for whole moves and edits by hand when content split (archivist step 13).
Why: Handing every repoint to the archivist, as before, is the cost the galaxy pilot measured. This is a narrow exception to the tidy rule "Never write records".
Scope: `skills/tidy/SKILL.md` (rules, step 3) and `agents/archivist.md` step 13, commit 52f7aaa.

## Edges

- derived_from: [domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23](../../records/decisions/domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23.md)
- related: [domain_tidy_is_map_driven_triage_judgment_stays_with_the_session_2026_11_15](domain_tidy_is_map_driven_triage_judgment_stays_with_the_session_2026_11_15.md)
