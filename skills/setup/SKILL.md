---
name: setup
description: "Wire the user's teams and CLAUDE.md to ai-mem: team by team, find each team's real boundaries and propose the one-line handoff-protocol hook-in; propose CLAUDE.md additions (routing line, session-start librarian rule) as a diff; judge a `mem doctor` report (which flagged teams have a real boundary, which hits are spurious); propose the docs layout of the documentation map; update a project set up earlier (format migration on approval, texts that name records by bare name). Proposes, never overwrites, applies only on approval, writes no records. Run it after installing the plugin, after a plugin update, after adding a team, or when `mem doctor` (Wiring, Docs) lists something."
---

# Setup

You set up the user's own configuration so that it uses ai-mem at the right moments. You propose; the user decides. Arguments (`$ARGUMENTS`) may name files, a directory, a `mem doctor` report, or one of the five parts below; then work only on what they name.

**Harness.** This skill runs in Claude Code and in Antigravity. Tool names below are Claude Code's. In Antigravity: `${CLAUDE_PLUGIN_ROOT}` is not expanded and means the plugin folder, the folder two levels above this file's path in your skills list (`~/.gemini/config/plugins/fabrica`); `Agent(subagent_type="fabrica:<name>", ...)` is `invoke_subagent` with the agent `<name>`, which runs in the background and reports with a message after your turn: where the text says to wait for it, say in one line what waits on it and end the turn; `mem` is `<plugin folder>/bin/mem` when it is not on `PATH`. The CLAUDE.md and `~/.claude/` parts below are Claude Code's; in Antigravity the counterparts are `AGENTS.md`/`GEMINI.md` and `~/.gemini/`, and this skill does not yet cover them: say so instead of guessing.

At this boundary follow the Fabrica handoff protocol (skill `fabrica:handoff-protocol`). Ask the librarian once, before the first proposal, with the area path and the teams you are about to examine: which records concern these teams' boundaries, and was a hook-in here tried or rejected before? If the librarian's areas line names another area or is missing, or its answer says `not read:` about the teams, react as the handoff protocol's §1 says before the first proposal.

## Rules

- **Propose, never overwrite.** Every change is shown first as a diff of the exact lines. Apply it only after the user approves it in this session, or when a standing instruction the user gave (in a CLAUDE.md or a message) says proposed changes of this kind are applied without asking; then quote that instruction when you apply. Silence, a question back, or approval of a different change is not approval. Without approval the file stays byte-identical.
- **Additions only.** Add lines; never reword, reorder or delete the user's existing text. Where a line already says the same thing in other words, propose nothing for it. One exception, in part 5 only: a record named by its bare name becomes its path or link, word for word otherwise.
- **Only files the user owns.** A file is the user's when it is a regular file in their `~/.claude/` or in a project's `.claude/` or CLAUDE.md, written by them. Never edit what ships with a plugin or a marketplace (anything under `~/.claude/plugins/`, a symlink into another checkout, a file whose frontmatter or header names another author or package), ai-mem's own agents and skills included. For such a file, report the boundary you found and leave it; there is no exclusion list, the judgment is made per file.
- **No records.** You do not run `mem add` or `mem link` and do not edit `docs/records/`. The one command that writes there is the format migration `mem lint --fix` in part 5, run only on approval. Project knowledge that should become a record goes into `record_candidates` for `/fabrica:reflect`, which hands it to the archivist. Findings about Fabrica itself (`mem doctor`, wiring, hooks, this skill) are never record candidates of the project.
- **No settings, no installer.** You do not edit `settings.json`; when one of them is the fix, name the command for the user to run.

## 1. Teams: one hook-in per real boundary

A team is a command, agent or skill that spawns other agents (`Agent(`, `subagent_type`) or reads or stores what earlier sessions decided. Discover them in `~/.claude/commands/*.md`, `~/.claude/agents/*.md`, `~/.claude/skills/*/SKILL.md` and the current project's `.claude/`. Order: teams that orchestrate other teams first (they spawn planners, coders, reviewers), then the agents and skills they spawn, then single skills. Work through one team at a time: read its file and every file it names for the roles it spawns, propose, wait for the decision, then go to the next.

