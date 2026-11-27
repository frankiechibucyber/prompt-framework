# Prompt Framework for Coding Assessments

A structured approach to solving coding challenges, take home assessments, and engineering tickets. This framework helps you think through problems systematically before writing any code.

**Three docs, three jobs:** this README orients you (what it is, where things live). **`GUIDE.md` teaches you to use the framework — start there** (paste map, first ticket hour-by-hour, first-week plan). `FLOW.md` is the same flow at full depth — read it after your first ticket, when you want to know why each gate exists.

## Start Here In 60 Seconds

```bash
cp .env.example .env   # add your VALYU_API_KEY (used for deep research)
```

Then, in a fresh chat with your agent:

1. Paste **`01-primer.md`** (or `00-agent-bootstrap.md` if you want it to drive itself).
2. Paste **`02-ticket-problem-code.md`** with your full ticket or problem under it.

That's the whole start. The agent reads the framework, writes two working docs in this repo (`<TICKET>-understanding.md` and `<TICKET>-scoring.md`), and starts scoring and improving its own answer. You steer with three commands — **iterate**, **implement**, **continue** — or say nothing and let it drive. The full walkthrough (what to paste at each step, hour-by-hour) is in `GUIDE.md`.

## Choose A Route

| You are… | Use |
|---|---|
| Starting a job or joining a company | `10-onboarding-orchestrator.md` (it will pull in `11`–`16`, `ACCESS.md`, `TICKETS.md`, `EXPERIENCE.md`) |
| Solving one ticket/problem with an autonomous agent | `00-agent-bootstrap.md`, then the agent runs the loop itself |
| Solving one ticket by hand, full loop | `01` → `02` → (`03` ↔ `04`) → `05` → (`06` ↔ `05`) → `08` → `07` |
| In a chat that can't read this repo | `two-phase/BUILD.md` ↔ `two-phase/SCORE.md`, self-contained |
| Feeding a meeting transcript | `12-meeting-intelligence.md` |
| Handling a PR comment | `16-pr-feedback.md` |
| Running parallel agents on parts | `15-agent-swarm.md` + `CAPABILITIES.md` + `adapters/<your-tool>.md` |
| Explaining finished work to a newcomer | `13-newcomer-solution-walkthrough.md` |
| Closing a ticket | `09-harvest-experience.md` |

## How It Works

The spine is **8 files (01–08) for one ticket**: six prompts you run in sequence, plus `08` for writing the actual code and `07` for reviewing anything you write for a human to read. Files `10`–`16` are the **company layer** — for when you use this as your job; skip them for a single ticket. Everything else (`RESEARCH.md`, `WORKFLOW.md`, `RULES.md`, `EXPERIENCE.md`, `FLOW.md`, `CONTEXT.md`) is reference the prompts point at, not things you paste.

Each step builds on the previous. You do not write code for a component until its approach is settled — but once a component *is* settled, you build it, even if the rest of the problem is still under research. Later rounds then iterate on real functionality instead of prose.

Two things stay in view the whole way: the **Definition of Perfect** for this problem — a two-tier bar: *Done* (the minimum that truly solves it) and *Perfect* (the best answer for this context), which the iterate steps attack and refine every round — and the **Component Status Ledger** (which tracks what's still being researched, what's settled, what's built, and what's verified).

The framework also learns, in two ways. `RULES.md` collects portable reasoning rules the project writes for itself whenever a round exposes a mistake — always phrased as a question to ask, never a prohibition. And `EXPERIENCE.md` accumulates company-specific knowledge: after every ticket, `09-harvest-experience.md` banks what was learned about *this* system — its repos, business logic, standards, known challenges, and a backlog of what's most valuable to do next, ranked by WSJF (Weighted Shortest Job First: value plus urgency plus risk reduction, divided by job size) — so the next ticket starts like an experienced colleague's, not a stranger's. Read it first on every ticket; update it after every ticket.

## Ticket State And Memory

Every ticket produces exactly two working documents, both named after the ticket:

```
<TICKET>-understanding.md   # the problem + how we plan to fix it   (written by 04, 05)
<TICKET>-scoring.md         # append-only critique and score log     (written by 03, 06)
```

The understanding doc is updated in place so it always holds our current best answer. The scoring doc only ever gets new rounds prepended, so the history of critiques and scores stays intact — never rewrite history. The critic never edits the plan and the planner never edits the scores — that separation is what keeps the loop honest.

