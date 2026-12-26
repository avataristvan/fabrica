type: learning
topic: recall
perspective: the-coder
created: 1791756536.806818
cue: I rely on the librarian prompt alone to keep it inside docs/records, docs/reference and docs/sources.
---

Observed: Three times the librarian touched files outside its permitted scope (docs/records, docs/reference, docs/sources). (1) 2026-10-12: it read plan and handoff files. (2) Again 2026-10-12: it matched plan and handoff files by grep, declared them openly and did not use them. (3) 2026-10-24: it ran one Grep into docs/fabrica/ and reported it itself. After the scope rule existed (agents/librarian.md "Scope your reads"), it also held once: the librarian called the chunk plan "not readable under my scope" (2026-10-13).
Cause: Nothing limits its search to those folders; its tools are Read/Grep/Glob over the whole tree. Scope is enforced only by the prompt, and the declaration of a stray read is the librarian's own discipline.
Evidence: [learning_librarian_files_only_eval_chunk3_2026_10_11](../../evaluation/learnings/learning_librarian_files_only_eval_chunk3_2026_10_11.md), todo_librarian_scope_and_relied_on_parser_2026_10_11; the librarian's self-report of 2026-10-24. Merged from learning_librarian_matched_out_of_scope_files_again_2026_10_12 (deleted, covered) and [learning_librarian_grepped_outside_scope_again_2026_10_24](learning_librarian_grepped_outside_scope_again_2026_10_24.md) (superseded). Whether to harden the scope beyond the prompt is open (BACKLOG).

## Edges

- confirms: [learning_librarian_files_only_eval_chunk3_2026_10_11](../../evaluation/learnings/learning_librarian_files_only_eval_chunk3_2026_10_11.md)
- supersedes: [learning_librarian_grepped_outside_scope_again_2026_10_24](learning_librarian_grepped_outside_scope_again_2026_10_24.md)
