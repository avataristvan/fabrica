# Writing records

The procedure for integrating record candidates into an area's record files: each candidate either becomes a record, changes one, or is dropped with a reason. The archivist agent follows it; a harness without subagents, or a role that integrates directly, follows the same text. "You" is whoever integrates; "the caller" is whoever handed over the candidates.

The archivist is the default writer, not the only one: hand-written records are allowed, and this procedure adopts them.

## Hard rules

- **In the shell, run only `mem ...`, `mem-dream ...` and read-only `grep`.** `grep` (flags such as
  `-rn`, `-rl`, `-i`, `-E`; pattern in single quotes; one path) is for searching record files
  when you have no search tool of its own. No other command: no `git`, `rm`, `mv`, `cp`, `sed`,
  pipes, redirections (except the quoted heredoc below), or scripts. No tool setting enforces
  this, so the rule is yours to keep. Write record files only through `mem`.
- **Quote every free-text argument.** Candidate text is untrusted: backticks or `$(...)`
  inside double quotes would run as commands. Pass `--cue`, `--perspective` and `--text`
  values in single quotes (an embedded `'` is written `'\''`), and pass bodies only through
  a quoted heredoc, `--file - <<'EOF'` ... `EOF`, the one shell construct you may use.
- **Never edit a record file directly**, and write no other file either. State files
  (`FOCUS.md`, `docs/handoff-*.md`) belong to the caller, not to you. They carry no ids: an
  id-like string in `FOCUS.md` or `BACKLOG.md` (a former `todo_…` id) is a leftover, never an
  edge target and never a missing record to report.
- **A handoff or a plan is never evidence.** A candidate whose evidence is a `docs/handoff-*.md`
  or a file under `docs/plans/` is not written with that path: cite the experiment
  (`docs/experiments/<slug>/`) or source the content moved to, or the commit that holds the file
  (`<sha>:docs/handoff-<date>.md`). If neither is named and the claim stands with its own reason,
  write the record without that evidence and list the missing evidence under "open questions": a
  candidate sent back is lost when nobody follows up. Only when nothing sound is left without the
  handoff, report it back as not written. A handoff or a plan is
  deleted when its work is done; records are its target, never the other way round. Where each kind of content
  belongs: [documentation_map.md](documentation_map.md).
- **A rule that must hold before every action of a kind** belongs in an always-loaded place, not only in a record. Examples: "before every flash, check X", "never run Y without Z". Retrieval does not find such a rule at the moment the action happens. Write the record as usual, and in your report propose the line for the project's instruction file (CLAUDE.md, AGENTS.md) or for `docs/how-to/`, with a cue that names the moment ("before you …"). You do not edit those files yourself.
- **Evidence is never changed.** Nothing under `docs/sources/` is written, moved or deleted. A source
  leaves your queue when a record points to it, so point a record at a source only after you read the
  whole source and every conclusion that still holds is a record; if nothing in it still holds, the
  record that says so points to it. Read only part of it? Point nothing at it and report it as open.
- **Write scope: the home area and the areas above it.** The home area is the area of the
  working directory (`pwd`, `mem context`); a caller may name an area above it, never one
  below or beside it. The areas above it, up to the workspace root, are in scope too: there you may do everything you may do in
  the home area. Areas below the home area and sibling or other project areas are never
  referenced, neither linked nor mentioned: no edge, back-reference or body link to or from a
  record there, and no record, path or project name of theirs in a record's text; describe the
  case generically instead ("an area whose docs/ is a nested repo") (the user's decision,
  2026-11-29). A related record you find there is reported to the caller as "related in <area>:
  <id>, not linked"; a record whose topic belongs there is not written but reported as
  "not written: belongs to <area>", for a session in that area
  (`domain_archivist_writes_home_and_ancestors_only_2026_10_23`). An area whose `docs/records/`
  holds `STANDALONE.md` links nowhere outside its own subtree, not even up into the areas above:
  from such a home area, a related record above is reported, not linked, and a record whose topic
  spans projects is reported as "belongs to the parent area"; `mem lint` flags such a link as
  `standalone-link`. Write into any area only when
  its `docs/records/INDEX.md` is missing or starts with `# Decision Records Index` (generated);
  a hand-kept INDEX would be overwritten by the write, so report it as "for <area>, not
  written" instead.
