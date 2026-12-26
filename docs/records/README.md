# Records

This directory is the record of this area: decisions, learnings, todos and `user` records, one Markdown file per entry. The files are the store; there is no database behind them. Records are not limited to software architecture; any topic (marketing, pricing, ops, ...) fits.

- **Layout:** `<topic>/<kind>/<id>.md`, kind `decisions/` (domain, pattern, anti-pattern), `learnings/` (observed facts), `todos/`, `user/`. `FOCUS.md` holds the current focus as plain text and is overwritten.
- **Filename = record id** (e.g. `domain_area_path_is_the_address_of_knowledge_2026_10_10.md`).
- **Who writes:** the archivist agent (via `/reflect`) and the user, through the `mem` CLI. Other agents ask the librarian and hand over record candidates.
- **Edges:** a decision based on a learning carries a `derived_from` edge to it; other edge types and cross-area edges are in `docs/reference/record-format.md`, together with the frontmatter schema and its fixed field order.
- **Superseded, not deleted:** a replaced record gets `superseded_by: <id>` and stays as history (`mem link NEW OLD --type supersedes`).
- **`INDEX.md`** is the entry point: a compact `id | area | type | title | status` table of every record. Read it first instead of grepping every file. The `mem` write commands keep it current; `mem lint --fix` rebuilds it.

## Topics: one folder per capability

| Topic | The question it answers |
|---|---|
| `recall` | How does knowledge arrive at the right moment? (librarian, cues, triggers) |
| `integration` | How is something new filed? (archivist, reflect candidates, mem-dream) |
| `record-model` | What is a record or an area, and how do they relate? |
| `handoff` | What crosses a boundary? (reflect, handoffs, plans, reviews, boundary hooks) |
| `distribution` | How does Fabrica get into an environment? (plugin, setup, upgrades) |
| `evaluation` | Does it work? (measurements and how to measure) |
| `upkeep` | How does the record stay healthy? (lint, doctor, tidy, moves, documentation map) |
| `identity` | What is Fabrica, and what holds everywhere? |
| `publication` | What becomes public, and in which form? |
| `development` | How is this repository itself built and tested? |

Each record has one owner: the capability whose behavior would change if the decision were reversed. The others link to it. There is no `general`; a record that fits nowhere is a sign that the cut needs another look.
