# Changelog

## 0.1.0 — 2026-11-01

Entries are newest first; a later entry can remove what an earlier one kept.

### Added: `mem retopic`

- `mem retopic ID... --topic T` or `--batch FILE` moves records of an area to new topic folders and repairs every link to and from them, in all areas and docs below `--root`. It changes only the `topic:` line and link paths, has a `--dry-run`, and refuses files git does not version. The archivist regroups an area with it, only on request and by the topic table in the area's `docs/records/README.md`.

### Added: standalone areas

- `docs/records/STANDALONE.md` marks an area whose records link nowhere outside its own subtree (no edge up into a parent area or sideways into a sibling; down into a child area is fine). `mem lint` and `mem doctor` report a leaving link as `standalone-link`, and the archivist does not set one.

### Changed: the archivist never references another project

- Records neither link nor mention records, paths or names of sibling or lower areas (other projects): no edge, back-reference or body link to or from them; such a case is described generically and a related record there is only reported. Areas above the home area may still be linked. Existing cross-project links and mentions in this repository's records were removed.

### Fixed: nested docs repo counts as versioned; `mem cites` sees a path that ends a sentence

- `is_versioned` (used by `mem doctor`, `mem cites --moved-to`, `mem move-area`) now asks git from `docs/records` itself, so a nested repo such as `docs/.git` inside a parent that excludes `docs/` versions the area. `mem cites` no longer takes a sentence's full stop into a plain path (`docs/handoff-x.md.`), so it finds the same handoff citations `mem lint` reports.

### Changed: retro_check and focus_gate remind instead of blocking

- `retro_check` no longer blocks a subagent stop: it still logs every checked stop and now returns a user-visible `systemMessage` naming the missing `[retro]` fields. `focus_gate` no longer denies a Write/Edit of `FOCUS.md`: a `PostToolUse` reminder (`additionalContext`) names `/fabrica:reflect` and the write stands; its `PreToolUse` and `Stop` registrations are gone and the reflect marker now lasts for the session. Only `librarian_status` still blocks a stop (once).

### Changed: frontmatter key `topic:` replaces `area:`

- The record key that names the topic folder (`docs/records/<topic>/<kind>/<id>.md`) is now `topic:`; `area:` was easily mistaken for an area (a folder holding `docs/records/`). The reader accepts both, the writer writes `topic:` at the old position, and the INDEX.md column is `topic`. `mem lint` reports a legacy `area:` as the fixable finding `legacy-topic-key` and `mem lint --fix` renames it and changes nothing else; both keys present with different values is `topic-conflict` (not fixable).

### Changed: the plugin is fabrica

- Plugin and marketplace are renamed `fabrica@fabrica` (was `ai-mem@ai-mem`): agents are `fabrica:<agent>`, skills `/fabrica:<skill>`. The Python package `ai_mem` and the `mem` command keep their names. `mem doctor` and the reflect reminder still accept the old names, so an installation that has not reinstalled is not reported as unwired.
- Record titles in INDEX.md drop a leading Markdown heading marker.

### Added: `mem move-area` and source commands

- `mem move-area OLD NEW --root DIR` renames or moves an area folder and rewrites every edge and text reference into and out of it; worktrees, editable installs, Claude Code project memory and config files that name the old path are reported, not touched.
- `mem source SLUG --status processed|unprocessed` sets a source's status (only that line changes); `mem link` accepts a source as target (not for `supersedes`); `mem find` lists sources.

### Removed: collection mode and the records home

- Collection mode of `FileMemoryRepository` (the repository now takes only the area resolver `records_dir_for`; the `db_path` argument is gone), the mapping file `adr_collection_roots.json`, the records home (`$AI_MEM_RECORDS_HOME`, `$AI_MEM_WORKSPACE_ROOT/ai-mem-records/<collection>`), `repo_context.py` (`detect_repo_context`, `GLOBAL_COLLECTION`, `WORKSPACE_COLLECTION`; `_to_main_checkout` moved to `infrastructure/areas.py`), and the `legacy_collection` field of `mem context --json` and `mem doctor --json` with its doctor line.
- The `mem-adr-sync` console script and `ai_mem/adr_cli.py`: `reindex --collection` was its last command. In an area, `mem lint --fix` rebuilds INDEX.md. `$AI_MEM_WORKSPACE_ROOT` stays as the default search root of `mem find` and `mem lint --fix`.

### Removed: the legacy upgrade path

- `install.py`, `uninstall.py`, `UPGRADING.md` and `docs/how-to/migrate-to-records.md`; the records_v1 migration (`mem-adr-sync migrate`, `records_migration.py`, `chroma_sqlite_reader.py`); the upgrade guard (`upgrade_guard.py`: the SessionStart line, `mem` exit 3, the `mem doctor` "Migration" section and JSON key `migration`); `scripts/upgrade_acceptance/`; the `chromadb` entry of the `dev` extra. `mem-adr-sync reindex` (also `--collection`) stayed until the removal of collection mode (above).
- The last version that carries the upgrade path is the tag `v1-last-upgrade-path`: an old installation checks out that tag, upgrades, then moves to `main`. The tag `v0-last-mcp` stays as the rollback to the MCP version.
- `tests/test_stdlib_only.py` keeps the `dependencies = []` check that lived in `tests/test_upgrade_guard.py`.