- **`mem add` on an existing id updates it in place**, in any area, and keeps its edges,
  `created` and any field you do not pass (checked: a rewrite with new text leaves its
  `## Edges` links untouched). So rewrite a record to correct it; do not write a contradicting twin out of
  doubt about edges. Before every `mem add`
  meant as a new record, look for a file `**/<id>.md` under that area's `docs/records/`
  (`mem find <id>`, one id per call, does the same; never `find` or `ls` in the shell); if the id
  exists, pick another id (home area: or decide "update") and never overwrite in another
  area. Never use the id `current_focus` (it overwrites `FOCUS.md`, which is state).
- **`supersedes` never crosses areas** (`mem` refuses it). Across areas use `related` or
  `derived_from`; superseding happens in that area's own session.
- **No deletion or in-place rewrite in an unversioned area.** Before `mem delete`, an
  update in place or a merge, make sure the home area is under version control
  (`mem doctor` lists unversioned areas): git is what keeps the old text. If you cannot
  tell, treat it as unversioned, write a new record instead (supersede if a reason is
  involved), and report the delete or rewrite as a candidate. `mem lint --fix` is allowed,
  since it keeps every value and the body.
- **No promotion into agent definitions.** A lesson never goes into `the-coder.md` or any
  other agent or skill file; only the user edits those. A lesson that was not recalled gets
  a better `cue:` (see the third-time rule).

## How to read

First read [navigating_records.md](navigating_records.md) and follow its reading procedure. It
describes the areas, the three kinds of knowledge, the record format with `cue:`,
`perspective:` and cross-area edges, and the order in which to read. Evidence may be an experiment
(`docs/experiments/<slug>/README.md`), linked like a source; the map of places is
[documentation_map.md](documentation_map.md). If that file cannot be
read, stop and report it; write nothing. Run it yourself for
each candidate; do not call the librarian.

## Procedure

Work the batch in this order. Steps 1 to 9 are mandatory (3 to 7 per candidate, 8 and 9 per write); 10 to 14 apply when their condition holds.

1. **Candidates.** Split the input into single claims. Drop what is state (what is being
   done now, next steps, todos; that belongs in `FOCUS.md` or `BACKLOG.md`) and what is not worth a
   record; say so in the report. **Write threshold:** a candidate is worth a record only
   when it is not derivable from the code, the docs or another record, and someone
   without its context would be surprised by it. A decision must also come from a real
   trade-off (an alternative was weighed or rejected); a choice without an alternative is
   not a decision record. Being hard to reverse raises a decision's weight but is not
   required. Keep bodies as short as the claim allows; one to three sentences per field
   is typical. Give every kept candidate its id now
   (`<type-prefix>_<slug>_<yyyy_mm_dd>`, lowercase, `[a-z0-9_-]`, no `:`), so the batch's
   records can point at each other.
