type: anti-pattern
topic: integration
created: 1781434290.659998
cue: I am about to update an existing record with mem add and consider passing its other fields again
---

Tried: Re-passing the existing metadata (created, edges, perspective, cue and other fields) when calling `mem add` on an existing id just to change the text.
Failed because: `mem add` on an existing id updates it in place and keeps every field you do not pass, including its `## Edges` and `created`. Re-passing them is redundant and risks writing stale values.
Instead: For a text-only update pass just `--id` and the new body; pass `--cue`, `--perspective` etc. only when you mean to change that field. (History: the lesson first came from the MCP `mem_add`, where AddMemoryUseCase merged prior metadata; the old confidence/access_count fields are gone.)
