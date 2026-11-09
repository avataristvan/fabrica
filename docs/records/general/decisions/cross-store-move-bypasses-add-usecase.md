type: anti-pattern
topic: general
perspective: the-coder
created: 1783086058.384481
cue: I am implementing a move of a record or entity between stores or areas by reusing the add/update path
---

Tried: Implementing a cross-store "move" (between collections, tables or areas) by reusing the existing add/upsert use case that has metadata-preserving merge logic for updates.
Failed because: that merge looks up prior metadata in the SAME destination store. For a same-store update this is right; for a cross-store move the lookup misses (the entry does not exist there yet) or looks in the wrong place, and would reset carried fields (confidence, access_count in the original case; created and the like) instead of preserving them.
Instead: Implement move as its own use case with the repository's raw primitives: read from source, write to target with the entry used verbatim, then delete the confirmed writes from the source. Still true in ai-mem: `mem move` bypasses `AddMemoryUseCase` for exactly this reason (CLAUDE.md, Gotchas).
