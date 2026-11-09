type: domain
topic: plugin
perspective: agent
created: 1791876534.034085
valid_until: 1794256701.711197
cue: I want to deduplicate PLUGIN_HOOK_EVENTS in install/uninstall against hooks/hooks.json
---

Decision: `PLUGIN_HOOK_EVENTS` (install.py / uninstall.py) deliberately stays a fixed list and is not derived from `hooks/hooks.json`.
Why: It records where OLDER versions of ai-mem registered hooks in the user's settings, so that `--plugin-switch` and uninstall can find and remove them. `hooks/hooks.json` describes only what the current plugin registers; deriving the list from it would forget every event an older version used and leave those hooks behind.
Scope: PLUGIN_HOOK_EVENTS in install.py and uninstall.py. Complements [pattern_uninstall_matches_hooks_by_module_marker_2026_10_11](pattern_uninstall_matches_hooks_by_module_marker_2026_10_11.md) (hooks are matched by module marker, events come from this list).

Closed, historical since 3c64e27 (2026-10-31): install.py and uninstall.py are removed from main, so there is nothing left to deduplicate; the code lives at tag v1-last-upgrade-path.

## Edges

- related: [pattern_uninstall_matches_hooks_by_module_marker_2026_10_11](pattern_uninstall_matches_hooks_by_module_marker_2026_10_11.md)
- related: [domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../../architecture/decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md)
- superseded_by: [domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../../architecture/decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md)
