type: pattern
topic: general
perspective: agent
created: 1794256594.478637
cue: I am adding threads or a shared cache and a get-then-update on a store that is said to tolerate concurrent access
---

Rule: A storage engine that tolerates concurrent reads and writes does not make your own get-then-update atomic: put a lock around the read-modify-write. When caching expensive results across threads, lock per key in flight (one lock per input, removed after the compute, also on exception), not one lock over the whole cache.
When: Introducing threads, a threaded server or a shared cache around code that increments, merges or updates stored values.
Why: Measured in the retired Chroma daemon: ChromaDB's PersistentClient took concurrent reads and writes without corruption, yet `record_access()` (get, then update) with 8 threads x 20 increments on one id ended at 32 instead of 160. A global cache lock would have serialised distinct requests and undone the point of the threading fix; per-key locking blocks only true duplicates. The same measurement also showed that re-computing an identical expensive step (the embedding of the same prompt up to 4x per hook call, ~150-250 ms each) is the first thing to cache. Evidence: [learning_daemon_latency_and_record_access_race_2026_08_23](../../architecture/learnings/learning_daemon_latency_and_record_access_race_2026_08_23.md), [daemon_embedding_cache_per_key_locking_2026_08_23](../../architecture/decisions/daemon_embedding_cache_per_key_locking_2026_08_23.md) (stack removed, tag v0-last-mcp).

## Edges

- derived_from: [learning_daemon_latency_and_record_access_race_2026_08_23](../../architecture/learnings/learning_daemon_latency_and_record_access_race_2026_08_23.md)
