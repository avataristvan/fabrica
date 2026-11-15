type: learning
topic: workflow
perspective: archivist
created: 1794267583.897669
cue: You are about to delete or supersede a record that other records cite.
---

Observed: `mem delete` does not stop on incoming edges or text links. Referrers must be unlinked first, one by one; afterwards only lint shows them (edge-dangling, now link-dead). The archivist doing the cleanup had no Grep/Glob and Bash allowed only `mem`, so it could not find text referrers; the main session had to search for them.
Cause: delete checks no referrers (observed); the archivist's tool grant lacks search (observed).
Evidence: this session's maintenance runs; BACKLOG lines on mem delete and the archivist's tool grant. Related: [learning_lint_checked_only_edges_not_text_links_2026_11_10](../../workflow/learnings/learning_lint_checked_only_edges_not_text_links_2026_11_10.md).

## Edges

- related: [learning_lint_checked_only_edges_not_text_links_2026_11_10](learning_lint_checked_only_edges_not_text_links_2026_11_10.md)
