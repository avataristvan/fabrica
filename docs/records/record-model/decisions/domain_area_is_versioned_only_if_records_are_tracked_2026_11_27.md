type: domain
topic: record-model
perspective: the-coder
created: 1795819850.432304
cue: You rely on "is this area under git" (undo guard, doctor flag) and the area sits in a repo that ignores or does not track its docs/records.
---

Decision: An area counts as versioned only if its docs/records is really tracked: inside a git work tree, `docs/records` not ignored (`git check-ignore`), and at least one file listed by `git ls-files -- docs/records`. The single rule is `is_versioned(area)` in `ai_mem/infrastructure/area_relocation.py`; `mem doctor` (versioned flag), `mem move-area` and `mem cites --moved-to` (no-undo guard) all use it. Git is asked from `docs/records`, not from the area root, so the nearest work tree answers (2026-11-29).
Why: The old check trusted any enclosing repo (`git rev-parse --show-toplevel`). Once the workspace root went under local git with an allowlist .gitignore (2026-11-27), project areas without their own git (nested project folders) counted as versioned although ignored: the guard was skipped and doctor stopped listing them. Repos that ignore their docs/records were already misjudged before. Asking from the area root then failed the other way: an area whose docs/ is a nested repo (docs/.git) inside a parent that excludes docs/ via .git/info/exclude was listed by doctor as "not under version control" although its records are committed.
Scope: Limit: staged-only files count as versioned (ls-files reads the index). Evidence: merge f40c88a, tests/test_is_versioned.py (incl. test_nested_docs_repo_inside_excluding_parent_is_versioned, 2026-11-29).

## Edges

- related: [pattern_batch_referrer_rewrite_needs_versioned_areas_2026_10_12](../../upkeep/decisions/pattern_batch_referrer_rewrite_needs_versioned_areas_2026_10_12.md)
- related: [domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23](../../upkeep/decisions/domain_mem_cites_moved_to_writes_only_home_and_ancestors_in_versioned_areas_2026_11_23.md)
- related: [learning_bulk_change_bypassing_mem_needs_backup_first_2026_11_02](../../upkeep/learnings/learning_bulk_change_bypassing_mem_needs_backup_first_2026_11_02.md)
- related: [domain_mem_move_area_renames_with_references_rename_first_2026_11_01](../../upkeep/decisions/domain_mem_move_area_renames_with_references_rename_first_2026_11_01.md)
- related: [learning_git_init_on_parent_folder_changes_versioned_check_of_nested_projects_2026_11_27](../../../../../../docs/records/tooling/learnings/learning_git_init_on_parent_folder_changes_versioned_check_of_nested_projects_2026_11_27.md)
