type: learning
topic: architecture
created: 1790700223.860418
valid_until: 1794256692.816789
---

Observed: install.py's `_upsert_hook_command` unconditionally overwrote `entry["matcher"]` on the retained hook group, even if that group contained a foreign user hook in the same matcher block.
Cause: `entry["matcher"] = matcher` ran regardless of whether the group contained only ai-mem's own hook. Fixed: matcher is set only if `len(entry["hooks"]) == 1` holds after the dedup stripping of this call (the group consists exclusively of ai-mem's own).
Evidence: Commit 33e0162 (formerly cited as 44f5f17), together with [fix_install_hook_registration_2026_07_31](fix_install_hook_registration_2026_07_31.md); new file tests/test_install.py (plain-dict style, without mocking -- install.py can be imported as a top-level script via `import install`, since the repo root is on sys.path when `python -m pytest tests/` runs).

## Edges

- related: [fix_install_hook_registration_2026_07_31](fix_install_hook_registration_2026_07_31.md)
- superseded_by: [domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md)
