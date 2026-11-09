type: learning
topic: plugin
perspective: agent
created: 1791838324.015333
cue: I am writing a script or step that rewrites a user config file such as ~/.claude.json
---

Observed: Rewriting `~/.claude.json` (mode 0600, holds credentials) via `write_text` + `os.replace` leaves it at the umask default (0644). Create the temp file owner-only (os.open 0600, O_EXCL) and chmod it to the original's mode; copy2 keeps the backup's mode. A run that saves the same file twice must back up only on the first save, otherwise the backup holds already-modified content. The security-review hook and /simplify found it; the in-chunk sonnet reviewer did not.
Cause: os.replace swaps in a new inode that carries the temp file's mode, not the original's; a per-save backup overwrites the pristine copy on the second save.
Evidence: uninstall.py `_save_json` and tests/test_uninstall.py (removed from main, tag v1-last-upgrade-path). Folded into [pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09](../../general/decisions/pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09.md); kept here for the measured detail.

## Edges

- related: [pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09](../../general/decisions/pattern_touch_only_what_is_provably_yours_in_shared_config_2026_11_09.md)