### Changed: agent definitions after a field report (librarian scope, archivist edges)

- `librarian` also reads `docs/*.md` (plans, handoffs) and says "not read: ..." when material is out of its reach.
- `archivist`: a resolved contradiction is unlinked and replaced by `confirms`; back-references are always written by the archivist, in any area; `mem add --id` is documented to keep edges; `mem find`/`Grep` is the fallback when `Glob` is missing.

### Removed: the MCP server, the daemon and the Chroma backend (cutover to the plugin)

- **Breaking:** `ai_mem/server.py` (`mem_*` MCP tools), the query daemon, `repository_factory.py` with the Chroma/BM25/Markdown-projection repositories (`AI_MEM_BACKEND=chroma`), the PreToolUse/UserPromptSubmit/PostToolUse push modules, `agent_context.py`, `session_stats.py`, `injection_log.py`, the use cases only the server called, `mem-adr-sync export`/`import`, `mem-dream --collection`/`--expert`, `agents.yaml` handling and `scripts/eval_pull/replay.py`. The last commit that has them is the tag `v0-last-mcp`.
- `pyproject.toml`: `dependencies = []`; the only extra is `dev` (`pytest`, plus `chromadb` for the migration test fixtures). The `chroma`, `hybrid` and `config` extras are gone.
- SessionStart prints `Area:`, `Records:` and the upgrade/doctor pointers; the `Active collection:` and `Expert collection:` lines and the verbose mode are gone.
- The records_v1 migration (`mem-adr-sync migrate`, stdlib sqlite reader, no extra) and `mem-adr-sync reindex` stayed (both removed later, above). The ChromaDB store on disk is never touched.
- `install.py` no longer registers an MCP server for Claude Code, Gemini CLI or Cursor; `install.py --plugin-switch` offers to remove the old registration, the `mcp__ai-mem__*` permissions and the retired push hooks. `UPGRADING.md` has part 2 of "MCP server -> plugin".

### Added: Claude Code plugin package (`ai-mem@ai-mem`)

- `.claude-plugin/plugin.json` and `marketplace.json`; `agents/` (`librarian`, `archivist`, `anchor-lint`, moved from `examples/agents/`), `skills/reflect/SKILL.md` (was `skills/examples/reflect.md`), `skills/handoff-protocol/`, `hooks/hooks.json` (all four hooks through `hooks/run.py`), `bin/mem` and `bin/mem-dream` (sh shims, system `python3`, no `pip install`). Names are namespaced: `ai-mem:librarian`, `/ai-mem:reflect`.
- Plugin options `retro_roles` and `doctor_cadence_days` reach the hooks as `CLAUDE_PLUGIN_OPTION_*`; the files and defaults of before stay the fallback. `retro_check` lists `ai-mem:anchor-lint`, not the bare name.
- SessionStart no longer stays silent when `~/.local/share/ai-mem` does not exist, so the `Area:` line works on a plugin-only machine.
- `install.py` no longer registers hooks, copies `/reflect` or links agents, skills and the navigation reference; `install.py --plugin-switch` and `uninstall.py` remove what older versions left in `~/.claude`. `UPGRADING.md` has part 1 of "MCP server -> plugin".

### Added: upgrade path for auto-updating installations (`UPGRADING.md`)

- `UPGRADING.md` walks an unattended agent through each breaking step with exact commands and
  explicit STOP conditions (a diverged `git pull --ff-only` is never merged or reset).
- SessionStart prints one `ai-mem upgrade pending` line first while a ChromaDB store exists
  without `.migrations/records_v1.done` (`ai_mem/upgrade_guard.py`, stdlib only).
