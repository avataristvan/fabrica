---
question: Does the plain reading path find the records the librarian finds, at what cost in the asking session and in total?
status: done
date: 2026-11-28
setup: main e5eb69b (questions fixed at e6abacf), claude 2.1.332, arms control (librarian) / p1 / p2 on sonnet and haiku aliases, --total-source modelusage, user CLAUDE.md not loaded; eval runs, not real sessions; stopped by the user after a rate limit
---

The plain path is the librarian's reading procedure ([reference/navigating_records.md](../../../reference/navigating_records.md)) run by the asking session itself, without spawning the librarian subagent. The result feeds two decisions: whether the librarian stays core, and how good the plain path must become before it is documented for other LLMs.

Earlier librarian evals ([eval_librarian_2026_09_26](../../records/evaluation/learnings/eval_librarian_2026_09_26.md), [eval_librarian_rerun_records_layout_2026_09_29](../../records/evaluation/learnings/eval_librarian_rerun_records_layout_2026_09_29.md)) are context only: their questions and gold were readable by the agent under test, so their numbers may be inflated ([pattern_eval_artifacts_outside_agent_readable_corpus](../../records/evaluation/decisions/pattern_eval_artifacts_outside_agent_readable_corpus.md)). This experiment uses new questions and keeps them unreadable during the runs.

## Hypotheses

These are expectations, not rules. Only the pass rule below decides.

- H1: P1 passes the pass rule on sonnet. Test: `score.py --gold` over `p1-sonnet`. Predict: `pass: true`.
- H2: haiku falls short. Test: the same over `p1-haiku` and `p2-haiku`. Predict: `pass: false`, with the shortfall or a carrier miss named.
- H3: P2 costs fewer asking-session tokens than P1 for the same hits. Test: compare the median asking-session tokens of `p2-*` and `p1-*` on the same model, where both have the same gold hits. Predict: P2 is lower.

## Pass rule

Fixed before measuring. It is committed with this file, before any run.

Hits and validity:
- Runs marked invalid are skipped.
- For each question and arm, the arm's hits are the gold ids cited in at least `valid // 2 + 1` of its valid runs: 2 of 3 when all three are valid, 2 of 2 when one run is invalid, 1 of 1 when two are.
- A question with zero valid runs is `invalid_all`. On the control side, that question is left out of every sum for every arm pair and listed in `gold_score.excluded`. On a plain-path side, it does not count as misses, but the arm's `pass` is `false` and `fail_reason` names the question.

The rule:
- Let L be the librarian's (control) hits and P a plain-path arm's hits.
- A plain-path arm passes when Σ_q |P_q ∩ L_q| ≥ 0.8 · Σ_q |L_q| and, for no question, a carrier in L_q is missing from P_q.
- If Σ_q |L_q| = 0, the rule is undefined and the result says so: `pass: null`, neither pass nor fail.

Each arm also reports:
- its absolute recall Σ|P_q| / Σ|gold_q|, next to the librarian's Σ|L_q| / Σ|gold_q|;
- the misses for each question.

If an arm falls short, the result states the shortfall with the ids. Finding the cause is the next step; a rerun is not.

Scored with the gold mode of [score.py](../../../scripts/eval_librarian/score.py):

```bash
python3 scripts/eval_librarian/score.py --gold scripts/eval_plain_path/questions.json <results.json> --write
```

## Arms

The runs use the runner [run.py](../../../scripts/eval_plain_path/run.py), with flags and the invalid-run rule as given in [its README](../../../scripts/eval_plain_path/README.md). Five arms, each question three times:

| arm | asking session | how it reads |
|---|---|---|
| `control` | sonnet, Agent tool allowed | spawns `fabrica:librarian` (haiku, its own frontmatter model) and prints its reply verbatim |
| `p1-sonnet`, `p1-haiku` | that model, no Agent tool | reads and follows the "Reading procedure" of `reference/navigating_records.md` for the asked area |
| `p2-sonnet`, `p2-haiku` | that model, no Agent tool | reads the asked area's `INDEX.md`; greps `^cue:` under every area's `docs/records/` up the chain and never reads the INDEX.md of the areas above; then steps 3–5 of the reference (pick, read, one hop) |

