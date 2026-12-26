type: learning
topic: identity
perspective: agent
created: 1798309755.365281
cue: Someone asks whether another second-brain or agent-memory tool should replace Fabrica, or proposes to swap the storage.
---

Observed: In a comparison with outside memory approaches (December 2026), no alternative was found that is shown to be better than Fabrica, and none was tested against it. Two benchmarks for coding agents, MemDev-Bench (arXiv 2610.27524) and VibeMemBench (arXiv 2609.23570), report small gains and real harm: agents reuse a memory without checking whether it applies, and in VibeMemBench 11 of 12 pairings of existing memory systems did not beat the run without memory. Neither tested Claude models or plain Markdown records. Both papers were read through a subagent's report, not in full.
Cause: Agent's assessment: an LLM-maintained wiki (raw sources, wiki pages, index, lint) is close kin and fits topic and reading knowledge better, but does not cover decisions with their reasons. The benchmarks bear on Fabrica only indirectly; they fit the finding that the recall moment is the bottleneck, not the storage.
Evidence: arXiv 2610.27524, arXiv 2609.23570.

## Edges

- related: [pattern_triggers_beat_storage_and_ranking](../../recall/decisions/pattern_triggers_beat_storage_and_ranking.md)
- related: [pattern_lightweight_as_feature](../decisions/pattern_lightweight_as_feature.md)
- related: [learning_statemembench_fits_fabrica_only_partly_2026_11_27](../../evaluation/learnings/learning_statemembench_fits_fabrica_only_partly_2026_11_27.md)
