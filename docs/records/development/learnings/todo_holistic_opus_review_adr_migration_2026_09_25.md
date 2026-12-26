type: learning
topic: development
perspective: agent
created: 1790371769.29916
cue: You are about to close a multi-chunk change on per-chunk reviews alone, or wonder whether a final whole-change review pays off.
---

Observed: A holistic Opus review across all 7 chunks of the ADR migration (b7548a1, 2026-09-26) found 3 real bugs that 7 per-chunk reviews had let through: un-supersede wrote an empty `valid_until:` that made parse() raise; a type change left the .md file orphaned; entry ids were used unchecked as file names (`../`, `INDEX`/`README` could escape or overwrite generated files). An integration test on the real stack was also missing.
Cause: Per-chunk reviews check against fakes and miss exactly the paths that only arise in interplay. Also, a lifecycle change (`domain` in _PERMANENT_TYPES) was classified as a backend change; the question "does this change the framework or only the backend?" would have revealed it.
Evidence: fixes in 12aac54; tests/test_markdown_adr_integration.py.
