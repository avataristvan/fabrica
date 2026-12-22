# Conventions for other harnesses

For an LLM that does not run Claude Code: each section is the convention in imperative sentences you can paste into your own instruction file (CLAUDE.md, AGENTS.md, a system prompt), the Claude Code mechanism that automates it, and a link to the detailed text. The convention is the core; the hook, agent or skill is its automatic form in Claude Code ([pattern_convention_enforcement_gap](../docs/records/general/decisions/pattern_convention_enforcement_gap.md)). A reminder is enough where no failure was observed ([domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28](../docs/records/architecture/decisions/domain_hooks_are_automatic_reminders_only_blocking_hooks_need_observed_failure_2026_11_28.md)).

Tool names, paths, agent calls and model tiers per harness: [Claude Code](harness/claude-code.md), [Antigravity](harness/antigravity.md). A new harness gets its own file there.

This file points and does not restate: the detailed text of each convention stays where it is linked.

## Writing a record (archivist)

**Paste:** Write a record with `mem add --id ID --type TYPE --topic TOPIC --text "..."`, run from inside the area (the folder that holds `docs/records/`). A hand-written record file is acceptable only if you then run `mem lint --fix` from inside the area. Hand over plain-text candidates (what was decided or learned, and why) at the end of a batch of work, not one record per change; one writer integrates a batch better than many, because it can merge duplicates, link related records and supersede.

**Claude Code form:** the `fabrica:archivist` agent, called by `/fabrica:reflect`. It is not blocking; it costs one spawn per reflect batch.

**Details:** [agents/archivist.md, "Procedure"](../agents/archivist.md#procedure) · [handoff-protocol §4](../skills/handoff-protocol/SKILL.md#4-never-write-records-yourself) · [record format](../docs/reference/record-format.md) · [`mem add`](../docs/reference/cli.md)

## Checking a diff against its anchors (anchor-lint)

**Paste:** Before a diff goes to review, list the records that bound the work (the chunk's anchors, each with one line of why). For each, read the record yourself and answer `held`, `violated` (cite the record's path and the diff line) or `not applicable` (with the reason). Then check the diff against decisions and learnings the list does not name, and read the `user` records as the yardstick for what the user values. Do not fix anything while checking, and write no records.

**Claude Code form:** the `fabrica:anchor-lint` agent, which the coder's review step spawns with the chunk name, worktree, diff, anchors, area and the librarian answer. It is not a gate.

**Details:** [agents/anchor-lint.md, "How"](../agents/anchor-lint.md#how) · [handoff-protocol, "What a caller passes to anchor-lint"](../skills/handoff-protocol/SKILL.md#what-a-caller-passes-to-anchor-lint)

## The `[retro]` block

**Paste:** When a subagent ends a boundary (a chunk, a review, a plan), it ends its answer with a `[retro]` block with the fields `learned:`, `blocked:`, `next:`, `records_consulted:` and `record_candidates:`. `none` is a valid value (`nothing` is accepted for `learned:`, `blocked:` and `next:`); an empty or absent field is not. `records_consulted` lists the record paths that carried a decision or a finding. A `record_candidate` is plain text with its reason, and only for what is not derivable from the code, the docs or a record. Never write the record yourself: the block is the channel to the writer.

**Claude Code form:** the `retro_check` SubagentStop hook logs a plugin-shipped agent's block and reminds (`systemMessage`) when a field is missing, and `mem doctor` reports how often fields are missing. `/fabrica:reflect` reads the blocks.

**Details:** [handoff-protocol §3](../skills/handoff-protocol/SKILL.md#3-report-in-the-retro-block) is the canonical text. The template in [reflect, "[retro] convention for subagents"](../skills/reflect/SKILL.md#retro-convention-for-subagents) follows it.

## The `Areas read:` line (librarian answer shape)

**Paste:** When you answer a question from the record files, start with exactly three labeled lines and no decoration before them: `Areas read: <absolute area paths whose docs/records/ you read, or "none">`, `Answer: <short answer; what you needed but could not read is named as "not read: <what> (<why>)">`, `Relied on: <record paths relative to the area that you used, or "none">`, and, only when you read and dropped borderline candidates, `Considered, not used: <record path (why dropped)>`. Mark what is your own inference rather than stated in a record. When nothing answers the question, say `Not documented` in `Answer:` and attach no loosely related record. When you receive such an answer, check its `Areas read:` line before relying on it; what to do when it is wrong or missing is in handoff-protocol §1 (linked below).

**Claude Code form:** the `fabrica:librarian` agent produces the shape, and the `librarian_status` SubagentStop hook notices a missing line. The reaction rule lives once, in handoff-protocol §1; do not restate it elsewhere.

**Details:** [answering_from_records.md, "Answering"](answering_from_records.md#answering) · [handoff-protocol §1, "Reacting to the areas line"](../skills/handoff-protocol/SKILL.md#1-ask-the-librarian) · [how to read the records without the agent](navigating_records.md#reading-procedure)
