# Fabrica

**AI agents forget why.** Every session starts cold: the agent does not know what was decided last week, what already failed, or the reason behind either. So it proposes the dead end again, or quietly undoes a decision it never saw.

Fabrica is a practice that keeps those reasons in a record that the next session inherits, and brings them back at the moment they matter. The record is plain Markdown in your repository, so it belongs to you and not to a model: change the model, keep what was learned. This repository is the method and its plugin for Claude Code and Antigravity; the plugin's memory part is called ai-mem (Python package `ai_mem`, command `mem`). It is for people who run coding agents across many sessions, or several agents, on the same codebase.

**What it looks like.** From this repository's own record: asked *"Why doesn't the plugin inject memory before every edit?"*, the librarian answers:

> It did. Measured over 50 sessions, 348 edits injected about 67k tokens — 92% of the plugin's context footprint, whether relevant or not. Retired 2026-09-12.
> *(arch_decision_pretool_push_removed_2026_09_12)*

## The practice

Pushing memory into every prompt drowns the one decision that matters. Waiting for the agent to look things up does not work either — it does not look. Fabrica works at the boundaries of the work instead:

```mermaid
flowchart LR
    subgraph N["Session n"]
        direction TB
        C["Charter<br/><i>scope · terms · mode</i>"] --> W["Work"]
        W --> T["Taskly<br/><i>learned · blocked · next</i>"]
    end
    T -- record candidates --> A{{"Archivist<br/><i>integrates, supersedes</i>"}}
    A --> R[("The record<br/><i>decisions and learnings<br/>with their reasons</i>")]
    R -- "asked at the boundary" --> L{{"Librarian<br/><i>answers by judgment</i>"}}
    L --> M
    subgraph M["Session n+1"]
        direction TB
        C2["Charter"] --> W2["Work …"]
    end
```

- **At the start** of a session, a chunk or a review, the *charter* fixes scope, terms and mode, and an agent asks the **librarian**, which decides by judgment which records apply.
- **At the end**, a short retrospective (the *Taskly*: what was learned, what blocked, what comes next) hands record candidates to the **archivist**, the one default writer.
- **The record** keeps decisions and learnings with their reasons. Outdated ones are superseded, never deleted, because the reason something was wrong is knowledge too.

The name is the *fabrica ecclesiae*, the workshop that built and kept a cathedral across generations, with a lodge book each generation handed to the next — not a factory. Fabrica has the shape of Kaizen (reflect after the work, spread a lesson sideways, replace standard work when something better is found): [the core](docs/fabrica/core.md) · [the patterns](docs/fabrica/patterns/README.md), each with its status and evidence.

The charter, the handoff that carries only conclusions and the third-time rule come from Chelsea Troy's talk [*The Curse of Unbounded Contexts: Using Domains as LLM Consumers*](https://www.youtube.com/watch?v=J6OZhCTVgHI) (DDD Europe 2026). Her handoff keeps the state of the work and leaves out the history on purpose; the record is a second layer beside it, for the reasons. Fabrica's third-time rule is its own rule after her idea: a lesson confirmed a third time was relearned instead of remembered, so its cue gets sharper.

## How the plugin works

The plugin remembers the way an organisation does: through rituals at boundaries, not through a smarter index.

- **Records are files.** Decisions and learnings are Markdown files in the `docs/records/` of each *area* (a project or a topic). They are reviewable, greppable and versioned with the work, and you can write them by hand.
- **Two agents, one ritual.** The **librarian** is read-only and answers by judgment over the files, not by a similarity score. `/fabrica:reflect` writes the handoff and hands record candidates to the **archivist**, which integrates them: new, update, supersede, with the edges between records. Nothing is pushed into a prompt.
- **You review at the push.** `/fabrica:reflect` runs without stopping for questions; before you push, `mem review` lists the records the push would publish and flags machine paths, private names and commits a squash would orphan.
- **Hooks check that, roles decide how.** A few hooks check that the ritual happened and remind when it did not. `mem doctor` tells you whether the practice is still alive.

Read more: [Organisational memory](docs/explanation/organisational-memory.md) · [Areas and kinds of knowledge](docs/explanation/areas-and-kinds.md) · [Glossary](docs/reference/glossary.md).

**Does it work?** Not proven. The central claim — seniority lives in the record, not in the agent — was measured once and not confirmed; other parts held. [What we measured](docs/explanation/what-we-measured.md) states what is on probation, what is a hypothesis and what failed.

**Built with itself.** This repository was built the Fabrica way. Its own record is in [`docs/records/`](docs/records/README.md): more than 250 decisions and learnings, including the dead ends, the measurements and the decisions that were later superseded. [How Fabrica built itself](docs/explanation/how-fabrica-built-itself.md) follows four chains through it.

## Install

