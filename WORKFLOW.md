# Workflow

The order to use the prompts and how they flow together.

## Phase 1: Setup

Paste 01-primer.md into a fresh chat. Wait for the model to confirm it is ready.

## Phase 2: Understand the Problem

Paste 02-ticket-problem-code.md along with your ticket or problem statement.

The model will give you its understanding of the problem, what it thinks you should do, what questions you might need to ask, and what you can start without waiting for answers.

## Phase 3: Iterate Until Understanding is Solid

Now you loop between two prompts until the score is high:

1. Paste 03-iterate-plan.md with context
2. Get a score and critique
3. Paste 04-new-understanding.md
4. Get the refined understanding
5. Repeat steps 1 through 4 until the score is 90 or above

This loop forces the model to keep questioning its own assumptions and finding gaps.

## Phase 4: Create the Implementation Plan

When the understanding score is high, move to implementation planning.

Paste 05-implement-plan-no-code.md.

The model will give you a detailed step by step plan for building the solution. This is not code. This is a plan so detailed that anyone could follow it and write the code.

## Phase 5: Iterate Until the Plan is Airtight

Now loop on the plan:

1. Paste 06-iterate-execution.md with context
2. Get a score and critique
3. Make a note of what needs to change
4. Paste 05-implement-plan-no-code.md again to get an updated plan
5. Repeat until the score is 90 or above

## Phase 6: Write the Code

Only now do you actually write code. The plan tells you exactly what to do.

If you hit a problem while coding, go back to phase 3 or phase 5 to iterate again before continuing.

## Visual Summary

```
┌─────────────────────────────┐
│     01-primer.md            │  ← Start here
└─────────────────────────────┘
              │
              ▼
┌─────────────────────────────┐
│ 02-ticket-problem-code.md   │  ← Paste ticket + context
└─────────────────────────────┘
              │
              ▼
     ┌────────────────┐
     │                │
     ▼                │
┌─────────────────────────────┐
│    03-iterate-plan.md       │  ← Get score
└─────────────────────────────┘
              │                │
              ▼                │
┌─────────────────────────────┐
│  04-new-understanding.md    │  ← Get refined view
└─────────────────────────────┘
              │                │
              │                │
              └────────────────┘  ← Repeat until score is high
              │
              ▼
┌─────────────────────────────┐
│ 05-implement-plan-no-code.md│  ← Get detailed plan
└─────────────────────────────┘
              │
              ▼
     ┌────────────────┐
     │                │
     ▼                │
┌─────────────────────────────┐
│  06-iterate-execution.md    │  ← Score the plan
└─────────────────────────────┘
              │                │
              │                │
              └────────────────┘  ← Repeat until plan is solid
              │
              ▼
┌─────────────────────────────┐
│       Write the code        │
└─────────────────────────────┘
```

## Commands During the Session

At any point, you can give one of three commands:

**iterate** tells the model to criticize the current state and give a score

**implement** tells the model to apply the suggestions from the last iterate

**continue** tells the model the solution is good enough and to deliver the final version