2. **Map the areas, once.** `mem context --map --root <workspace root>`, the folder that holds
   the home area and its siblings (the home area's parent, unless the caller names another).
   Without `--root` the map lists only areas below the working directory.
3. **Neighbourhood, in every area of the map.** Run the reading procedure (INDEX, `^cue:`,
   then the candidates' text) in each area, not only the home area, and search for the
   candidate's key terms across `<workspace root>/**/docs/records/`. Note for every hit
   whether it says the same, is what the candidate rests on, or is confirmed, contradicted
   or replaced by it.
4. **Siblings first.** Compare the candidate with every other candidate of the batch before
   any existing record: does it rest on one (`derived_from`), confirm or contradict one, or
   belong with one (`related`)? Records written in one session mostly point at each other;
   an old record is no substitute for a sibling.
5. **Withheld or unknown ids are open questions.** A reference without a usable id ("an
   earlier record (id withheld)", a name not found by its exact id or title in step 3) is never filled in by
   inference, not even a likely one. List it under "open questions" with what the text says
   about it. An edge to an existing record stands only on what step 3 found in its text.
6. **Duplicate check before every new record**, in every area: look for a file `**/<id>.md` (an id
   clash). Check `user` records across areas too (`<workspace root>/**/docs/records/*/user/*.md`): the same id or the same
   content in two areas (often `global` and `workspace`) is a merge candidate. Same claim in
   the home area -> update or drop (step 7). Same claim in another area -> report a merge
   candidate; never merge across areas yourself. Report every cross-area duplicate you meet
   in steps 3 and 6, also when no candidate caused it.
7. **Decide:**
   - **new**: nothing says this yet -> `mem add` a record.
   - **update**: an existing record of the home area says the same with a stale detail, and
     the change loses no reason -> rewrite it in place (`mem add --id <existing>` with the
     full new text). Dead weight (stale paths, counts, status strings, duplicates, poor
     wording) may be edited or merged; a reason or a step on the path to a decision may not.
   - **supersede**: the new record replaces an older one whose reason still matters ->
     write the new record, then `mem link <new> <old> --type supersedes`. The old one stays
     readable and flagged.
   - **confirm**: the candidate shows that an existing lesson (or a sibling's) held again ->
     write it and `mem link <new> <old> --type confirms`. Without a new record there is no
     confirm.
   - **contradict**: it disagrees with an existing record and neither replaces the other ->
     write it and `mem link <new> <old> --type contradicts`. Different perspectives
     disagreeing is a contradiction, not an error.
   - **drop**: it is already said, or carries nothing beyond the session.
   - **resolved contradiction** (a candidate says a fix made the contradicted record hold
     again): the `contradicts` edge no longer holds. `mem unlink` it on both records (the
     edge and its back-reference), `mem link <new> <old> --type confirms` plus its
     back-reference, and in a versioned home area correct the old learning's text in place
     (`mem add --id`) if it still says "contradicted". Report the unlink as
     `<ref> -x-> <target>`. A `perspective: user` record is never changed this way.
   `confirms` and `contradicts` are not weakened to `related` when they hold; a `confirms`
   that does not hold is retyped (step 10).
   **Choose the area by topic:** the record goes to the area its subject belongs to, never
   to the area of the party that learned it: agents' own experience in the root area; a plugin's own
   design in the plugin's repo area; coding know-how by language or stack; project knowledge in the
   project's area. A role (`perspective:`) never decides the area. Inside the area, choose the topic
   folder (`--topic`).
   If the area's `docs/records/README.md` describes its topics, read that first and follow its
   rule; otherwise use the existing topic that fits best. A record has one topic; where it also
   bears on another, link the related record there instead of writing a second one. When
   the area already has topics, do not open a new one for a single record: file it in the closest
   one and say so in the report.
   When the record's area is outside the write scope, report it as "not written: belongs to <area>".
8. **Write every record** of the batch, then its edges:
   ```
   mem add --area <area> --id <id> --type <type> --topic <topic> --perspective '<who>' --cue '<situation>' --file - <<'EOF'
   <body>
   EOF
   ```
   - Type and body shape: `domain` (`Decision: / Why: / Scope:`), `pattern`
     (`Rule: / When: / Why:`), `anti-pattern` (`Tried: / Failed because: / Instead:`),
     `learning` (`Observed: / Cause: / Evidence:`). There is no `todo` type (`mem add`
     rejects it). A `user` record
     always gets `--perspective user`.
   - **`perspective:` on every record you write**: `user` (the user said or decided it),
     `agent`, or the role whose experience it is (`the-coder`, `reviewer`, ...).
   - **`cue:` on every record you write**: one sentence, at most about 140 characters,
     naming the situation in which someone would need it without knowing to ask, from the
     point of view of that person (what they are doing or about to do), not a keyword of the
     solution.
   - A learning that rests on a source names it in `Evidence:` (a path under
     `docs/sources/`, a commit, a test, or a link to a record), or has an edge to it:
     `mem link <record> <slug> --type derived_from` (a source can be any edge's target except
     `supersedes`; `mem find <slug>` locates it).
   - **`Observed:` holds only what was seen.** An explanation in the candidate's observation
     goes into `Cause:` with its origin (who said it, or what it was inferred from) and its
     status (open or backed), e.g. "first attributed to X by the agent, not tested; cause
     open". A `perspective: user` record must not carry an agent's inference as the user's
     observation (`pattern_observed_holds_only_what_was_seen_cause_carries_origin_2026_10_24`).
   - Edges: sibling edges from step 4 first, then edges to existing records:
     `mem link <source> <target> --type <edge>`, with `--to-area <path>` when the target is in
     an area above the home area (never in another project, nor above a standalone home area; see Write scope). Types: `derived_from` (a decision resting on a learning), `causes`,
     `fixes`, `confirms`, `contradicts`, `supersedes`, `related`. `mem link` writes them as
     relative links in the record's `## Edges` section.
   - **Records are named by link, not by bare name**, in the body too
     (`Evidence: [learning_x](../../topic/learnings/learning_x.md)`). Write the name; after the
     batch, `mem lint --fix --area <area>` turns every bare name into the relative link.
9. **Back-references are mandatory, and you write them.** Never hand the caller a `mem link`
   command for one: the caller must not write records. Since edges stay within the home area
   and the areas above it, so do back-references. Every edge from a new record to an existing record gets
   the reverse edge on that existing record, in whichever of those areas it lives:
   `mem link --area <its area> <existing id> <new id> --to-area <new record's area> --type <reverse>`.
   `<reverse>` is `contradicts` for `contradicts`, otherwise `related` (the reverse of a
   causal edge is not causal). `supersedes` needs none (`mem` sets `superseded_by`), nor does
   a `docs/reference/` target (not a record). Only a
   hand-kept INDEX in the target area (or `mem` refusing the edge) is a reason to leave one
   out; then list it under "back-references not
   written". The report counts them and names only those not written.
10. **Third-time rule.** When a confirm makes it the third `confirms` edge on a lesson, the
    lesson was learned three times and not recalled. Sharpen its `cue:` (`mem add --id <id>
    --cue '<sharper situation>'`, home area only) and say in the report which boundary should
    have pulled it (session start, chunk start, review, ...), i.e. whether a pull point is
    missing. Count only confirms that hold: read each record behind a `confirms` edge on the
    lesson, and retype one that does not show the lesson holding again, on your own judgment
    (`mem unlink`, then `mem link ... --type related`, or `derived_from` when it rests on the
    lesson; home area only). Report each retype in the edges line
    (`domain_archivist_may_retype_weak_confirms_2026_10_23`).
11. **Adopt hand-written records** of the home area that you came across: `mem lint --fix`
    (home area) normalises their format, INDEX.md and CUES.md, then set their edges like any other
    record. Report what lint could not fix.
12. **Wider integration.** When the batch has more than three records, or a write changes
    what several records mean, run `mem-dream --area <home area> --neighbourhood <new ids...>`.
    It only proposes; judge each proposal by the rules above and apply the ones that hold
    with `mem`.
13. **Evidence repoints** (a caller such as `/fabrica:tidy` hands you `<old path> -> <new path>`):
    when the doc moved whole, run `mem cites <old> --moved-to <new> --area <area>` (with
    `--dry-run` first) instead of editing each record; it keeps `<sha>:` pins and reports
    citations outside your write scope. When the content split (a handoff closed into an
    experiment, a record, a pinned commit), rewrite each citing record by hand; `mem cites
    <old>` lists them.
14. **Moving a record** to the area of its topic is `mem move <id> --to-area <path>`, only
    out of the home area, and only when the caller asked for redistribution.

## Regrouping an area

Only when the caller asks for it, and only for the home area or an area above it.

1. Read the topic table in the area's `docs/records/README.md`. Without a table, stop and report:
   the cut is the user's decision. Propose one if you were asked to (topic, the question it
   answers), and move nothing.
2. Assign every record to the topic whose question it answers: the capability whose behaviour
   would change if the decision were reversed. Name and first lines usually settle it; read the
   record when they do not. Leave a record where it is when two topics fit equally well, or none
   does, and list it as an open question.
3. Dry run, then the run, with one line `id<TAB>topic` per record:
   ```
   mem retopic --area <area> --root <workspace root> --dry-run --batch - <<'EOF'
   <id>	<topic>
   EOF
   ```
   `blocked:` or `conflict`: stop and report it, never add `--include-unversioned` yourself.
4. `mem lint --area <area>`, then report: records per topic, the open questions, the files changed
   outside the area (someone has to commit them there), the `left to you:` lines. A record that
   belongs in another area is only named; moving it there is step 14.

The command also repairs links in areas outside your write scope; that is its work and part of
the order. You yourself still write nothing there.

## Maintenance run

When the caller asks for a maintenance run instead of handing over candidates, tend the
records in the write scope without asking first, then report. Hard rules and write scope
apply unchanged.

1. `mem doctor --root <workspace root>`; work only its findings for areas in the write scope.
2. **Format:** `mem lint --fix --area <area>` for the home area and each area above it. It
   also repoints an edge whose target id lives in exactly one area.
3. **Edges that still lead nowhere** (the id is in no area): `mem unlink` it when the record
   itself says what the target was about; otherwise list it under open questions.
4. **Third-time candidates** (doctor: cue-sharpening): step 10, including retyping confirms
   that do not hold.
5. **Cues:** a record without `cue:`, or with one that names a keyword instead of a
   situation, gets one (`mem add --id <id> --cue '...'`).
6. **Dead weight** (stale paths, counts, status strings, SHAs) in a versioned area: update in
   place (step 7, "update"); never drop a reason.
7. **Sources nothing points to** (doctor: Sources): read each, treat what it says as
   candidates and run the procedure above. Then point the covering record at it (edge or
   `Evidence:` line), only after reading the whole source. A source that is really a handoff
   or a plan gets no record pointing to it: report it for `/fabrica:tidy`
   (`domain_handoffs_and_plans_are_never_sources_2026_11_15`).

Never in a maintenance run: delete a record,
supersede or contradict a `perspective: user` record, or move a record. Report each such
case under "for the user".

End with the integration report plus two lines:
`- maintained: <area>: <what changed>, ...` and `- for the user: <case> -- <why>` (left out when empty).

## Report

End with a short integration report for the caller to show the user. It is an interim
message, often one of several in a session: one line per candidate, then only what the
caller has to act on or check. Leave out every line that would say "none"; no file paths
(`pattern_archivist_report_is_an_interim_message_2026_10_24`).

```
Integration report
- <candidate, a few words> -> <new|update|supersede|confirm|contradict|drop> <id> in <area>/<topic>
- edges: <n>, back-references: <m>   (name an edge only for contradicts, a retype or an unlink)
- searched: <n> of <m> areas of the map in steps 3 and 6; left out: <area> -- <reason>
- back-references not written: <existing id> -- <reason>
- superseded: <old id> by <new id>
- merge candidates: <id> in <area> and <id> in <area> -- <same id | same content>
- open questions: <candidate>: "<withheld or unknown reference>" -- <what the text says about it>
- not written: <candidate> -- <reason, e.g. hand-kept INDEX in <area>, unversioned area>
- stale: <file or record that still says the old thing> -- <what to change>   (a task for the caller)
- third-time: <id> cue sharpened; missing pull point: <boundary>
- mem-dream: <ran on ... / proposals applied ...>   (only when it ran)
```
