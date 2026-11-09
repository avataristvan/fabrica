type: learning
topic: architecture
created: 1790700224.170705
valid_until: 1794256691.65262
---

Observed: `entries.remove(entry)` in install.py's `_upsert_hook_command` deleted by dict value equality instead of by identity -- two independent empty or emptied `{"hooks": []}` groups further up the list could cause the wrong group to be removed.
Cause: list.remove() compares by ==, not by identity. Fixed with `entries[:] = [e for e in entries if e is not entry]`.
Evidence: Commit 33e0162 (formerly cited as 44f5f17), together with [fix_install_hook_registration_2026_07_31](fix_install_hook_registration_2026_07_31.md); tests/test_install.py.

## Edges

- related: [fix_install_hook_registration_2026_07_31](fix_install_hook_registration_2026_07_31.md)
- related: [pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09](../../general/decisions/pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09.md)
- superseded_by: [domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31](../decisions/domain_upgrade_steps_live_in_the_named_tag_not_upgrading_md_2026_10_31.md)
