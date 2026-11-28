type: learning
topic: plugin
perspective: reviewer
created: 1795891592.538781
cue: You write or review a doc line saying "only hook X blocks" or "nothing else denies".
---

Observed: A text said one hook was the only blocking hook, but lint_after_write also returns a `block` reason, after the tool ran. The accurate statement is that librarian_status is the only hook that blocks a stop.
Cause: A "blocks" claim without the event conflates a block after a tool call with a block of a stop or a deny before it.
Evidence: docs/reference/hooks.md (merge 8c64cad).

## Edges

- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](../decisions/domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
- related: [domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../../architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)
