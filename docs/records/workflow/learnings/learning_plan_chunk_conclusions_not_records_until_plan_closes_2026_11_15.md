type: learning
topic: workflow
perspective: agent
created: 1794774615.652722
cue: You mark a plan chunk done, or are about to delete a finished plan folder under docs/plans/.
---

Observed: When docs/plans/documentation-map/ was closed (2026-11-15), the core decisions of ten chunks (P0-P5d) existed only in the plan; no record held them, although every chunk was done and committed weeks earlier. Closing the plan surfaced them, and they became records.
Cause: Reflect ran at session ends, not at chunk ends, so a chunk's conclusions waited for the plan's close (agent's inference from the order of events, not tested).
Evidence: aee0f7c:docs/plans/documentation-map/chunks.md; the ten domain_*_2026_11_15 records written from it. Rule that follows: when a chunk is done, its decision becomes a record candidate (reflect after the chunk); deleting a plan with unrecorded conclusions loses the reasons. Plan lifecycle: [domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15](../decisions/domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15.md).

## Edges

- related: [domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15](../decisions/domain_plans_are_files_brief_and_chunks_deleted_when_done_2026_11_15.md)