Deliverable artifacts (PRD, TRD, ADR, UI map, runbook) are **not** ticket state: each justified one gets **one registered canonical path** in the understanding doc's Artifact Registry and is improved in place — never `-v2`, `final`, or reviewer-specific copies. Critique cites stable Finding IDs against artifact + section, so one defect is never deducted for twice, and after the baseline review only the delta is re-reviewed. See `WORKFLOW.md`, **Ticket State And Canonical Deliverables**.

The company-level memories compound across tickets:

```
EXPERIENCE.md   # what THIS company/system is — read first, update after every ticket (09)
ACCESS.md       # what's actually connected, verified read vs write authority (11)
TICKETS.md      # assigned work, proactive WSJF backlog, sessions, handoffs (10)
RULES.md        # portable reasoning rules from mistakes — every project, forever
```

See WORKFLOW.md for the full convention and the conditions for when the loop is done.

## Setup

The one setup step is the `.env` copy in **Start Here In 60 Seconds** above. Valyu is used for deep research during the iterate steps; `.env` is gitignored — never put the key into a prompt, a document, or chat output. `RESEARCH.md` covers the research protocol, the expert-persona review, and the perfect-fit test.

## The Prompts (In Order)

### 01-primer.md — Primer

Start here. This sets the rules for the entire session. It tells the model how to behave, how scoring works, and what commands you can give (iterate, implement, continue). Paste this first before anything else.

### 02-ticket-problem-code.md — Ticket, problem, code

After the primer, paste this along with your actual ticket or problem statement. This prompt forces deep understanding of what you are being asked to do, what is over engineering, what is missing, and what questions you would need to ask.

**You must add context here.** See CONTEXT.md for what to include.

### 03-iterate-plan.md — Iterate the plan

Use this to criticize and score the current understanding. The model scores itself out of 100 and tells you exactly what is weak. Keep running this until the score is high and the gaps are closed.

**You must add context here.** Paste the ticket again plus any new information.

### 04-new-understanding.md — New understanding

After iterating, ask for the refined understanding. This gives you the clean, updated view of the problem with all assumptions spelled out.

### 05-implement-plan-no-code.md — Implement plan (no code)

Now you have a solid understanding. This prompt creates a detailed implementation plan without writing any code. It covers every file, every decision, every rationale. When this is done, anyone could follow it and build the thing.

### 06-iterate-execution.md — Iterate execution

Use this to criticize the implementation plan. Score it, find holes, improve it. Keep running this until the plan is airtight.

**You must add context here.** Add any new findings or things you ran to verify.

### 08-write-the-code.md — Write the code

Use this when you are writing code someone will judge: a coding challenge, a live or paired interview, an online IDE assessment, a take-home. It compares the real alternatives **at every step rather than once**, scores each out of 100, then writes the winner — with comments that narrate the thinking line by line instead of presenting a finished answer.

It also carries the practical rules for that setting: keep the question's names, plain print test cases with no main guard, no regex, minimal loops, descriptive variables over crammed one-liners, let errors surface rather than swallowing them, and say the exact line that changed on every revision.

**You must add context here.** Paste the problem exactly as given.

### 07-readme-docs.md — README and docs

Use this on anything a human reads: the README, the PR description, the summary you hand in. The other prompts score whether the work is right; this one scores whether the writing about it is honest, human, and understandable. It gives two scores — voice and explainability — finds invented numbers and false precision, catches wording a junior engineer would not follow, and strips emojis and generated-sounding phrasing. It scores and recommends; it does not rewrite.

By default **nothing in any document mentions that AI was involved**. The writing is your reasoning in your words. The only exception is when the task explicitly asks for a disclosure.

