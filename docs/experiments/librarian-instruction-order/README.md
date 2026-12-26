---
question: Does the librarian (haiku) find more when the steps it must not skip stand in its opening, concrete and with example paths?
status: done
date: 2026-12-26
setup: claude 2.1.358, model haiku (claude-haiku-5-5); old = librarian texts at f1d7564, new = the texts of this change; both read the same records, right after the topics became capabilities
---

# Order of the librarian's instructions

## What real runs did with the old text

56 librarian runs from real sessions since 2026-12-22, read from their transcripts by script:

| Instruction | Where it stood | Followed |
|---|---|---|
| Read both guides before the first search | opening | 56 of 56 |
| Read the CUES.md of the whole chain | opening, with example paths | 55 of 55 (one run could not be judged) |
| Search the INDEX.md of every area in the chain | step 2 of the reading procedure | 26 of 56 in full, 20 in part, 10 not at all |
| "As short as the question allows" | answer format | median about 450 words, at most 1430 |
| "Considered, not used" only for borderline candidates | answer format | 52 of 56 runs carried the line, median 4 records |

Limits: an unsearched INDEX may be a deliberate choice after good cues. 21 runs cited a record they had not opened as a file; its name stood in a search result, which may have shown enough of the text.

## Result: the comparison

Changed together: the INDEX search as a second step in the opening with example paths; the answer as 1-3 sentences plus one line per record, about 250 words; at most three "Considered" entries; the reading procedure moved to the front of its file.

Four questions, three repeats, two versions: 24 runs, each a fresh `claude -p` with the librarian text as system prompt, tools Read, Grep and Glob only, a neutral working folder, no project instructions. Questions, expected records and the rule were fixed before the first counted run (one smoke run of the control question came before and is not counted). Rule: adopt the new text when it cites at least as many expected records and answers the control at least as often with "Not documented". Expected records per question: `scripts/eval_librarian/instruction_order_2026_12_26.json`, outside what the librarian reads.

| | old | new |
|---|---|---|
| Taking a subsystem out cleanly (5 expected) | 2, 2, 2 | 5, 5, 5 |
| A second opinion on a plan (3 expected) | 0, 2, 2 | 3, 3, 3 |
| Leaving the lookup to the agent (5 expected) | 1, 1, 2 | 2, 2, 4 |
| **Expected records cited** | **14 of 39** | **32 of 39** |
| Control answered "Not documented" | 3 of 3 | 3 of 3 |
| INDEX of every area searched | 3 of 12 | 12 of 12 |
| Words in the answer, median without the control | 237 | 174 |
| Cost of the 12 runs | $0.162 | $0.158 |

## Reading and limits

The new text was adopted. The gain in daily use will be smaller: many expected records were chosen because they have no cue, which is where the old text was weak. Four questions, one model, one author of questions and expectations. The changes were not tested one by one; that the INDEX step carries most of the gain is an inference. Neither version cited an unopened record in these runs.