The plugin ships two agents you talk to (`fabrica:librarian`, `fabrica:archivist`), a reviewer helper (`fabrica:anchor-lint`, checks a diff against the records it must respect), the skills (`fabrica:reflect`, `fabrica:handoff-protocol`, `fabrica:setup`, `fabrica:tidy` (brings an area's documents into the [documentation map](reference/documentation_map.md) and closes handoffs)), the `mem` command (with `mem review` before a push), `mem-dream` (an optional pass that proposes record maintenance) and its hooks (lint at write time, the focus gate, the retro check, the librarian status check, the reflect reminder). It needs Python 3.10+ as `python3` on the PATH and nothing else: no `pip install`, only the standard library.

```bash
git clone https://github.com/avataristvan/fabrica.git
claude plugin marketplace add ./fabrica
claude plugin install fabrica@fabrica
```

Restart Claude Code, then run `/fabrica:setup` to wire your own agents and CLAUDE.md. Options (`retro_roles`, `doctor_cadence_days`) are set with `/plugin configure fabrica@fabrica` and default sensibly while unset, so the install's note that they are not yet set needs no action. To try it without installing: `claude --plugin-dir ./fabrica`.

**Antigravity.** The same checkout is also an Antigravity plugin (`.antigravity-plugin/plugin.json`, hooks in the root `hooks.json`): `agy plugin install ./fabrica`, then restart `agy`. The agents, skills and `mem` work there too; Antigravity has no SubagentStop event, so the retro check and the librarian status check do not run, and `mem-dream` calls the `claude` CLI unless `AI_MEM_DREAM_COMMAND` names another. Details: [Hooks, Antigravity](docs/reference/hooks.md#antigravity).

## Try it

Inside Claude Code and Antigravity, `mem` is on the PATH through the plugin. For a plain terminal, or when another installed `mem` comes first (`type -a mem`), link it once into a folder that is on your PATH:

```bash
mkdir -p ~/.local/bin
ln -s "$PWD/fabrica/bin/mem" "$PWD/fabrica/bin/mem-dream" ~/.local/bin/
```

Then record a first decision:

```bash
mkdir -p demo/docs/records && cd demo && git init -q
mem add --id domain_use_postgres_2026_10_12 --type domain --topic data \
  --text "Decision: use Postgres. Why: the team knows it. Scope: the backend."
git add -A && git commit -qm "First record"   # records are versioned with the work
mem lint
mem doctor
```

Then open Claude Code in `demo/` and ask: *"Ask the fabrica:librarian which database we use and why."* It answers from the record and names the record it relied on.

The [tutorial](docs/tutorial/first-records.md) walks through this step by step.

## `mem doctor`

`mem doctor` is a deterministic, read-only diagnosis of whether the practice is alive: do the record files lint clean, does every current doc describe the current system, is the focus up to date, do your agents and skills actually ask the librarian, and do their `[retro]` blocks name the records they consulted. It changes nothing except a timestamp, and the SessionStart hook reminds you to run it every two weeks. Details: [architecture](docs/reference/architecture.md#doctor-ai_memdoctorpy).

## Documentation

Organised by [Diátaxis](https://diataxis.fr/).

| | |
|---|---|
| **Tutorial** | [Your first records](docs/tutorial/first-records.md) |
| **How-to** | [Set up your teams and CLAUDE.md](docs/how-to/set-up.md) · [Manage records](docs/how-to/manage-records.md) · [Wire skills and agents](docs/how-to/wire-skills-and-agents.md) · [Develop the plugin](docs/how-to/develop.md) · [Try it in a clean container](docs/how-to/test-in-a-clean-container.md) |
| **Reference** | [Command-line reference](docs/reference/cli.md) · [Record format](docs/reference/record-format.md) · [Hooks](docs/reference/hooks.md) · [Architecture](docs/reference/architecture.md) · [Glossary](docs/reference/glossary.md) |
| **Explanation** | [Organisational memory](docs/explanation/organisational-memory.md) · [Areas and kinds of knowledge](docs/explanation/areas-and-kinds.md) · [What we measured](docs/explanation/what-we-measured.md) · [How Fabrica built itself](docs/explanation/how-fabrica-built-itself.md) · [Fabrica: the core](docs/fabrica/core.md) · [Fabrica: patterns](docs/fabrica/patterns/README.md) |
| **Evidence and history** | [`docs/sources/`](docs/sources/) (dated, frozen evidence: measurements, past designs, retired systems, past handoffs) · [The removed vector-database stack](docs/reference/chroma_rollback_backend.md) · [CHANGELOG](CHANGELOG.md) |
| **For agents** | [`CLAUDE.md`](CLAUDE.md) (what is true now) · [`skills/handoff-protocol/SKILL.md`](skills/handoff-protocol/SKILL.md) (the boundary contract) · [`agents/`](agents/) (the source; `claude-agents/` is its Claude Code copy, written by `scripts/sync_claude_agents.py`) · [`examples/agents/`](examples/agents/README.md) · [`reference/navigating_records.md`](reference/navigating_records.md) · [`reference/answering_from_records.md`](reference/answering_from_records.md) (what the librarian does, for any harness) · [`reference/writing_records.md`](reference/writing_records.md) (what the archivist does, for any harness) · [`reference/checking_anchors.md`](reference/checking_anchors.md) (what anchor-lint does, for any harness) · [`reference/documentation_map.md`](reference/documentation_map.md) (what goes where) · [`reference/conventions.md`](reference/conventions.md) (conventions for other harnesses) · [`reference/harness/`](reference/harness/) (tool names, paths and model tiers per harness: [Claude Code](reference/harness/claude-code.md), [Antigravity](reference/harness/antigravity.md)) |

## Update and uninstall

```bash
cd fabrica && git pull                   # update the checkout
claude plugin update fabrica@fabrica     # let Claude Code pick it up
claude plugin uninstall fabrica@fabrica  # remove the plugin
```

Your record files and the runtime state in `~/.local/share/ai-mem` are never touched.

Earlier versions kept memory in a vector database behind a tool server and had an upgrade path; see the [CHANGELOG](CHANGELOG.md). The tags `v0-last-mcp` and `v1-last-upgrade-path` are the last versions with each.
