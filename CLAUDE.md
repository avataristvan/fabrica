# CLAUDE.md

Agent-facing supplement to README.md: what is true now and bites in the first hour.
History and rationale live in `docs/records/` (start with `INDEX.md`, or ask the librarian agent).

## Map

- Layers: `ai_mem/domain/` → `application/` (one use case per file) → `infrastructure/`; imports flow downward only, CLIs and hooks are adapters on top. Full layout: `docs/reference/architecture.md`, hooks: `docs/reference/hooks.md`.
- Storage is the record files only (`FileMemoryRepository`): no database, no runtime dependencies (`dependencies = []`; extra `dev` = pytest). The MCP server, daemon and Chroma/BM25 backend are gone (tag `v0-last-mcp`); old records and sources still describe them.
- Areas: `infrastructure/areas.py` resolves the nearest ancestor with `docs/records/` and maps a linked worktree to its main checkout (`_to_main_checkout`); an area key is the area root as an absolute path. Edges are relative links in a record's closing `## Edges` section, also across areas (`docs/reference/record-format.md`).
- Topics in `docs/records/` are capabilities (`recall`, `integration`, `record-model`, `handoff`, …), not kinds of knowledge; one owner per record, the others link. Table and rule: `docs/records/README.md`. Never file under `general` or `architecture`.
- Sources: `docs/sources/<slug>.md` is frozen evidence (frontmatter `type/date/origin`); never edit a source body. `mem doctor` lists sources no record points to.
- Docs follow Diátaxis (`docs/tutorial/`, `how-to/`, `reference/`, `explanation/`); `README.md` is concept-first and must link every current doc. The method itself lives in `docs/fabrica/` (`core.md`, `patterns/`).
- Antigravity: the same repo is an `agy` plugin (`.antigravity-plugin/plugin.json`, root `hooks.json` → `ai_mem/hooks/agy.py`). `agents/*.md` is the source in Antigravity's frontmatter (`tools: [...]` with Antigravity's native names only, which it checks at run time and `agy plugin validate` does not; `model:` is Antigravity's tier, without it the agent inherits the caller's model; `claude-tools:` and `claude-model:` are Claude Code's); `claude-agents/` is its generated Claude Code copy (`python3 scripts/sync_claude_agents.py` after every agent edit; a test fails on drift), named in `.claude-plugin/plugin.json`. What differs per harness (tool names, paths, agent calls, model tiers) stands only in `reference/harness/<harness>.md`; skills and agents carry one neutral pointer line to it.
- The repo is the Claude Code plugin `fabrica@fabrica`: `agents/`, `skills/`, `reference/` (named as `${CLAUDE_PLUGIN_ROOT}/reference/...` in agent texts), `hooks/hooks.json` (every hook via `hooks/run.py <module>`), `bin/{mem,mem-dream}` (sh shims, system `python3`). No installer, no `pip install` needed; the legacy upgrade path is gone (tag `v1-last-upgrade-path`). `skills/handoff-protocol/SKILL.md` is the boundary contract; `reference/conventions.md` is the harness-neutral convention text for other LLMs (README "For agents" links it).

## Dev Commands

```bash
pip install -e ".[dev]"          # editable install (the plugin itself needs no pip install)
python -m pytest tests/ -q       # run tests
python3 -m ai_mem.hook           # SessionStart hook by hand (pipe a JSON payload on stdin)
mem add|link|unlink|delete|context ...   # write record files in the nearest area (docs/records/)
mem-dream --area <path> --dry-run   # preview what mem-dream would read, no API calls
python3 scripts/eval_setup/run.py --out <scratch> --model sonnet --repeats 3   # /fabrica:setup exit check (fresh claude -p, real HOME, project settings only)
```

## Gotchas

- Record format: `docs/reference/record-format.md`. There is no `todo` type; `mem add` also rejects `feedback`, `project`, `fact`, `dilemma` and untyped (the id `current_focus` takes any type). `cue` is the last frontmatter line.
- Delete without `ids` is refused. `record_access`, `delete_expired`, `delete_stale` are no-ops; `FileMemoryRepository.query` is keyword overlap, not semantic; `get_by_ids` silently skips missing ids.
- Inside the use cases an edge target is a name (`<name>` or `<rel>:<name>`); only `adr_markdown.py` + `record_links.py` turn it into a relative link and back. A link is rendered against where its target lies at write time; what moves later heals with `mem lint --fix` (`link-stale`), which also migrates older records (`legacy-refs`, `bare-id`).
- `mem move` (area to area) bypasses `AddMemoryUseCase` (its merge would reset metadata); incoming edges to a moved record go dangling. `mem move-area` renames first, then rewrites references; it refuses areas without git unless `--include-unversioned`. `mem retopic` (new topic folders inside an area) works on file text, not through the repository, so it never normalises a record.
- `mem-dream` calls the `claude` CLI with bare model aliases (`sonnet`, `haiku`), never versioned tags; `AI_MEM_DREAM_COMMAND` replaces the call.
- Hooks check or remind, never raise, never write stderr; `retro_check` and `focus_gate` only remind (`systemMessage` / `additionalContext`); only `librarian_status` blocks a stop, at most once (`stop_hook_active`). SessionStart pushes no content, only pointers. A Write/Edit of `FOCUS.md` without `/fabrica:reflect` in the session gets a reminder; writes through Bash bypass it.
- Plugin variables: `CLAUDE_PLUGIN_ROOT` reaches hooks and agent/skill bodies but NOT the Bash tool; `CLAUDE_PLUGIN_OPTION_<KEY>` reaches hooks only once a value is set, so every option needs a file/default fallback; `${user_config.KEY}` is not substituted in agent bodies. `bin/` is on a subagent's Bash PATH. SubagentStop `agent_type` for a plugin agent is `fabrica:<agent>`.
- Every team file carries the line "At this boundary follow the Fabrica handoff protocol (skill `fabrica:handoff-protocol`)."; external agents are never edited.
- Before you delete a plan under `docs/plans/` or mark its last chunk done: check that each chunk's decision is a record (a handoff or plan is never evidence; cite `<sha>:<path>`, which dies at a squash if unpushed, so the record carries its reason itself).
- Public repo: before a push that adds records or `docs/sources/`, check pseudonymisation: no project, client or person names in file names, texts or sources; people as roles, paths as `~/…`.
- The dev-team lives in its own plugin repo `ai-architecture/dev-team` and is edited there.

## Known noise

- Agent definitions and hooks keep the code they started with — changes show up only after a Claude Code restart (in Antigravity: after `agy plugin install ./fabrica` again and a new session; the install is a copy, not a link). Test changes with the modules or a fresh process.
- `tests/conftest.py` sets `AI_MEM_PATH` to a temp dir and unsets `AI_MEM_WORKSPACE_ROOT`; `tmp_repo` is an in-memory repository.
- A subprocess test that must see the worktree's code uses `python -I -S` with `sys.path.insert(0, root)`: under a pyenv editable install, plain `-I` still resolves `ai_mem` to the main checkout. `tests/test_stdlib_only.py` imports every `ai_mem` module that way (the stdlib check for `dependencies = []`).