**You must add context here.** Paste the full document plus the original brief.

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
10. Paste 08-write-the-code.md + the problem → compare per step, get the best code
11. Paste 07-readme-docs.md + your README or summary → score the writing
```

## Commands

During the session, you give one of three commands:

**iterate** - Criticize the current solution, give a score, list what is missing

**implement** - Apply the suggestions from the last iterate step

**continue** - The solution is good enough, deliver the final version

Give no command and the model picks the next sensible step itself, says which one, and takes it. You never have to stop and ask which prompt comes next.

## File Map

```
prompt-framework/
├── README.md              # You are here
│
│   # ── The spine: one ticket, start to finish ──
├── 01-primer.md           # Start here
├── 02-ticket-problem-code.md
├── 03-iterate-plan.md
├── 04-new-understanding.md
├── 05-implement-plan-no-code.md
├── 06-iterate-execution.md
├── 07-readme-docs.md      # score the README, PR description, or summary
├── 08-write-the-code.md   # compare per step, then write the code
│
│   # ── The company layer: using it as your job ──
├── 09-harvest-experience.md # bank what a ticket taught into EXPERIENCE.md
├── 10-onboarding-orchestrator.md  # join a company: access, repo review, questions, queues
├── 11-programmatic-access.md      # least-privilege connection, verified read ladder
├── 12-meeting-intelligence.md     # ingest transcripts into EXPERIENCE/TICKETS
├── 13-newcomer-solution-walkthrough.md # cold-reader explanation + evidence audit
├── 14-manager-communication.md    # Slack/commit/1:1 drafts — human sends, never the agent
├── 15-agent-swarm.md              # real parallel coordination or honest serial fallback
├── 16-pr-feedback.md              # verify, classify (understanding vs execution), respond
│
│   # ── Reference (the prompts point at these; you don't paste them) ──
├── FLOW.md                # The ideal flow: problem → understand to 100 → research → distill → decide → plan → execute → score → bank
├── CONTEXT.md             # How to add context to prompts
├── WORKFLOW.md            # Loop mechanics + the checks (C1–C20)
├── RESEARCH.md            # Research protocol, expert personas, perfect-fit test
├── RULES.md               # Rules the project wrote from its own mistakes
├── DOMAIN.md              # Defining perfect when you don't know the domain
├── EXPERIENCE.md          # company memory template (read first, update after tickets)
├── ACCESS.md              # access inventory (company-level)
├── CAPABILITIES.md        # what each tool actually offers: delegation, hooks, scheduling, memory
├── TICKETS.md             # assigned + proactive work registry (company-level)
├── .env.example           # Copy to .env and add VALYU_API_KEY
│
│   # ── Tooling ──
├── adapters/              # per-tool mechanics: cursor, claude-code, codex, copilot, kimi, astra
├── evals/                 # behavioral scenarios + results template
├── scripts/               # validate_framework.py, check_ticket.py, run_evals.py + tests
└── two-phase/             # the whole framework as two prompts
    ├── BUILD.md           # understand, plan, execute
    └── SCORE.md           # criticize, verify, score
```

## Running It As An Autonomous Agent

Paste **`00-agent-bootstrap.md`** as the first message in Cursor, Claude Code, or Codex. It gives the agent its posture (autonomous, full access to install and run and build), the tool mapping for all three harnesses, how to understand a problem to its theoretical maximum, when to dream and when not to, the loop, and the floor of things it must never do. It then runs `01`–`08` itself. Use it instead of `01-primer.md` when you want the agent to drive the whole loop without hand-holding.

## How The Files Divide The Work

- **`00-agent-bootstrap.md`** is the autonomous-agent entry point: posture, cross-harness tools, and the Turn-1 protocol.
- **Step prompts (01–08)** are short and in the user's own voice. That's why the originals worked: one job each, said plainly.
- **`WORKFLOW.md`** holds the mechanics (handoff, ledger, definition of perfect, scope profile) and **The Checks** (C1–C20). The steps pick checks from that menu instead of repeating them.
- **`RESEARCH.md`** holds the thinking rules: this round's job, act-don't-ask, build when certain, walk the workflow, the fifteen-line problem definition and stop rule, recurring mistakes, and the chat status.
- **`two-phase/`** is self-contained, for chats that can't read this repo.
- **Hooks** — `adapters/<your-tool>.md` shows how to wire the framework's most-broken rules into your tool's hook system (rules at session start, diagnose-before-retry after a failed tool call). The adapters describe the mechanics; you install the hook file yourself.

Independent review means a genuinely fresh context — a resumed reviewer is continued review. For finished work, the Newcomer Solution Walkthrough (`13`) doubles as that cold-reader audit. The loop is Iterate → Implement, and every ticket closure — shipped, partial, blocked, or abandoned — runs 09 harvest experience.

The agent never takes destructive or irreversible actions on its own and never sends anything external: Obtain explicit approval from the engineer for every commit, push, message, invite, or notification.

## Tips

Do not skip steps. The whole point is to think before you code.

When adding context, more is better. Paste Slack messages, error logs, existing code, whatever is relevant.

If the score is stuck, the model will tell you what is actually blocking progress.

Run verification commands during the iterate steps. Actually check things instead of guessing.

Do not over engineer. The framework repeatedly reminds you to stay practical.

Compare at every step, not once. One comparison at the architecture level leaves every individual step as whatever came out first.

Never let a document say AI was involved. That default holds unless the task explicitly asks for a disclosure.

If you would rather run this as two steps than six, `two-phase/` holds the same framework consolidated into `two-phase/BUILD.md` and `two-phase/SCORE.md`, which alternate.
