type: pattern
topic: identity
created: 1789250498.959187
cue: I am about to put agent-specific behaviour into the ai-mem core.
---

Rule: ai-mem's own source stays agent-agnostic: it names no other team, agent or tool as a hardcoded special case. Per-agent behaviour lives in that agent's own files or the user's own config, and an external agent or skill is never edited from here.
When: Adding any feature that depends on which agent or team is running, or documenting such a feature.
Why: Checked 2026-09-13 against the then code (nothing in ai-mem's source named an agent except a true Claude Code built-in; `the-coder` existed only in the user's own config) and kept as the plugin principle: ai-mem is a consumer-neutral core, and the dev-team is its own plugin ([domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12](../../distribution/decisions/domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12.md)). History: the original rule also covered `agent_context.py` (`should_inject` allowlist), `agents.yaml` `inject_agents` and the `install.py`/`uninstall.py` cleanup pairing; all of that is gone since the cutover (tag `v0-last-mcp`, `v1-last-upgrade-path`), see [arch_decision_pretool_push_removed_2026_09_12](../../recall/decisions/arch_decision_pretool_push_removed_2026_09_12.md) and [design_three_tier_pull_the_coder_2026_09_12](../../recall/decisions/design_three_tier_pull_the_coder_2026_09_12.md).

## Edges

- related: [hook_routing_subagent](../../../sources/hook_routing_subagent.md)
- related: [domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12](../../distribution/decisions/domain_dev_team_own_plugin_ai_mem_ships_record_parts_2026_10_12.md)