Every arm answers in the librarian's shape ([domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27](../../records/recall/decisions/domain_librarian_answer_starts_with_areas_read_line_degraded_dropped_2026_11_27.md)). The first line is `Areas read: …`, then `Answer:`, then `Relied on:`.

Environment, the same for every arm:
- cwd is a fresh empty scratch dir, with `--setting-sources project,local` and `--add-dir /home/istvan/workspace` (the chain root). The intent is that nothing comes from the user's home config; whether `~/.claude/CLAUDE.md` still loads under these flags is checked in the pilot and named in the setup line ([domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23](../../records/evaluation/decisions/domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23.md)).
- Tools are Read, Grep and Glob. The control arm also gets Agent, plus `--plugin-dir <main checkout>` and `--add-dir <main checkout>/reference`.
- The answer keys are denied by read-deny rules on the area's `scripts/**`, `docs/experiments/**`, `docs/plans/**` and `docs/handoff-*.md`.
- Output comes as stream-json, which is graded instead of the `result` text ([learning_claude_p_json_result_is_last_message_grade_stream_json_2026_10_12](../../records/evaluation/learnings/learning_claude_p_json_result_is_last_message_grade_stream_json_2026_10_12.md)).

A run is **invalid** (excluded, listed with its reason, never rerun) when:
- any `tool_use` in its stream, the subagent's included, has a path or pattern under a denied path;
- it is a plain-path run with an `Agent` or `Task` tool_use;
- the result event lists a Read, Grep or Glob permission denial outside the denied paths (whether denials inside the librarian subagent show up there is unverified; the pilot checks it and the setup line names the outcome);
- the answer has no `Areas read:` line, or that line says `Areas read: none`;
- the `claude` process crashed or left no `result` event.

A missing `Relied on:` line is a format break: the run is scored as citing nothing, not marked invalid ([domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../../records/evaluation/decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md)).

## Cost

Each run counts two token figures from stream-json:
- **Asking-session tokens:** the context size of the asking session's last assistant turn minus that of its first. Context size is `input_tokens + cache_read_input_tokens + cache_creation_input_tokens` of the turn's `usage`, counting only events without `parent_tool_use_id`.
- **Total tokens:** the sum over every model call, subagent included, of input + cache_read + cache_creation + output. They come either from the `result` event's `modelUsage` or from the sum over all assistant events. The pilot decides which source, and the setup line names it.

`duration_ms` and `num_turns` come from the `result` event. Both token figures are reported. The conclusion leads with asking-session tokens and gives no combined score.

## Scope

The result covers Claude models only (sonnet, haiku). An arm on a non-Claude model stays in the BACKLOG item "second environment".

## Questions

There are seven real past questions, each with a confirmed answer. Each question is given as it was asked, with only enough context added to stand alone. The gold for a question is the records that answer rested on: the planner's librarian answer behind a chunk's Decisions and Anchors, or the record a handoff conclusion cites. The carriers are the records that carried the decision. The question text, gold ids and carriers are in [questions.json](../../../scripts/eval_plain_path/questions.json), which no arm can read. Every origin is likewise unreadable for the arms: git history, `docs/plans/` or a handoff. None is a source, a record or a reference doc. All questions are asked against `/home/istvan/workspace/ai-architecture/fabrica`, and every gold record lies in that area.

| id | origin | gold | carriers |
|---|---|---|---|
| q1 | `10496a7:docs/plans/librarian-status-line/chunks.md`, Chunk 1 | 6 | 2 |
| q2 | `10496a7:docs/plans/librarian-status-line/chunks.md`, Chunk 2 | 5 | 1 |
| q3 | `10496a7:docs/plans/librarian-status-line/chunks.md`, Chunk 3 | 5 | 1 |
| q4 | `af88daf:docs/handoff-2026-11-27.md`, Conclusion 1 | 1 | 1 |
| q5 | `docs/plans/plain-path-and-pruning/chunks.md`, Chunk 5 | 3 | 1 |
| q6 | `docs/plans/plain-path-and-pruning/chunks.md`, Chunk 6; `4d78ee6:docs/handoff-2026-11-28.md`, Conclusions 2 and 6 | 8 | 2 |
| q7 | `docs/plans/plain-path-and-pruning/chunks.md`, Chunk 2 | 6 | 1 |

