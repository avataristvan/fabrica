type: pattern
topic: general
perspective: user
created: 1782731914.074017
---

Rule: Between chunks in a multi-chunk implementation session, always run /reflect before spawning the next coder.
When: Any task decomposed into chunks using chunk-plan or similar workflow, regardless of project or language.
Why: Each chunk completion is a natural gate — the coder's [retro] surfaces path corrections, API surprises, and scope drift before they propagate into the next chunk. Validated in a sibling project's first three chunks: it caught a wrong path, a discarded return value and a missing header.
How to apply: After every the-coder completion: read [retro] → run /reflect → spawn next chunk.
