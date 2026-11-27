type: learning
topic: evaluation
perspective: reviewer
created: 1795791461.637317
cue: I write or change a parser over claude -p stream-json events, e.g. to find the librarian answer.
---

Observed: The extractor must count only librarian Agent/Task tool_results and <task-notification> texts, with a newline inserted after `<result>` (the result text follows the tag on the same line). User text that merely names fabrica:librarian includes loaded skill/agent text that quotes status lines and gave a false degraded. Stream-json events can carry `message` as a plain string; a smoke run crashed on it while well-formed fixtures missed it.
Cause: Quoted status lines in skill text matched the extractor (seen in smoke runs); the string-shaped message is an event variant the fixtures lacked.
Evidence: chunk 4 (merges 2f3d587, e6db2eb); scripts/eval_setup.

## Edges

- related: [learning_claude_p_json_result_is_last_message_grade_stream_json_2026_10_12](../../plugin/learnings/learning_claude_p_json_result_is_last_message_grade_stream_json_2026_10_12.md)
- related: [domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27](../decisions/domain_setup_eval_degraded_librarian_run_is_invalid_not_rerun_2026_11_27.md)