Records written after a question was answered may answer it too; citing them is neither a hit nor a penalty, since only gold ids count. Some gold records recur across questions (two of them in three questions each). This is accepted because each question was asked separately in real work.

## Cost estimate (not built)

This section only estimates the size of a cue column in INDEX.md and of a per-area digest; neither is built in this experiment. Measured 2026-11-28 on the main checkout at `8b29961`. Tokens are estimated as bytes / 4.

| area | INDEX.md | `^cue:` lines (`grep -rh '^cue:' <area>/docs/records \| wc -c`) | records with a cue / record files | ids of the records with a cue |
|---|---|---|---|---|
| `fabrica` | 98,036 B (≈ 24.5k tok) | 27,330 B (≈ 6.8k tok) | 259 / 338 | 16,688 B |
| `ai-architecture` | 39,832 B (≈ 10.0k tok) | 9,359 B (≈ 2.3k tok) | 83 / 158 | 5,776 B |
| `workspace` (root) | 14,955 B (≈ 3.7k tok) | 3,576 B (≈ 0.9k tok) | 31 / 59 | 2,133 B |
| chain total | 152,823 B (≈ 38.2k tok) | 40,265 B (≈ 10.1k tok) | 373 / 555 | 24,597 B |

Record files are the `.md` files under `docs/records/` without INDEX, FOCUS, BACKLOG and README. Records without a `cue:` line are mostly older ones.

What the reading paths cost before any record is opened:
- **P1 as written:** three INDEX.md files plus all cue lines, ≈ 48.3k tokens.
- **P2:** the asked area's INDEX.md plus all cue lines, ≈ 34.6k tokens when asked from fabrica.
- **Cue column in INDEX.md:** each area's INDEX grows by about its cue bytes, which replaces the cue grep. P1 then costs the same ≈ 48.3k tokens in fewer tool calls.
- **Per-area digest:** assumed to hold one line per record with its id and its cue, and nothing else. It would be ≈ 44.0k B (≈ 11.0k tok) for fabrica and ≈ 64.9k B (≈ 16.2k tok) for the whole chain. Read in place of the INDEX files and the cue grep, it cuts the pre-reading cost to about a third of P1's.

## Runs

Pilot (one run per arm, all valid): no format break, extraction worked, P arms were offered only Glob, Grep and Read, control also Task. No permission denial occurred in the main session or the subagent; subagent denials are visible in the stream, but none was provoked. `modelUsage` exceeded the event sum by 1–27 %.

Full run (3 repeats × 7 questions × 5 arms = 105 slots): the account's 5-hour limit hit after 14 valid control runs. All other 91 slots ended `crashed` with the limit message as result text, so every plain-path arm has 0 valid runs. Valid control runs: median-scale figures from one run, about 1.5k asking-session tokens, 257k total tokens (cache reads included), 32 s. Pilot plain-path runs cost about 0.5–0.9M total tokens each, so the planned run needed about 60M tokens, more than one 5-hour window.

## Result

Not scorable, and stopped by the user (2026-11-28). The pass rule was not applied: scoring arms whose only invalid runs are rate-limit crashes would measure the account limit, not the method. The librarian-stays-core question stays open in the BACKLOG.

What the stop leaves as evidence, all from a pilot and n = 1 per arm, so indicative only:
- In total tokens, a plain-path run cost about 2–3.5× a librarian call. In the asking session's own context the order reverses: the librarian costs the asker about 1.5k tokens, the plain path all of its reading.
- A runner that never reruns invalid runs must tell a rate limit apart from a crash and stop on it; otherwise one limit hit voids every remaining slot.
