type: user
topic: architecture
perspective: user
created: 1795819480.413233
cue: I question whether a Fabrica mechanism is still needed with a newer model, or I am asked why Fabrica exists.
---

Said by the user, 2026-11-27: ai-mem and Fabrica came about because of the weaknesses of older LLMs. The weakness Fabrica answers is "gefährliches Halbwissen" (dangerous half-knowledge): filling a gap in knowledge of the history with a plausible guess and acting on it with confidence.

Why it matters: a newer model cannot know this motive. It decides which parts of Fabrica can shrink with newer models and which solve what no model can (history, rejected alternatives, the user's yardsticks).

Agent observation (not the user's, inferred): this does not shrink with model size. A larger model fills gaps more convincingly, so what counters it is history that is findable at the boundary, plus "Not documented" being an honest, valid answer, not procedural scaffolding. The same day showed it twice: the /insights counts (eval runs taken for real sessions) and the agent not knowing Fabrica's own origin.

Not covered elsewhere: the only origin source, `docs/sources/origin_story.md` in the workspace root area, tells the Fairphone sensor analogy (local adaptive memory, 2026-04-25), not this motive.

## Edges

- related: [learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27](../learnings/learning_larger_model_shifts_fabrica_value_to_history_and_yardsticks_write_side_is_weak_2026_11_27.md)
- related: [pattern_ask_the_llm_for_its_own_needs_as_separate_yardstick_pass_2026_11_28](../../workflow/decisions/pattern_ask_the_llm_for_its_own_needs_as_separate_yardstick_pass_2026_11_28.md)
