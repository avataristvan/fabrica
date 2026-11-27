type: learning
topic: plugin
perspective: reviewer
created: 1795791459.87797
cue: I am writing a regex that parses a line from agent output inside a hook with a timeout.
---

Observed: A status-line regex with a lazy group plus an optional trailing class is quadratic on a hostile long line: 20k spaces took 2.9 s, about 100k would hit the 10 s hook timeout. Truncating the line instead of capping and rejecting turned a hostile line into a valid match.
Cause: Backtracking in the lazy group (measured in review). Rule that followed: cap the line length and reject, never truncate.
Evidence: merge 7892b3f; tests/hooks/test_librarian_status.py.

## Edges

- related: [domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27](../decisions/domain_librarian_status_hook_blocks_once_on_missing_line_never_on_degraded_2026_11_27.md)
