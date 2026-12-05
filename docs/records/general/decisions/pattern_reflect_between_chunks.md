type: pattern
topic: general
perspective: user
created: 1782731914.074017
valid_until: 1796501726.730629
cue: I orchestrate coder chunks and wonder whether to run /reflect after every chunk.
---

Rule: Between chunks, read the coder's [retro] after each chunk (the reflect gate), but do not run /reflect per chunk. Collect record candidates into chunks.md; optionally spawn the archivist after a batch of parallel chunks; run /fabrica:reflect at the end of the undertaking, or mid-plan only when the session will not continue.
When: Any task decomposed into chunks using chunk-plan or similar workflow, regardless of project or language.
Why: The per-chunk [retro] still catches path errors, discarded return values and missing headers before they propagate into the next chunk (seen in a sibling project's first three chunks). Only the hand-over to the archivist moved to batches, because the archivist consolidates better over batches. This replaces the earlier rule "run /reflect before every next coder"; the 2026-11-05 decision wins. Evidence: skills/handoff-protocol/SKILL.md §4 (a76ef17).

## Edges

- derived_from: [domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05](../../../../../dev-team/docs/records/workflow/decisions/domain_dev_team_reflect_timing_batches_not_per_chunk_2026_11_05.md)
- superseded_by: [domain_orchestrated_run_one_reflect_after_final_review_no_archivist_handover_before_2026_12_05](../../workflow/decisions/domain_orchestrated_run_one_reflect_after_final_review_no_archivist_handover_before_2026_12_05.md)
