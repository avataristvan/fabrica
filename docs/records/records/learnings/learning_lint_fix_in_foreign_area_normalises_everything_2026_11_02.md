type: learning
topic: records
perspective: agent
created: 1793657748.052702
cue: I am about to run mem lint --fix in an area other than the one I work in.
---

Observed: mem lint --fix run in 13 foreign areas to regenerate INDEX.md also renamed the frontmatter key area: to topic: in every record (383 files in one of them). Harmless here because the reader accepts both.
Cause: lint --fix normalises the whole area, so every pending normalisation comes along (inferred from the result).
Evidence: the normalising commit in that area's own repo. Check git status afterwards and say so in the commit message.