A **real boundary** is an observable moment where one role hands work to another or starts work whose files are known:

- a task or chunk starts in a spawned role (the place is the prompt template that role receives, because a spawned agent starts cold and reads only its prompt and its own definition);
- a plan is drafted, before decomposing;
- a diff or draft goes to review;
- a skill is about to read or store what earlier sessions decided (before the first persona speaks, before the first draft);
- the gate after a role reports back, where its `[retro]` is collected for `/fabrica:reflect`.

Not a boundary: a role table, an introduction, a list of rules, every step of a loop, a place where nothing is handed over. One line per boundary; if two candidate places describe the same moment, take the one the receiving role actually reads.

At each real boundary propose exactly this line, verbatim:

```
At this boundary follow the Fabrica handoff protocol (skill `fabrica:handoff-protocol`).
```

Where a team already carries it, or the older form `(skill \`handoff-protocol\`)`, propose nothing new; for the older form propose only the prefix `fabrica:`. Where a team already asks the librarian at that moment in its own words, the line still goes in (it is what `mem doctor` checks), right before that text. Show each proposal as a diff with two lines of context and one sentence on why this moment is a boundary.

## 2. CLAUDE.md: routing line and session-start rule

Preferences that must act in every session belong in CLAUDE.md, not in records. Read the CLAUDE.md files that apply to the current work: the project's (nearest to the working directory) and the user's `~/.claude/CLAUDE.md`. If none exists at the project, propose a new file with only the two additions. Check what they already say, then propose at most these two additions:

