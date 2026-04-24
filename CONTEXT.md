# How to Add Context

Several prompts in this framework require you to paste context at the end. This document explains what to include.

## What Counts as Context

Anything that helps understand the problem better:

**The ticket or problem statement itself.** This is the most important. Paste the full text of whatever you were given.

**Slack messages or email threads.** If there were conversations about the ticket, paste them. They often contain clarifications that are not in the ticket itself.

**Existing code.** If you are modifying something that already exists, paste the relevant files or functions. Point to specific line numbers if needed.

**Error logs.** If something is broken and you are fixing it, paste the actual errors.

**Screenshots or diagrams.** If the problem involves a UI or architecture, describe what you see.

**API documentation.** If you are integrating with something, paste the relevant docs.

**Constraints.** Time limits, tool restrictions, things you cannot use, things you must use.

**Previous findings.** If you ran something to verify an assumption, paste the output.

## Where to Paste It

Each prompt that needs context has a section at the bottom that looks like this:

```
## Add Your Context Here

Paste your context below this line:

[PASTE YOUR CONTEXT HERE]
```

Replace `[PASTE YOUR CONTEXT HERE]` with your actual context.

## Prompts That Need Context

**02-ticket-problem-code.md** needs the ticket or problem statement.

**03-iterate-plan.md** needs the ticket again plus any new information you discovered.

**06-iterate-execution.md** needs any new findings or verification outputs.

## Tips

More context is better than less. Do not summarize. Paste the actual thing.

If the context is very long, break it into labeled sections so it is easier to reference.

If you are iterating multiple times, keep adding to the context rather than replacing it. The model needs to see the full picture.

Label your context. Instead of just pasting raw text, add a header like "Ticket from Jira" or "Slack thread with the lead engineer" so it is clear what each block is.
