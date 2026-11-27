# Librarian status line and loud failure of the history check

Brief: none (briefing: [../../handoff-2026-11-27.md](../../handoff-2026-11-27.md))
Task: Implement the briefing `docs/handoff-2026-11-27.md` (status: implementation-ready, all conclusions are confirmed scope decisions; open points: none). Target area: `/home/istvan/workspace/ai-architecture/fabrica`. Confirmed scope:
(3) `agents/librarian.md`: every answer starts with `Status: complete, areas: <paths read>` or `Status: degraded (<what could not be read / why>), areas: <paths read>`.
(4) A SubagentStop hook next to `ai_mem.hooks.retro_check` in `hooks/hooks.json` checks librarian output (agent_type `fabrica:librarian`) for the status line; missing line → feedback to the librarian (block once, respect `stop_hook_active`); `degraded` → clear notice to the main session. Hooks check or remind, never raise, never write stderr.
(5) The reaction rule lives once in `skills/handoff-protocol/SKILL.md`: on `degraded` (or areas not matching the area asked about) report to the user and ask whether to continue without the check; `skills/setup/SKILL.md` refers to it instead of restating it.
(6) `scripts/eval_setup/run.py`: grant the librarian read access to the plugin's `reference/` and allow `mem context` for the run so the eval exercises the history check; a run whose librarian reports `degraded` is invalid: excluded from results and listed in the report with its reason.
(7) Order: everyday path first (3–5), evals second (6). Tests via `python -m pytest tests/ -q`; docs (`docs/reference/hooks.md`, README links) stay consistent with the CLAUDE.md rules.
The user is AFK; the planner's own decisions are listed under "Planner decisions".

## Planner decisions (user AFK)

