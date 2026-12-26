type: learning
topic: upkeep
perspective: agent
created: 1795981219.042135
cue: I change how mem lint --fix links bare names, or a bare name in a standalone area stays unlinked.
---

Observed: In a standalone area, `mem lint --fix` linked a bare record name in prose to a target outside the area's subtree, and the next `mem lint` flagged that link as `standalone-link` with 0 fixable. The fixer and the checker contradicted each other. Reported by the briefing-interviewer session (5 records affected there).
Cause: The linker's target lookup (`_unique_holder_ref`) scans all areas up to the outermost ancestor and knew nothing of the standalone marker; the rule existed only as a check. Backed by the failing test below.
Evidence: ai_mem/records_lint.py `_prose_target`; tests/test_records_lint.py::test_fix_in_standalone_area_links_bare_names_only_within_its_subtree (fails without the fix); full suite 708/708; uncommitted when written. Fix: in a standalone area a bare name whose target lies outside the subtree stays plain text, and `mem lint` reports neither bare-id nor standalone-link for it; names inside the area or a child area are still linked.

## Edges

- related: [domain_standalone_area_marker_file_2026_11_29](../../record-model/decisions/domain_standalone_area_marker_file_2026_11_29.md)
- related: [pattern_content_rule_for_records_is_enforced_in_every_writer_2026_11_29](../../record-model/decisions/pattern_content_rule_for_records_is_enforced_in_every_writer_2026_11_29.md)