- **Own area first.** Run `mem context` in the project root (the folder of the project's CLAUDE.md or its git root). When `area_root` is an ancestor of it, the project has no area of its own and its records would land in the ancestor's area, a catch-all the records rule out (`domain_area_path_is_the_address_of_knowledge_2026_10_10`: every record goes to the area of its topic, there is no catch-all level). Propose `mkdir -p <project root>/docs/records` and apply it on approval; an empty folder is not a record, so the No-records rule does not forbid it. The routing line then names the project's own `docs/records/`, never an ancestor's path. Skip this only when the user says the project shares the ancestor's area.
- **Routing line** (project CLAUDE.md), so a session knows where the history is:
  `History and rationale live in \`docs/records/\` (\`FOCUS.md\` = current focus, \`INDEX.md\` = catalogue); for "why is it like this / was this tried before?" ask the \`fabrica:librarian\` agent.`
- **Session-start librarian rule** (the user's CLAUDE.md, or the project's when the user wants it there only). It names an observable moment, not a category of work; a trigger that needs classifying the session first does not fire:
  `As soon as the user's first message sets the scope (which system or problem), ask the \`fabrica:librarian\` agent (model haiku) with the area path and 1-3 concrete questions before answering substantively. Ask again when the scope changes. Not for one-off commands.`

Place an addition at the end of the file or under an existing heading where it fits; never inside the user's sentences. Present both as one unified diff per file and ask for approval. Apply only as the Rules say; otherwise leave the file as it is and say so.

## 3. A `mem doctor` report: judge, do not repair

Use the report the user gives, or run `mem doctor` yourself. Its findings are keyword heuristics: hits that are not real problems are expected, and the Effect rates are not evidence of what a team achieves.

**Wiring, "teams without `handoff-protocol`".** The doctor flags every file whose text matches a signal (`Agent(`, `subagent_type`, `ai-mem`, `librarian`, `archivist`, `docs/records`, `mem_add`, `mem_query`) and lacks the substring `handoff-protocol`. For each flagged file, read it and decide:

- **real**: the file has a boundary as defined in part 1 (it hands work to a role it spawns, or reads or stores memory at a fixed moment). If the user owns it, go through part 1 for it. If not, report the boundary and leave the file.
- **spurious**: the signal is incidental. Examples: the word appears in another sense (a "librarian" persona of a story, "memory" of a device), the file is a copy an older ai-mem version installed that the plugin now replaces (the user removes it by hand), or a single-step tool that spawns nothing and stores nothing. Propose no hook-in; say in one line why the hit is spurious.

Give a verdict for every flagged file: path, real or spurious, the evidence (the line or the absence of a handoff), and the proposal or "nothing to change".

**Wiring, hooks.** "plugin enabled" is the target. Hooks still registered in `settings.json` next to the plugin fire twice: tell the user to remove the old hook entries from `settings.json` by hand, or to check out the tag `v1-last-upgrade-path` and run its `install.py --plugin-switch`.

**Records, Sources, State, Effect.** Lint findings, dangling edges, dead-weight candidates, unadopted hand-written records, sources awaiting the archivist, a stale `FOCUS.md`: none of these is yours to fix, and none is a record candidate. List them for the archivist's maintenance run in that area (it works the `mem doctor` findings in its write scope), or point the user to `/fabrica:reflect` when the fix is a handoff. Effect rates near zero for a role are a question for the user (has the step become ritual?), not a finding against the team.

## 4. Docs layout (after installing into a project)

The documentation map, `${CLAUDE_PLUGIN_ROOT}/reference/documentation_map.md`, says where each kind of content goes. Read it. Propose its folders only as they are needed, never as empty scaffolding: when the project already has experiments, plans or research lying loose in `docs/`, name the folders they would go to and hand the placing to `/fabrica:tidy`. When the project keeps raw data (logs, dumps, captures) or a `data/` folder exists and is not git-ignored, propose the `.gitignore` addition (`/data/`) as a diff; the folder layout inside it is the project's convention.

The review of the records comes at the push (`mem review`). Claude Code has no push event and the user often pushes from an IDE, so the reminder is git's own pre-push hook. Name it with the snippet; the user installs it (`.git/hooks/pre-push`, executable), you never do:

```sh
#!/bin/sh
# remind of the record review before a push; never blocks
if ! command -v mem >/dev/null 2>&1; then
  echo "fabrica: mem not on PATH, record review not checked" >&2; exit 0
fi
n=$(mem review --json 2>/dev/null | wc -l)
[ "$n" -gt 0 ] && echo "fabrica: $n record change(s) in this push; mem review lists them" >&2
exit 0
```

## 5. Update (after a Fabrica update, or for a project set up earlier)

What a project lacks is read from its files every time, not from a version stamp: run `mem doctor` from the area and use its Records, Docs and Not-concluded sections.

- **Mechanical** (a tool does it exactly): findings of the older record format (`legacy-refs`, `bare-id`, `link-stale`). Propose `mem lint --fix --area <area>`, say how many files it changes, run it on approval, then `mem lint` again. Nothing else in the area is touched.
- **Texts** (the project's own CLAUDE.md, `.claude/agents/`, `.claude/skills/`, listed under "names records by bare name"): propose per file a diff that replaces each bare record name with its path relative to the area (`docs/records/<topic>/<kind>/<name>.md`), and wording that the map has replaced (a todo record, a handoff as evidence, measurements in a handoff) with the map's term. Apply on approval. Files the user does not own are reported, not edited.
- **Content** (handoffs, loose docs, experiments without a conclusion): not yours; name `/fabrica:tidy` and, for a running experiment or an open conclusion, `/fabrica:reflect`.

Run it again after applying: an update is done when the Docs section lists nothing mechanical and nothing under texts.

## Close

End with a short list: per team the boundaries found and what was applied or left open; per CLAUDE.md the additions applied or left unapplied; per doctor finding the verdict. Then:

```
[retro]
learned: <what surprised you, or "nothing">
blocked: <what got in the way, or "nothing">
next: <suggested next step, or "nothing">
records_consulted: <paths of the records the librarian named that carried a decision, or "none">
record_candidates: <plain text: project knowledge that surfaced (e.g. why a team's boundary is where it is), or "none"; doctor findings and findings about Fabrica itself go to `next:`>
```
