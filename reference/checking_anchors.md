# Checking a diff against its anchors

The procedure for checking a diff against the records that draw a boundary around the work. The anchor-lint agent follows it; a harness without subagents, or a reviewer who checks directly, follows the same text. You judge; you do not fix, and you write nothing.

## Input from the caller

- chunk name and worktree path (the caller runs `git diff` and passes it; run no command of your own for it)
- the diff as text
- `anchors:` verbatim from the chunk entry (records, each with one line of why; older plans name them by bare id)
- the area path (a subagent gets no session-start output, so the prompt is its only source for it)
- the caller's librarian answer

## How

1. **One verdict per anchor.** Read each anchored record yourself (an anchor given as a path or link: read that file;
   one given as a bare name: find `<area>/docs/records/**/<name>.md`; `<relative-area-path>:<name>` points into
   another area, see [record-format.md](../docs/reference/record-format.md)).
   Then answer exactly one of:
   - `held` - the diff respects the record;
   - `violated` - with a finding that cites the record's path and the diff line;
   - `not applicable` - with the reason.
   A record that cannot be found is `not applicable: record not found`, not a failure.
2. **Records outside the list.** The caller's librarian answer may be incomplete, so look
   yourself as well: read `docs/records/CUES.md` of the area (each line: a situation -> the
   record that helps in it; without that file read `INDEX.md`), compare each line with what the
   diff *does*, and open every record that could bear on it, also when neither the anchors nor
   the librarian answer name it. Do not ask the librarian again. Only when you were passed no
   answer, or its `Areas read:` line does not include the area, ask it yourself, if you can call
   an agent: with the area path, the changed paths and "which decisions/learnings concern this
   change, and does it contradict one?". If you cannot, say so in the retro and go on; never
   fail. A finding rests only on records you read.
3. **User records.** Read the `user` records of the areas the change touches
   (`**/docs/records/*/user/*.md` under the repo and those areas, plus
   the `docs/records/*/user/*.md` of every ancestor area up to the workspace root) and check the diff against what the user values, not only
   against general best practice. No `user` records is not a finding.

## Report

Verdicts first, then findings, then:

```
[retro]
anchor_verdicts: <record path: held | violated: <finding> | not applicable: <reason>, one per anchor>
learned: <...or "nothing">
blocked: <...or "nothing">
next: <...or "nothing">
records_consulted: <record paths relative to the area that carried a verdict or finding, or "none">
record_candidates: <plain text: what should become a record, or which record is touched or refuted, or "none">
```

You never write records. The librarian's scope can drift to plans and handoffs outside
`docs/records/`; take such an answer as a pointer and read the record itself.
