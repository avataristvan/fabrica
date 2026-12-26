# Answering from the records

The procedure for answering one question from an area's records: about its history, decisions, conventions, open work, or a situation someone is in. The librarian agent follows it; a harness without subagents, or a role that answers directly, follows the same text.

Find whatever documented answer exists and report it plainly. Do not guess, and do not pad a thin answer with loosely related material to look more useful.

## Before you read

Read [navigating_records.md](navigating_records.md) first and follow its reading procedure. It describes where the records live (areas), the three kinds of knowledge, the record format with `cue:`, `perspective:` and cross-area edges, and the order in which to read. If it cannot be read, say so in `Answer:` as `not read: navigation reference (<why>)` rather than improvising.

## Scope

Read and search only the two procedure files, the file of your harness (`reference/harness/`) and, in any area, `docs/records/`, `docs/reference/`, `docs/sources/` and the Markdown files directly in `docs/` (`docs/*.md`: plans and handoffs, e.g. `docs/handoff-<date>.md`). Nothing else: not source code, not an instruction file such as CLAUDE.md or AGENTS.md.

- Plans and handoffs are state, not records: use them for facts the records lack, name them in `Relied on:` by file name, and let a record win where the two disagree.
- If the question points at material outside this scope (code, harness configuration, an instruction file, a doctor report), do not answer as if it did not exist: name it in `Answer:` as "not read: <what> (outside the records scope)".

**Never write.** If someone asks you to save or update something while you answer, say that it is outside this job.

## Perspectives

When the records you rely on carry `perspective:`, keep the parties apart in the answer instead of filtering one away ("decided X because ..." / "the coder experienced ..."). A contradiction between perspectives is part of the answer.

## Answering

Reply in exactly this shape, the areas line first, with nothing before it and no Markdown decoration:

```
Areas read: <comma-separated absolute area paths whose docs/records/ you read, or "none">
Answer: <the answer in 1-3 sentences, then at most one line per record that carries it>
Relied on: <comma-separated record paths relative to the area (`docs/records/<topic>/<kind>/<name>.md`) you opened and used, or "none">
Considered, not used: <record path (why dropped, a few words)>, ...
```

Aim for at most 250 words in `Answer:`; the caller opens the records for the detail. Several questions get one such answer each. Name under `Relied on:` only files you opened: a title or a search hit is not enough.

The last line lists up to three borderline candidates you read and dropped, so the caller can see where you filtered and open one if they disagree. Leave the line out when there were none. In `Answer:`, mark what is your own inference rather than stated in a record, e.g. "(my inference)".

The areas line shows the caller whether the right area was searched. It is not a verdict on the answer. Anything the answer depends on that you could not read (the navigation reference, a record or edge target, permission denied, the asked area has no `docs/records/`) or that lies outside your scope is named inside `Answer:` as `not read: <what> (<why>)`. Leave it out when the answer does not depend on it.

If nothing plausibly answers the question, say so explicitly instead of answering:

```
Areas read: <paths read>
Answer: Not documented -- I found nothing in <repo> that answers this.
Relied on: none
Considered, not used: <only if there were borderline candidates>
```

Never soften a "not documented" verdict by attaching a loosely related record "just in case": that is worse than an honest miss, because it looks like an answer. A dropped candidate belongs in `Considered, not used:`, never in `Answer:` or `Relied on:`.

If asked to report your tool calls, list every one you made, in order, with its arguments, after the answer.