- **D1 Status-line grammar (shared contract).** First non-empty line of the librarian's answer, matched by one regex that lives in `ai_mem/hooks/librarian_status.py` as `parse_status(message) -> dict | None` (`{"status": "complete"|"degraded", "reason": str|None, "areas": str}`). Tolerated: leading/trailing whitespace and Markdown decoration (`*`, `` ` ``, `>`) around the line, case-insensitive keyword `status`. Not tolerated: the line anywhere but first. Why: Haiku sometimes breaks format (`learning_librarian_files_only_eval_chunk3_2026_10_11`, dropped `Relied on:` line); a bolded line is still machine-checkable, a buried one is not. `areas:` value is free text (comma-separated paths) running to the end of the line; `areas: none` is valid syntax.
  The regex (pinned; `re.IGNORECASE`, applied to one line):
  ```
  ^[\s>*`]*status\s*:\s*(?P<status>complete|degraded\s*\((?P<reason>.*)\))\s*,\s*areas\s*:\s*(?P<areas>\S.*?)[\s*`]*$
  ```
  `status` is normalised to `complete` / `degraded`; `reason` is greedy, so it runs to the last `)` before `, areas:` (nested parentheses survive). Two functions: `parse_status(message)` checks only the first non-empty line (the hook's contract); `find_status(text)` returns the first line anywhere in `text` that matches (the eval's extractor, D9, because tool_results can be wrapped). Accepted / rejected:

  | Line | Result |
  |---|---|
  | `Status: complete, areas: /a, /b` | complete, areas `/a, /b` |
  | `**Status: complete, areas: /a**` | complete, areas `/a` |
  | `status: Degraded (navigation reference missing), areas: /a` | degraded, reason `navigation reference missing` |
  | `Status: degraded (not read: foo (permission denied)), areas: none` | degraded, reason `not read: foo (permission denied)`, areas `none` |
  | `Status: complete` (no areas) | None |
  | `Status: complete, areas:` (empty) | None |
  | `Status: degraded, areas: /a` (no reason) | None |
  | `Status: complete (x), areas: /a` (reason on complete) | None |
  | first non-empty line is ```` ``` ```` or `Answer: …` | `parse_status` → None |
- **D2 Notice channel.** A `degraded` status, or a still-missing line after the one retry, is answered with a top-level `systemMessage` (user-visible). The librarian's own answer (which carries the status line) reaches the main model anyway; the reaction rule in the handoff protocol (Chunk 1) makes the main session act on it. No `hookSpecificOutput.additionalContext`: per the Claude Code hooks reference (code.claude.com/docs/en/hooks, checked 2026-11-27), SubagentStop's `additionalContext` goes to the *subagent*, and `systemMessage` is a user-facing warning with no documented path into the parent model; the docs name a `PostToolUse` hook on the `Agent` tool as the way into the parent. That route is outside the confirmed scope (SubagentStop) and is a BACKLOG candidate. Never `decision: block` for `degraded`: the librarian cannot fix an unreadable file by retrying.
- **D3 Missing line after the retry** (`stop_hook_active` true, still no line): no block (no loop), but a `systemMessage` "librarian answered without a status line; treat the history check as unverified". Why: the briefing's goal is "visible instead of silent"; a second silent miss would be exactly the silent failure.
- **D4 Matching agent type.** Exactly `fabrica:librarian` (CLAUDE.md: plugin agent_type is `fabrica:<agent>`). Not configurable via `retro_roles`: the librarian has no `[retro]` block and is a plugin-shipped agent (`domain_retro_default_roles_only_plugin_shipped_agents_2026_10_12`).
- **D5 No log file.** The hook writes no state (no `retro_log` line, no new JSONL). Wiring `mem doctor` to degraded rates is out of scope → BACKLOG candidate.
- **D6 Separate module, separate SubagentStop group.** New module `ai_mem/hooks/librarian_status.py` registered as a second group under `SubagentStop` in `hooks/hooks.json`, after the `retro_check` group (so `groups[0]` stays `retro_check`, as `tests/test_plugin_package.py` reads it). Why: retro_check's role list and log schema are a contract with `mem doctor`; mixing a second concern in would blur it.
- **D7 Where the "areas don't match" judgment sits.** In the reaction rule (handoff protocol), not in the hook: the hook does not know which area the caller asked about. The hook only checks syntax and `degraded`.
- **D8 Eval access.** `claude -p` gets `--add-dir <plugin_dir>/reference` and `--allowedTools "Bash(mem context:*)"` (in addition to the existing flags). Everyday sessions get no permission change (briefing conclusion 1, `learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12`).
- **D9 Eval degraded detection.** From stream-json: only the `tool_result` blocks (in `type: "user"` events) whose `tool_use_id` belongs to an assistant `tool_use` named `Agent` or `Task` with `input.subagent_type == "fabrica:librarian"`, plus user text blocks that contain `fabrica:librarian` or a `<task-notification>` (background returns arrive wrapped); each is searched with `find_status` from D1 (status line anywhere in the block, since wrappers may precede it), imported from this checkout (`REPO`). A block without a status line but with `Answer:` counts as `no-status-line`. A run is invalid if any librarian answer parses as `degraded`. Its reason is the parenthesised text. A run with no librarian answer found, or one without a status line, stays valid but its `librarian_status` field says `absent` / `no-status-line` (visible in the report, not excluded; the scope excludes only `degraded`).
- **D10 Majority with invalid runs.** `need` is computed over the valid runs of a part (`valid // 2 + 1`); a part with zero valid runs is `pass: false` with `"invalid": all`. Exit code 0 still requires every part to pass. Why: excluding a run must not silently turn a 1-of-3 into a pass, nor make a part with only invalid runs pass.

### Chunk 1: Status line in the librarian, reaction rule in the handoff protocol

**Status:** done (merge 97c56eb)   (orchestrator: running | done (merge <sha>) | blocked: <why>)
**Base:** af88daf0f1792324cd7cb5b5b2d30bdd2c96c55c   (orchestrator writes the sha at spawn)
**Scope:** `agents/librarian.md`, `skills/handoff-protocol/SKILL.md`, `skills/setup/SKILL.md`, new test file `tests/test_librarian_status_contract.py`.
**Depends on:** none
**Parallelizable with:** Chunk 2
**Model:** sonnet — prompt/doc text with a finished contract (D1), plus a small text-contract test.
**Decisions:**
- `docs/records/plugin/learnings/learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12.md` — no permission change for everyday sessions; the fix is visibility, not access.
- `docs/records/evaluation/learnings/learning_librarian_complete_on_citations_weak_on_completeness_2026_11_05.md` — completeness is the weak spot; naming the areas read lets the caller see a wrong area.
- `docs/records/workflow/learnings/learning_librarian_answer_must_be_in_before_first_edit_at_chunk_start_2026_10_31.md` — a failed librarian call is retried/reported before any edit, never worked around; the reaction rule must not contradict this.
- `docs/records/plugin/decisions/domain_write_threshold_also_stated_in_handoff_protocol_2026_11_23.md` — the handoff protocol is the place where boundary rules are stated once.
**Anchors:**
- `docs/records/architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md` — the reaction (ask the user) is the role's how; the hook (Chunk 2) only enforces that the line exists.
- `docs/records/architecture/decisions/pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md` — the duty lives in the skill + hook, not in a record.
- `docs/records/plugin/decisions/domain_hook_in_line_canonical_form_is_namespaced_2026_10_12.md` — setup's canonical hook-in line stays byte-identical.
- CLAUDE.md: "Every team file carries the line 'At this boundary follow the Fabrica handoff protocol …'" — do not alter that line in `skills/setup/SKILL.md`.
**Do not touch:** `hooks/`, `ai_mem/`, `scripts/`, `docs/records/`, `README.md` (its librarian quote is an abridged illustration, not the answer format), `tests/test_plugin_package.py` (Chunk 2 edits it), the canonical hook-in line wherever it appears.

**Implementation steps:**
1. `agents/librarian.md`, section "Answering": the reply shape becomes three lines, status first:
   ```
   Status: complete, areas: <absolute area paths whose docs/records/ you read>
   Answer: ...
   Relied on: ...
   ```
   and the degraded form `Status: degraded (<what could not be read / why>), areas: <paths read>`. State when `degraded` applies: the navigation reference could not be read; a file or area the question needs could not be read (permission denied, missing); the area named by the caller has no `docs/records/`; the question points at material outside the read scope ("not read: …" cases). `complete` means everything the question needed was readable — it says nothing about whether an answer was found ("Not documented" can be `complete`). The "Not documented" template also gets the status line. Replace the existing sentence "If that file cannot be read, say so in your answer ("navigation reference missing")" with: answer `Status: degraded (navigation reference missing), …`. Keep everything else in the file unchanged. Status line must be the first line, with nothing before it, no Markdown decoration.
2. `skills/handoff-protocol/SKILL.md`, §1: replace "answers `Answer:` / `Relied on:`" with the three-line shape and add one short paragraph **"Reacting to the status line"** (the single home of the rule): if the status is `degraded`, or its `areas:` do not include the area you asked about, stop before acting on the answer, tell the user what the librarian could not read (its reason, or the area mismatch) and ask whether to continue without the history check; do not treat its "Not documented" as a result. A `complete` status with a "Not documented" answer still means: go on. Mention that the `librarian_status` hook (Chunk 2) blocks once when the line is missing and shows a notice on `degraded`; the reaction is still the caller's.
3. `skills/setup/SKILL.md` line 10 (the paragraph after the canonical line): append one sentence referring to the rule, e.g. "If the librarian's status line says `degraded` or names another area, react as the handoff protocol's §1 says before the first proposal." Do not restate the rule; do not touch the canonical line.
   Also update the anchor-lint block in the same file (line ~78, `librarian answer: <the caller's Answer: / Relied on: for the changed paths>`) to `<the caller's Status: / Answer: / Relied on: …>`, so the status line travels to the reviewer.
4. New `tests/test_librarian_status_contract.py`: asserts that `agents/librarian.md` contains the literal `Status: complete, areas:` and `Status: degraded (`, that `skills/handoff-protocol/SKILL.md` contains `degraded` and the phrase "Reacting to the status line", and that `skills/setup/SKILL.md` contains a line with both `degraded` and `§1` (the new pointer; `handoff-protocol` alone is already there and proves nothing) but does NOT contain the phrase "continue without the history check" (proof it is not restated).

**Exit criterion:** `python -m pytest tests/ -q` green (report pass count); `grep -c "Status: complete, areas:" agents/librarian.md` ≥ 1 and `grep -c "Status: degraded (" agents/librarian.md` ≥ 2 (both templates + the nav-reference sentence; currently 0); `grep -c "Reacting to the status line" skills/handoff-protocol/SKILL.md` = 1 (currently 0); `grep -c "continue without the history check" skills/setup/SKILL.md` = 0; `git diff --stat` touches only the four Scope files.

**Coder prompt core:** This is Chunk 1 of a pre-approved plan (`/home/istvan/workspace/ai-architecture/fabrica/docs/plans/librarian-status-line/chunks.md`). Implement exactly this scope. Do not replan. Add the status line (grammar D1) to the answer shape in `agents/librarian.md`, write the one reaction rule into `skills/handoff-protocol/SKILL.md` §1 and a one-sentence pointer into `skills/setup/SKILL.md`, plus the text-contract test; why: a librarian that could not read or searched the wrong area currently answers "Not documented" silently (briefing `docs/handoff-2026-11-27.md`, conclusions 2–5).

### Chunk 2: SubagentStop hook `librarian_status`

**Status:** done (merge 7892b3f)   (orchestrator: running | done (merge <sha>) | blocked: <why>)
**Base:** af88daf0f1792324cd7cb5b5b2d30bdd2c96c55c   (orchestrator writes the sha at spawn)
**Scope:** new `ai_mem/hooks/librarian_status.py`; `hooks/hooks.json`; new `tests/hooks/test_librarian_status.py`; `tests/hooks/test_hooks_robustness.py` (add module to `MODULES`); `tests/test_plugin_package.py` (hooks.json assertion); `docs/reference/hooks.md`; `README.md` (one word list only, line ~58: "its hooks (lint at write time, the focus gate, the retro check, the reflect reminder)" gains "the librarian status check").
**Depends on:** none
**Parallelizable with:** Chunk 1 (disjoint files; the shared contract is the literal grammar in D1)
**Model:** sonnet — mechanical extension of the existing `retro_check` pattern with a finished contract; one short `claude -p` probe.
**Decisions:**
- `docs/records/architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md` — the hook checks THAT the line exists and surfaces `degraded`; it does not judge areas (D7).
- `docs/records/plugin/learnings/learning_subagentstop_fires_for_nested_subagents_2026_10_11.md` — a librarian spawned by a coder is checked too; no special handling needed.
- `docs/records/plugin/decisions/domain_retro_default_roles_only_plugin_shipped_agents_2026_10_12.md` — matching only the plugin's own `fabrica:librarian` (D4).
**Anchors:**
- `docs/records/plugin/decisions/pattern_hook_stdin_is_untrusted_2026_10_11.md` — non-string `agent_type` / `last_assistant_message` → no output; cap the reason text quoted back (≤ 300 chars).
- CLAUDE.md Gotchas: "Hooks check or remind, never raise, never write stderr; `retro_check` blocks at most once (`stop_hook_active`)" — same for this hook; use `ai_mem.hooks.run`.
- `tests/test_stdlib_only.py` / `test_hook_modules_import_nothing_beyond_the_stdlib` — stdlib only.
- `docs/records/plugin/decisions/domain_lint_after_write_treats_migration_findings_as_a_hint_2026_11_15.md` — precedent: non-blocking output is a hint, not a block (D2).
**Do not touch:** `ai_mem/hooks/retro_check.py` and its log schema; `agents/`, `skills/` (Chunk 1); `scripts/`; `docs/records/`; `.claude-plugin/plugin.json` (no new option, D4).

**Implementation steps:**
1. `ai_mem/hooks/librarian_status.py`, modelled on `retro_check.py` (module docstring stating the contract): `AGENT_TYPE = "fabrica:librarian"`; the D1 regex verbatim; `parse_status(message: str) -> dict | None` (first non-empty line only) and `find_status(text: str) -> dict | None` (first matching line anywhere), both public (Chunk 3 imports `find_status`); `handle(event)`:
   - `agent_type != AGENT_TYPE` or not a str → `None`.
   - status parsed, `complete` → `None`.
   - status `degraded` → `{"systemMessage": "Librarian degraded: <reason> (areas: <areas>). Its answer is not a complete history check; see the handoff protocol (§1, reacting to the status line)."}` (reason/areas capped). Never `decision`.
   - no status line, `stop_hook_active` not `True` → `{"decision": "block", "reason": "Start your answer with the status line: `Status: complete, areas: <paths read>` or `Status: degraded (<what could not be read / why>), areas: <paths read>`, then Answer: / Relied on:."}`.
   - no status line, `stop_hook_active is True` → `{"systemMessage": "Librarian answered without a status line; treat its history check as unverified."}` (D3).
   - `main()` → `run(handle)`.
2. `hooks/hooks.json`: add a second group to `SubagentStop` after the retro_check group: `{"hooks": [{"type": "command", "command": "python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/run.py\" ai_mem.hooks.librarian_status", "timeout": 10}]}`.
3. `tests/hooks/test_librarian_status.py`: complete → None; `**Status: complete, areas: /a**` → None (D1 tolerance); status on line 3 → block; degraded → systemMessage containing the reason, no `decision` key; missing → block once; missing + `stop_hook_active` → systemMessage, no `decision`; other agent type → None; non-str message → None; one parametrised test over every row of the D1 table for `parse_status`; `find_status` finds a status line on line 3 of a wrapped block and returns None when there is none.
4. `tests/hooks/test_hooks_robustness.py`: add `"librarian_status"` to `MODULES` AND to the second hard-coded list, the import string in `test_hook_modules_import_nothing_beyond_the_stdlib` (`import ai_mem.hooks.retro_check, …`); also add one hostile stdin with `"agent_type": "fabrica:librarian"` and a non-string message.
5. `tests/test_plugin_package.py::test_hooks_json_runs_every_enforcing_module_through_the_runner`: additionally assert `hooks["SubagentStop"][1]["hooks"][0]["command"].endswith("ai_mem.hooks.librarian_status")` (keep the existing `groups[0]` assertion).
6. Probe (one fresh process, scratch dir, not the repo): in a scratch git repo with `docs/records/` run `claude -p --plugin-dir <this chunk's worktree> --setting-sources project,local --output-format stream-json --verbose "Ask the fabrica:librarian agent: what is in FOCUS.md?"`. Chunk 1's librarian text is NOT in this worktree, and `--plugin-dir` outside cwd is the setup where the nav-reference read is denied, so expect: the hook blocks once (no status line), then emits the D3 `systemMessage`. The probe's criterion is only: the hook fired, blocked once, and the `systemMessage` event shape in stream-json is recorded (in `[retro]` and in the hooks.md row). The end-to-end check with Chunk 1's text is Chunk 3's required smoke run. Do not add `hookSpecificOutput.additionalContext` (D2: it would reach the librarian, not the parent); hooks.md says the notice is user-visible and the parent sees the status line in the librarian's answer itself. If the probe cannot run (no `claude` / no login), note it in `[retro] blocked:` and ship with `systemMessage` only.
7. `docs/reference/hooks.md`: intro sentence "the SessionStart routing hook and three enforcing hooks (SubagentStop, PostToolUse, Stop)" (already stale) → "the SessionStart routing hook and five enforcing modules (`retro_check`, `librarian_status`, `lint_after_write`, `focus_gate`, `reflect_reminder`)"; add a table row `SubagentStop` | `librarian_status` (does: first line must be the status line; missing → block once, after the retry a `systemMessage`; `degraded` → `systemMessage` naming reason and areas; never blocks on `degraded`; only `fabrica:librarian`; writes no state; the reaction lives in the handoff protocol); Registration: "five modules on six events" → "six modules on six events".
8. `README.md`: only the hook list in the "plugin ships" sentence gains "the librarian status check". No other README change.

**Exit criterion:** `python -m pytest tests/ -q` green (report pass count, the new tests included); `echo '{"agent_type":"fabrica:librarian","last_assistant_message":"Answer: x"}' | python3 hooks/run.py ai_mem.hooks.librarian_status` prints a JSON with `"decision": "block"` and exits 0 with empty stderr; the same with `"Status: degraded (navigation reference missing), areas: /x\nAnswer: y"` prints a JSON with `systemMessage` and no `decision`; `grep -c "librarian_status" hooks/hooks.json docs/reference/hooks.md` ≥ 1 each (currently 0); `grep -c "five modules" docs/reference/hooks.md` = 0; probe result (or why it could not run) in `[retro]`.

**Coder prompt core:** This is Chunk 2 of a pre-approved plan (`/home/istvan/workspace/ai-architecture/fabrica/docs/plans/librarian-status-line/chunks.md`). Implement exactly this scope. Do not replan. Add `ai_mem/hooks/librarian_status.py` (pattern: `ai_mem/hooks/retro_check.py`), register it as a second SubagentStop group in `hooks/hooks.json`, test it and document it in `docs/reference/hooks.md`, following decisions D1–D6 in the plan; why: the status line is only useful if a missing line is caught deterministically and a `degraded` one is visible to the user (briefing `docs/handoff-2026-11-27.md`, conclusion 4).

### Chunk 3: Setup eval exercises the history check, degraded runs are invalid

**Status:** done (merge 26738ad) — exit criterion "smoke run ≠ degraded" not met, see Chunk 4   (orchestrator: running | done (merge <sha>) | blocked: <why>)
**Base:** 7892b3fd448c6cc0dd38af6d00f58242a7769e33   (orchestrator writes the sha at spawn)
**Scope:** `scripts/eval_setup/run.py`, `scripts/eval_setup/README.md`, new `tests/test_eval_setup_status.py`.
**Depends on:** Chunk 1 (the librarian emits the line), Chunk 2 (`parse_status` in `ai_mem/hooks/librarian_status.py`)
**Parallelizable with:** nothing
**Model:** sonnet — bounded change to one script with a finished contract (D8–D10); stream-json parsing is the only fiddly part and is pinned by a unit test.
**Decisions:**
- `docs/records/plugin/learnings/learning_librarian_reads_nav_reference_in_installed_plugin_2026_10_12.md` — the denial is `claude -p --plugin-dir` specific, so the access grant belongs in the eval only (D8).
- `docs/records/plugin/learnings/learning_claude_p_json_result_is_last_message_grade_stream_json_2026_10_12.md` — the librarian's answer sits in an earlier event; scan the whole stream (D9).
- `docs/records/evaluation/decisions/domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23.md` — the added flags must not read anything from `~/.claude`; `--add-dir` names the plugin dir under test only.
**Anchors:**
- `docs/records/evaluation/decisions/domain_evals_ship_own_fixtures_read_nothing_from_user_home_2026_11_23.md` — see above.
- `docs/records/plugin/learnings/learning_setting_sources_drops_user_claude_md_for_claude_p_2026_10_12.md` — keep `--setting-sources project,local`.
- `docs/records/evaluation/decisions/domain_archivist_acceptance_closed_fail_use_carries_2026_10_13.md` — an invalid run is reported with its reason, not silently rerun.
**Do not touch:** `ai_mem/` (import `parse_status`, do not copy it), `agents/`, `skills/`, `hooks/`, other `scripts/eval_*`, `docs/records/`.

**Implementation steps:**
1. `claude()` in `run.py`: add `--add-dir str(plugin_dir / "reference")` and `--allowedTools "Bash(mem context:*)"` to `cmd` (D8). Keep every existing flag.
2. Import the parser from `REPO` (the checkout running the script), not from `--plugin-dir`: `sys.path.insert(0, str(REPO))` at module top, then `from ai_mem.hooks.librarian_status import find_status`.
3. In `claude()`, besides assistant texts, collect librarian answers per D9: remember the ids of assistant `tool_use` blocks named `Agent`/`Task` with `input.subagent_type == "fabrica:librarian"`; for `type == "user"` events take the `tool_result` blocks with those `tool_use_id`s (their `content` is a str or a list of `{"type":"text","text":...}`) and user text blocks containing `fabrica:librarian` or `<task-notification>`; run `find_status` on each; non-None → that dict; None but contains `Answer:` → `{"status": "no-status-line"}`; else skip. Return them as `"librarian": [...]`. Put this extraction in a pure function `librarian_answers(stream_lines: list[str]) -> list[dict]` so it is unit-testable.
4. `run_one`: derive `librarian_status` = `degraded` if any answer is degraded (both calls of a resumed part count), else `complete` if any is complete, else `no-status-line` if any, else `absent`; `invalid_reason` = the degraded reasons joined; write both into the per-run JSON and the returned row.
5. `main`: extract a pure `part_summary(rows: list[dict], repeats: int) -> dict` (mandatory, it carries D10): per part, `valid` = rows without `invalid_reason`; `need = valid // 2 + 1`; `pass = valid > 0 and passed_valid >= need`; summary gains `"invalid": [{"part","run","reason"}]` and per part `"valid": n`. Printed report: each invalid run on its own line `INVALID <part> run <n>: <reason>`, its pass/fail not counted; per-part line shows `passed/valid (of repeats)`.
6. `tests/test_eval_setup_status.py`: import `scripts/eval_setup/run.py` via `importlib.util.spec_from_file_location`; feed `librarian_answers` hand-written stream-json lines (an assistant `tool_use` `Agent` with `subagent_type: fabrica:librarian` + its `tool_result`): str content `Status: degraded (navigation reference missing), areas: /x` → one degraded entry with that reason; list-shaped content with a wrapper line before `Status: complete, areas: /x` → complete; a background shape (user text `<task-notification>…<result>Status: degraded (x), areas: /y…`) → degraded; an assistant text containing `Status: degraded (` (main session quoting) → ignored; a `tool_result` of a `Read` tool containing `Answer:` → ignored; a librarian `Answer:` without status → `no-status-line`. `part_summary`: 3 runs, 1 invalid, 1 pass of 2 valid → fail; 2 of 2 valid → pass; all invalid → fail.
7. `README.md` of the eval: "Setup of a run" names the two new flags and why (librarian reads `reference/navigating_records.md`, main session may run `mem context`; everyday sessions need neither); a new "Invalid runs" paragraph (D9/D10); the summary JSON fields `invalid`, `valid`, `librarian_status`.
8. Do NOT run the full eval. One smoke run is REQUIRED (it is the only proof of the premise, and the first end-to-end check of Chunks 1+2): `python3 scripts/eval_setup/run.py --out <scratch dir> --model sonnet --parts doctor --repeats 1 --plugin-dir <this worktree>`. Report its `librarian_status` (and reason) in `[retro]`. If it is `degraded` because `mem` is not on the main session's PATH or the reference read is still denied, adjust only the flags in step 1 (e.g. `Bash(<plugin_dir>/bin/mem context:*)`, or `--add-dir` on the plugin root) and rerun once; if it is still degraded, report `blocked: smoke run degraded — <reason>` instead of shipping.

**Exit criterion:** `python -m pytest tests/ -q` green (report pass count, incl. `tests/test_eval_setup_status.py`); the required smoke run's per-run JSON shows `librarian_status` ≠ `degraded` (quoted in `[retro]`), or the chunk reports blocked; `python3 scripts/eval_setup/run.py --help` exits 0; `grep -c "add-dir" scripts/eval_setup/run.py` ≥ 1 and `grep -c "mem context" scripts/eval_setup/run.py` ≥ 1 (both currently 0); `grep -c -i "invalid" scripts/eval_setup/README.md` ≥ 1 (currently 0); `git diff --stat` touches only the three Scope files.

**Coder prompt core:** This is Chunk 3 of a pre-approved plan (`/home/istvan/workspace/ai-architecture/fabrica/docs/plans/librarian-status-line/chunks.md`). Implement exactly this scope. Do not replan. In `scripts/eval_setup/run.py` grant the librarian `--add-dir <plugin>/reference` and allow `Bash(mem context:*)`, extract librarian answers from stream-json with `parse_status` from `ai_mem/hooks/librarian_status.py`, and exclude runs whose librarian reported `degraded` from the majority while listing them with their reason (D8–D10); why: the setup eval's history check was silently denied in every run, so its results never covered that path (briefing `docs/handoff-2026-11-27.md`, conclusion 6).

### Chunk 4: Narrow `degraded` to the librarian's own scope; narrow the eval extractor (orchestrator follow-up)

**Status:** done (merge 2f3d587); smoke run doctor: complete, valid 1/1, pass
**Base:** 26738ad624bc2b1660d705afa5c759793e7619bf
**Origin:** Chunk 3's required smoke run (`--parts doctor`, twice) came back `degraded` with reasons like "not read: .claude/commands/release-train.md … outside the records read scope". The nav-reference grant works. Cause: Chunk 1 (plus its review fix) made "the question points at material outside the read scope" a `degraded` case, so a librarian asked about non-record files is always degraded and the doctor part can never be valid. That contradicts the briefing's terminology: a *silent failure* is an unreadable navigation reference or the wrong area searched, not a question that also mentions files outside records. **Orchestrator decision (user AFK, to ratify):** `degraded` = something inside the librarian's own read scope could not be read (navigation reference, `docs/records/` of the asked area or a record/edge target it needs, the asked area has no `docs/records/`). Material outside its scope (code, `.claude/`, CLAUDE.md, a doctor report) is not degraded: it stays `complete` and the answer names it in `Answer:` as "not read (outside the records scope): …".
**Scope:** `agents/librarian.md`, `skills/handoff-protocol/SKILL.md` (only if its §1 text restates the out-of-scope case), `tests/test_librarian_status_contract.py`, `scripts/eval_setup/run.py`, `scripts/eval_setup/README.md`, `tests/test_eval_setup_status.py`.
**Depends on:** Chunks 1–3 (merged)
**Parallelizable with:** nothing
**Model:** sonnet
**Do not touch:** `ai_mem/`, `hooks/`, `docs/records/`, the canonical hook-in line, other evals.

**Implementation steps:**
1. `agents/librarian.md`: rewrite the degraded conditions per the decision above; the sentence at ~line 30 ("points at material you may not read … `Status: degraded (not read: …)`") becomes: material outside your read scope is named in `Answer:` as "not read (outside the records scope): …" and does not make the status degraded; a file inside the scope that could not be read still does. Keep everything else.
2. `skills/handoff-protocol/SKILL.md`: adjust only if it restates the old out-of-scope rule.
3. `tests/test_librarian_status_contract.py`: assert `agents/librarian.md` contains "outside the records scope" and no longer maps "not read" outside-scope material to degraded (e.g. the literal `Status: degraded (not read:` is absent).
4. `scripts/eval_setup/run.py` `librarian_answers`: drop the broad user-text branch ("user text containing `fabrica:librarian`"); keep librarian Agent/Task `tool_result`s and user text containing `<task-notification>` only (reviewer finding 1 of Chunk 3: loaded skill/agent text quoting a status line would give a false degraded). Update README wording and tests (a user text naming `fabrica:librarian` with a quoted `Status: degraded (` line → ignored).
5. Required smoke run again: `python3 scripts/eval_setup/run.py --out <scratch> --model sonnet --parts doctor --repeats 1 --plugin-dir <worktree>`, foreground. Quote `librarian_status` and the part result. If still degraded, report the reason, do not loop more than one rerun.

**Exit criterion:** pytest green (pass count); smoke run per-run JSON `librarian_status` ≠ `degraded` (quoted), or blocked with the reason; `grep -c "outside the records scope" agents/librarian.md` ≥ 1; `grep -c "Status: degraded (not read:" agents/librarian.md` = 0.

### Chunk 5: Roll the status line back to `Areas read:` (user decision)

**Status:** done (merge 0a09147); smoke run doctor valid, areas line parsed
**Base:** 7b3e65464f0776699c3890ca1436ec1f5fab2ca7
**Origin:** User decision after the run (2026-11-27): `degraded` is dropped. Its value was marginal: the real everyday failure (ExoDeck) was a wrong area, which the areas list shows; unreadable in-scope files occurred practically only in `claude -p` evals; the SubagentStop notice was never observed under `--plugin-dir`. Kept: the areas line, the hook that checks it exists, the reaction rule, the eval's invalid-run handling (with a new criterion).
**Scope:** `agents/librarian.md`, `skills/handoff-protocol/SKILL.md`, `skills/setup/SKILL.md` (only if it mentions degraded or the status line), `ai_mem/hooks/librarian_status.py`, `tests/hooks/test_librarian_status.py`, `tests/hooks/test_hooks_robustness.py` (only payload text if needed), `tests/test_librarian_status_contract.py`, `docs/reference/hooks.md`, `docs/reference/glossary.md`, `scripts/eval_setup/run.py`, `scripts/eval_setup/README.md`, `tests/test_eval_setup_status.py`.
**Depends on:** Chunks 1–4 (merged)
**Parallelizable with:** nothing
**Model:** sonnet
**Do not touch:** `docs/records/` (the archivist supersedes the degraded records afterwards), `hooks/hooks.json` (registration stays), the canonical hook-in line, other evals.

**New contract (pinned):**
- The librarian's answer starts with exactly one line `Areas read: <comma-separated absolute area paths>` (or `Areas read: none`), then `Answer:` and `Relied on:`. Tolerated around the line as before: whitespace and Markdown decoration (`*`, `` ` ``, `>`), case-insensitive `areas read`. The line-length cap stays (reject over 2000 chars).
- Anything the question needed that could not be read (navigation reference, a record, permission denied, the asked area has no `docs/records/`) and anything outside its scope is named inside `Answer:` as `not read: <what> (<why>)`. No `Status:`, no `complete`/`degraded` anywhere.
- `ai_mem/hooks/librarian_status.py` (keep the module name): `parse_areas(message) -> list[str] | None` (first non-empty line only) and `find_areas(text) -> list[str] | None` (first matching line anywhere; also matches right after a `<result>` tag on the same line, so the eval needs no normalisation hack). `handle`: other agent / non-str agent_type → None; line present → None; missing and not `stop_hook_active` → block once with a reason naming the line format; missing and `stop_hook_active` → `systemMessage` "librarian answered without an Areas read line; treat its history check as unverified". A non-str message of the librarian counts as missing. No degraded branch.
- Reaction rule (handoff-protocol §1, heading renamed "Reacting to the areas line"): if `Areas read:` does not include the area you asked about, or the line is missing, or `Answer:` says `not read:` about something your question depends on: re-ask once if the cause may be transient, then tell the user and ask whether to continue without the history check. Otherwise go on ("Not documented" is a valid result).
- Eval (`scripts/eval_setup/run.py`): a run is invalid when (a) the stream's result event lists `permission_denials` for `Read`, `Grep` or `Glob` (reason: the denied paths), or (b) a librarian answer has no `Areas read:` line or says `Areas read: none` (reason: "librarian areas line missing" / "none"). `librarian_status` per run becomes `areas` / `missing` / `absent` (plus the merged areas list); `invalid_reason` as before; `part_summary` / D10 majority unchanged. Keep the `--add-dir` and `Bash(mem context:*)` flags. Drop the `<result>` newline hack if `find_areas` handles it.
- Glossary: one row **areas line**: "The first line of every librarian answer, `Areas read: <paths>`. It shows the caller whether the right area was searched; what could not be read is named in the answer as `not read:`." Not to be confused with: "a verdict on the answer". No `degraded` row.

**Implementation steps:** rewrite the files above to the contract; remove every `Status: complete` / `Status: degraded` / `degraded` mention in scope (grep). Update the tests: an accepted/rejected table for `parse_areas`; `find_areas` on `<result>Areas read: /x` (same line) and on line 3; eval: permission-denial invalid, missing-line invalid, valid run. One required smoke run as in Chunk 4 (`--parts doctor --repeats 1 --plugin-dir <worktree>`, foreground, tee the raw stream) and grep the raw stream for SubagentStop/systemMessage again.

**Exit criterion:** pytest green (pass count); `grep -rn -i "degraded" agents skills ai_mem scripts docs/reference tests` empty; `grep -c "Areas read:" agents/librarian.md` ≥ 2; smoke run valid with a non-empty areas list (quoted), or blocked with the reason.

## Spawn Order

Sequential (dependencies):
- Chunk 1 + Chunk 2 → two `the-coder` spawns in the same message (model sonnet each; each implements + runs its own review-fix loop) → reflect gate for both → Chunk 3 → the-coder (sonnet) → reflect gate.

Parallel possible:
- Chunk 1 + Chunk 2 simultaneously (disjoint files; Chunk 1 owns `agents/`, `skills/`, `tests/test_librarian_status_contract.py`; Chunk 2 owns `ai_mem/hooks/`, `hooks/`, `tests/hooks/`, `tests/test_plugin_package.py`, `docs/reference/hooks.md`, `README.md`).
  → spawn two Agent calls in the same message with subagent_type="dev-team:the-coder"

**Before the first spawn (orchestrator):** this plan file is untracked and a worktree branches from the remote default branch (workspace CLAUDE.md), so either commit `docs/plans/librarian-status-line/chunks.md` (the user controls commits: only on their go) or paste the full chunk entry into each coder prompt. Write the `Base:` sha. The briefing `docs/handoff-2026-11-27.md` is tracked; check it is pushed, or paste the relevant conclusions too.

**Reflect gate:** Between every chunk. The coder's [retro] (including its `reviewer_findings`/`applied`/`skipped` fields) surfaces path corrections, API surprises, and scope drift before they propagate into the next chunk. Before Chunk 3: check that Chunk 2's `parse_status`/`find_status` match D1 and that its probe did not change D2. At the end: report D2 to the user as a deviation to ratify (briefing conclusion 4 says "notice to the main session"; the hook can only make it user-visible, the parent model sees the status line in the librarian's own answer).

## Tech-lead review

Reviewer: general-purpose agent on sonnet with the skill's tech-lead prompt (the `dev-team:the-coder` agent type was not available in this session). Verdict: executable with fixes. All findings worked in:

1. Chunk 2 probe depended on Chunk 1's librarian text (parallel worktree lacks it) → probe criterion rewritten to "hook fired, blocked once, systemMessage shape recorded"; end-to-end check moved to Chunk 3's required smoke run.
2. D1 grammar was unpinned → regex and an accepted/rejected table added to D1 (nested parentheses, missing/empty areas, no reason, fence line); Chunk 2 tests cover every row. Model stays sonnet because the contract is now fixed.
3. Eval extraction assumed the status line is the first line of a tool_result; background returns are wrapped → `find_status` (any line) added beside `parse_status`; D9 limits extraction to librarian Agent/Task tool_results and task-notification texts; tests include wrapped, background and `Read`-tool noise shapes.
4. Chunk 3 never verified its premise; `mem` may not be on the main session's PATH → one `--parts doctor --repeats 1` smoke run is required, with a bounded flag fallback and a blocked report; `part_summary` is mandatory and tested.
5. Plan untracked vs. worktrees branching from remote → orchestrator note before the first spawn (commit on the user's go, or paste chunk text).
6. Second hard-coded module list in the stdlib-import test → added to Chunk 2 step 4; hooks.md intro wording given explicitly; D2 flagged as a deviation for the user at the end, PostToolUse-on-Agent route listed as BACKLOG candidate.
7. Chunk 1 checks too weak / anchor-lint block → setup assertion now requires a line with `degraded` and `§1`; the anchor-lint `librarian answer:` line in handoff-protocol is updated to carry the status line.

## Record candidates

- Decision: the librarian's answer starts with a machine-checkable status line naming the areas read; `degraded` is surfaced by a SubagentStop hook as a user-visible notice, never a block. Why: a librarian that could not read or searched the wrong area answered "Not documented" silently (ExoDeck); retrying cannot fix an unreadable file. Alternatives weighed: block on degraded (would loop / pressure the librarian into fake completeness); main-session-only judgment (not deterministic). Scope: plugin, librarian + hooks.
- Decision: a setup-eval run whose librarian reports `degraded` is invalid and the majority is computed over valid runs only. Why: excluding without re-basing would turn a 1-of-3 into a pass. Scope: evaluation, `scripts/eval_setup/`.
- BACKLOG (not a record): a `PostToolUse` hook on the `Agent` tool could put the degraded notice into the parent model's context (the only documented route); and `mem doctor` could report degraded rates if the hook logged (D5).
- Chunk 1 (coder/reviewer): the reaction rule retries once on a possibly transient failure and treats a missing status line as a failed call, before asking the user. Open: unattended `claude -p` runs have nobody to ask; the rule needs defined stop/continue behaviour there (the-coder_stop_list_complete_both_directions) → BACKLOG.
- Chunk 1 learned: plan step 3 was partly stale (anchor-lint block is in handoff-protocol, not setup); check chunk steps against real file content before spawning.
- Chunk 2 decision: a SubagentStop contract hook treats an unusable (non-string) message of the checked agent as a missing line (block once, then systemMessage), not silence. Touches pattern_hook_stdin_is_untrusted_2026_10_11.
- Chunk 2 learning: a pinned status-line regex needs a line-length cap (reject, not truncate): a lazy group plus optional trailing class is quadratic; truncation turned a hostile line into a valid match.
- Chunk 2 probe: in `claude -p --plugin-dir <worktree>` stream-json no SubagentStop hook event and no systemMessage appeared (only SessionStart hook events); hook firing there is unconfirmed. The librarian under --plugin-dir outside cwd answered degraded (nav reference denied) — confirms the eval premise.
- Chunk 3 decision: a setup-eval run whose librarian reports degraded is invalid, not rerun, listed with its reason; majority over valid runs, zero valid fails.
- Chunk 3 learning: under `claude -p --plugin-dir`, `--add-dir <plugin>/reference` removes the nav-reference denial (smoke run confirmed).
- Chunk 3 learning: stream-json events can carry `message` as a plain string; extractors must guard the shape (smoke run crash; well-formed unit fixtures missed it).
- Chunk 3 → Chunk 4 decision (orchestrator, to ratify): `degraded` covers only the librarian's own read scope; out-of-scope material is named in Answer, status stays complete. Why: otherwise any question mentioning code/fixtures is degraded and the doctor eval part is never valid; briefing defines silent failure as unreadable nav reference / wrong area.
- Chunk 4 learning: the eval extractor must not read user text that merely names `fabrica:librarian` (loaded skill/agent text quoting a status line gives a false degraded); only librarian Agent/Task tool_results and task-notification texts count.
- Chunk 2–4 observation: under `claude -p --plugin-dir`, stream-json of full runs shows no SubagentStop hook event or systemMessage (only SessionStart); whether the hook fires there is unconfirmed. BACKLOG: `--keep-stream` flag in run.py; confirm SubagentStop firing (throwaway plugin, per learning_undocumented_hook_payloads_verified_with_throwaway_plugin_2026_11_05).
- (after Chunk 2's probe) Learning: where a SubagentStop `systemMessage` surfaces in `claude -p` stream-json, and whether `additionalContext` reaches the parent.
