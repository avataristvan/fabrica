type: pattern
topic: workflow
perspective: user
created: 1794267581.728963
cue: You are about to add a line to CLAUDE.md, or wonder why a rule is missing from it.
---

Rule: Keep CLAUDE.md as small as possible. A line goes in only if it must act before an action (retrieval would come too late, e.g. the pytest exit-code gate, the worktree base) or if the fact exists nowhere else. Cut whatever an agent or skill description (always in context), a reference doc or the global CLAUDE.md already says.
When: Proposing a CLAUDE.md line (archivist, /fabrica:setup), or wondering why a rule is missing from CLAUDE.md.
Why: The workspace librarian section duplicated the librarian agent's own description, model included, and was removed; fabrica/CLAUDE.md went from 1292 to 705 words, and it still listed a source status that had been abolished. Refines [pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05](../../workflow/decisions/pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05.md): pre-action rules stay, everything else goes. Evidence: commit 543f780 (fabrica/CLAUDE.md).

## Edges

- related: [pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05](pattern_pre_action_rules_go_to_claude_md_cue_names_the_moment_2026_11_05.md)
