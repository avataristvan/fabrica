type: pattern
topic: evaluation
perspective: the-coder
created: 1795885523.109704
cue: You build a claude -p command line with --allowedTools (or another variadic flag) and put the prompt as the last argument.
---

Rule: Pass the prompt of a `claude -p` run on stdin when `--allowedTools` precedes it.
When: Writing eval runners and probes that call claude -p with a tool list.
Why: A prompt placed after the variadic `--allowedTools` is parsed as one more tool name, so the run starts without a prompt.