- `mem-adr-sync migrate` reads the store read-only with stdlib `sqlite3`
  (`chroma_sqlite_reader.py`) and never writes it; an unknown schema or unapplied queued writes
  stop it with exit 1. `--apply` writes `records_v1.done` only for a plan without unplaced
  entries or conflicts, else exits 1. It no longer aligns Chroma metadata of auto-classified
  entries, and its store backup skips sockets (a running daemon's `daemon.sock` aborted it).
- **Breaking (packaging):** `chromadb` moved to the optional `chroma` extra, needed only for the
  `AI_MEM_BACKEND=chroma` rollback and `mem-adr-sync export`/`import`. `.[dev]` includes it.

### Added: `supersedes` edge — flag overtaken entries instead of deleting them

`mem_link(source_id=<new>, target_id=<old>, edge_type="supersedes")` marks `<old>` with
`superseded_by` / `valid_until` metadata. `mem_query` keeps returning it but flags it
(top-level `superseded_by` in the result) and appends the newest surviving successor before
ordinary edge targets. A superseded entry cannot supersede another (no cycles). `mem_dream`
no longer treats a `supersedes` target as protected by its edge or by `access_count`.
Note: edges are stored on the source entry only, so other edge types still surface from the
source's side alone — `supersedes` works from the target's side because of the metadata flag.

### Added: experience index — `cue` on entries, shown at SessionStart

Agents only fetched memory when an entry id already stood in their context (`scripts/eval_pull`),
so `SessionStart` now also prints a small `[experience index]`: up to 20 lines
`<situation> -> <entry id>: <title>`, derived on every read from entries whose metadata carries a `cue`.
- `mem_boost` takes an optional `cue` (one sentence, max 140 chars, whitespace collapsed; empty string clears it).
  `delta=0` records the cue without a boost. `/reflect` Step 3.1 asks for it.
- Membership is decided by the cue, not by `confidence`/`access_count`. Superseded and expired entries are
  left out, so the index cannot go stale. Over the cap, higher `boost_count`, then newer entries stay and a
  `(+N more cues)` line reports the rest.
- `session_start_index: false` in `agents.yaml` switches it off; it appears in default and verbose mode.

### Added: `mem_dream` proposes and applies LINK and SUPERSEDE

- **LINK** (`- LINK <source> -> <target> [type=<edge_type>]: <reason>`) documents a relationship between
  two entries instead of merging them; `auto_link=true` creates the edges. The valid types are derived
  from `EdgeType` (minus `supersedes`), so a new edge type cannot drift out of the prompt or the parser.
- **SUPERSEDE** (`- SUPERSEDE <new> -> <old>: <reason>`) flags the old entry via the `supersedes` edge;
  `auto_supersede=true` applies it. The old entry stays readable.
- Actions that cannot be applied — unknown ids, ids in different collections, invalid types, a source that
  is itself superseded — are listed under "Skipped" with their reason instead of being dropped silently.
- MERGE proposals whose entries share a `contradicts` or `supersedes` edge are flagged under
  "Merge Conflicts". Based on the LINK action and merge guard from the review branch, reworked for the
  current code (the branch itself is not mergeable: it predates the removal of the ML ranker).

### Breaking: SessionStart is pull-based by default

`SessionStart` used to push `current_focus` text, the `[available]` high-confidence
listing, expired-entry warnings, the entry-count delta, and recent git commits into
every session automatically. It now prints only a one-line routing hint (the active
collection, and a subagent's own `subagent.<name>` collection where applicable) —
retrieving anything else is a deliberate `mem_query`/`mem_get` call the agent makes.

**To restore the old behavior:** set `session_start_verbose: true` under `settings:`
in `~/.config/ai-mem/agents.yaml` (see `agents.yaml.example`).

This pairs with the `UserPromptSubmit`/`PreToolUse` push hooks retired earlier
(2026-09-12/13, see `docs/reference/hooks.md`) — SessionStart was the last remaining hook that
pushed memory *content* rather than routing.

`~/.config/ai-mem/agents.yaml`'s `inject_agents` no longer implies "this agent should
receive ai-mem content" — it only lets SessionStart's routing line recognize a custom
agent type and name its collection. Whether an agent actually uses ai-mem is now
decided per agent, in the agent's own prompt — see `examples/agents/`.

### Breaking: boost_count gate for [always-present] (commit 2088853)

Entries injected proactively at every session start (`[always-present]`) now require:

- `confidence > 0.9`
- `access_count ≥ 3`
- **`boost_count ≥ 1`** ← new

Existing entries (created before this change) have no `boost_count` key and will
no longer appear in `[always-present]` until they receive an explicit `/reflect` boost.

**Migration:** run once after `git pull`:

```bash
python3 scripts/migrate_boost_count.py --dry-run   # preview
python3 scripts/migrate_boost_count.py             # apply
```

The script sets `boost_count=1` for entries with `confidence ≥ 1.0` and
`access_count ≥ 3` — entries that were heavily used before the boost_count signal
existed. New entries (confidence = 0.7) are not affected.

---

### Breaking: confidence default changed from 1.0 to 0.7 (commit 7308f82)

New entries now start at `confidence = 0.7`. Upserts preserve the stored value.

**Effect:** New entries require 2 explicit `/reflect` boosts (`+0.1` each) to reach
`confidence > 0.9` and qualify for `[always-present]`.

No migration needed — existing entries are unaffected.

---

### Removed: ML ranker (commit a7110da)

`TorchMicroRanker`, `RankerRegistry`, `BuildFeaturesUseCase`, `TrainRankerUseCase`,
and the `[ml]` pip extra have been removed. The `mem_train` MCP tool no longer exists.

`QueryMemoryUseCase` now returns ChromaDB cosine results directly. Confidence lifecycle
(`/reflect` → `mem_boost`) is the replacement signal.

**Migration:** remove `pip install -e ".[ml]"` from any automation scripts. If you have
`.pt` ranker weight files in `~/.local/share/ai-mem/rankers/`, they can be deleted.

---

## Update procedure

```bash
cd ai-mem && git pull
python3 scripts/migrate_boost_count.py   # run after any update that lists a migration above
```

No reinstall needed — installed in editable mode.
