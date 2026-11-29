type: learning
topic: records
perspective: agent
created: 1795961613.874622
cue: mem cites --moved-to finds nothing for a handoff citation that mem lint still flags as handoff-cited.
---

Observed: In a tidy/repoint run `mem cites --moved-to` reported nothing while `mem lint` still flagged the same handoff citation. A citation ending a sentence (a path "docs/handoff-<date>.md" followed by a full stop) resolved in `mem cites` to the file name plus ".", and missed; lint's handoff regex stops at ".md". Lint does not flag correctly pinned forms (`sha:docs/...`, also in backticks, ** or parentheses); it does flag "sha: docs/..." (space after the colon) and a commit named separately. That is the likely origin of a reported pinned false positive, which was not reproduced.
Cause: The plain-path regex (`_PLAIN` in path_citations.py) let the last path segment end in ".", so the sentence's full stop became part of the path. Backed by the failing test; fixed so the last segment no longer ends in ".".
Evidence: ai_mem/infrastructure/path_citations.py `_PLAIN`; tests/infrastructure/test_path_citations.py::test_plain_path_ending_a_sentence_is_found_without_the_full_stop. Resolves the open cause of a learning on the same two tools written in a sibling area (evidence there).

## Edges

- related: [domain_mem_cites_pinned_citation_sha_colon_path_is_never_repointed_2026_11_23](../decisions/domain_mem_cites_pinned_citation_sha_colon_path_is_never_repointed_2026_11_23.md)
- related: [domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23](../decisions/domain_mem_cites_lists_and_repoints_path_citations_instead_of_grep_2026_11_23.md)
