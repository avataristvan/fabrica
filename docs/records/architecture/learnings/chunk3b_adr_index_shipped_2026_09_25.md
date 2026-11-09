type: learning
topic: architecture
perspective: agent
created: 1790370744.828019
cue: You are adding a new generated or helper file (INDEX.md, README.md) to a directory that another command globs as all entries.
---

Observed: A second .md file (INDEX.md) in a directory that another command globs as "all *.md are ADR entries" made the import command fail: the parser received INDEX.md without a frontmatter separator and every import test failed with "skipped 1: INDEX.md". The same class of bug occurred again later with README.md.
Cause: The implicit assumption "every .md in the directory is an entry". Fixed with an explicit skip in the importer.
Evidence: commits b7548a1, f7d802c. Rule: whoever places a new artifact file in a directory that another command globs as "all entries" must exclude it there.
