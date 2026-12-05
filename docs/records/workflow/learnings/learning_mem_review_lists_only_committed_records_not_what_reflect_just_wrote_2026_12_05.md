type: learning
topic: workflow
perspective: agent
created: 1796501713.863859
cue: You rely on the push review (mem review) as the check on records that reflect or the archivist have just written.
---

Observed: `mem review` compares commits (base..HEAD), so records that reflect has just written are not in the push review until they are committed. Reflect's closing sentence now says so.
Cause: The review collects its records from a git diff between the base and HEAD; uncommitted files are not part of it. Reflect itself still does not commit: whether a run commits is the calling team's rule and the user's authorisation.
Evidence: ai_mem/review.py (collect); skills/reflect/SKILL.md "Close".

## Edges

- related: [domain_reflect_runs_by_itself_user_reviews_records_at_push_2026_11_15](../decisions/domain_reflect_runs_by_itself_user_reviews_records_at_push_2026_11_15.md)
