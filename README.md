# Prompt Framework for Coding Assessments

A structured approach to solving coding challenges, take home assessments, and engineering tickets. This framework helps you think through problems systematically before writing any code.

## How It Works

The framework has six prompts you use in sequence. Each one builds on the previous. You do not write code until the plan is solid.

## The Prompts (In Order)

### 1. Primer (01-primer.md)

Start here. This sets the rules for the entire session. It tells the model how to behave, how scoring works, and what commands you can give (iterate, implement, continue). Paste this first before anything else.

### 2. Ticket Problem Code (02-ticket-problem-code.md)

After the primer, paste this along with your actual ticket or problem statement. This prompt forces deep understanding of what you are being asked to do, what is over engineering, what is missing, and what questions you would need to ask.

**You must add context here.** See CONTEXT.md for what to include.

### 3. Iterate Plan (03-iterate-plan.md)

Use this to criticize and score the current understanding. The model scores itself out of 100 and tells you exactly what is weak. Keep running this until the score is high and the gaps are closed.

**You must add context here.** Paste the ticket again plus any new information.

### 4. New Understanding (04-new-understanding.md)

After iterating, ask for the refined understanding. This gives you the clean, updated view of the problem with all assumptions spelled out.

### 5. Implement Plan No Code (05-implement-plan-no-code.md)

Now you have a solid understanding. This prompt creates a detailed implementation plan without writing any code. It covers every file, every decision, every rationale. When this is done, anyone could follow it and build the thing.

### 6. Iterate Execution (06-iterate-execution.md)

Use this to criticize the implementation plan. Score it, find holes, improve it. Keep running this until the plan is airtight.

**You must add context here.** Add any new findings or things you ran to verify.

## The Loop

The typical flow looks like this:

```
1. Paste 01-primer.md
2. Paste 02-ticket-problem-code.md + your ticket/problem
3. Paste 03-iterate-plan.md + context → get score
4. Paste 04-new-understanding.md → get refined view
5. Repeat 3 and 4 until score is high
6. Paste 05-implement-plan-no-code.md → get detailed plan
7. Paste 06-iterate-execution.md + context → score the plan
8. Repeat 6 and 7 until plan is solid
9. Now write code
```

## Commands

During the session, you give one of three commands:

**iterate** - Criticize the current solution, give a score, list what is missing

**implement** - Apply the suggestions from the last iterate step

**continue** - The solution is good enough, deliver the final version

## Files

```
prompt-framework/
├── README.md              # You are here
├── CONTEXT.md             # How to add context to prompts
├── WORKFLOW.md            # Visual flow of the process
├── 01-primer.md           # Start here
├── 02-ticket-problem-code.md
├── 03-iterate-plan.md
├── 04-new-understanding.md
├── 05-implement-plan-no-code.md
└── 06-iterate-execution.md
```

## Tips

Do not skip steps. The whole point is to think before you code.

When adding context, more is better. Paste Slack messages, error logs, existing code, whatever is relevant.

If the score is stuck, the model will tell you what is actually blocking progress.

Run verification commands during the iterate steps. Actually check things instead of guessing.

Do not over engineer. The framework repeatedly reminds you to stay practical.
