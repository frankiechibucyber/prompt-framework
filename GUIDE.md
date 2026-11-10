# The Prompt Framework — A Guide For Engineers Who've Never Used It

**Repo:** https://github.com/frankiechibucyber/prompt-framework

## What this is

A set of markdown prompts that turns any AI coding agent — Cursor, Claude Code, Codex, Copilot, Kimi — from a chatbot that answers and stops into an engineer that **understands a problem fully, builds it, and keeps improving until it's genuinely done and can prove it**.

An AI can one-shot a lot of things, and for a one-line fix it should. But problems have different depths. A real ticket has a correct problem definition, a best-available approach, edge cases, and a definition of "done" — and the distance between a decent answer and a perfect one is a **loop**: criticize, find the gap to 100%, close it, repeat. Ad-hoc chatting doesn't do that reliably. This framework makes it a procedure with gates, memory, and proof.

## Quickstart (first 10 minutes)

```bash
git clone https://github.com/frankiechibucyber/prompt-framework
cd prompt-framework
cp .env.example .env   # add your VALYU_API_KEY (used for deep research)
```

Open the folder in Cursor or Claude Code. Then, in a new chat:

1. Paste the contents of **`00-agent-bootstrap.md`**.
2. Underneath it, describe your task in plain words.
3. Let it run. It reads the framework, writes `<TASK>-understanding.md` and `<TASK>-scoring.md`, builds, scores itself, and drives the loop. When it's genuinely finished it says **"At ceiling"** and what that means.

If you're in a web chat that can't read files, attach (or paste) `two-phase/BUILD.md` and `two-phase/SCORE.md` instead — the whole framework compressed into two alternating prompts: BUILD does a round of work, SCORE attacks it, repeat.

## The files, by what they do for you

| Group | Files | Job |
|---|---|---|
| **Entry** | `00-agent-bootstrap.md` (autonomous) · `01-primer.md` (manual) | Posture and rules for the session |
| **Ticket loop** | `02` receive · `03` iterate plan · `04` new understanding · `05` implement plan · `06` iterate execution · `08` write the code · `07` README/docs | The problem-solving spine |
| **The map** | `FLOW.md` | The whole flow end to end, with the gates between stages |
| **The brains** | `RESEARCH.md` · `WORKFLOW.md` · `RULES.md` | How to think · loop mechanics and checks C1–C20 · 98 rules learned from real mistakes |
| **Company layer** | `10` onboarding · `11` programmatic access · `12` meetings · `13` walkthrough · `14` manager comms · `15` agent swarm · `16` PR feedback | Using it as your job, not just for tasks |
| **Memory** | `EXPERIENCE.md` · `ACCESS.md` · `TICKETS.md` | What compounds: company knowledge, verified connections, work registry |
| **Proof** | `scripts/` · `evals/` · `adapters/` | Validators, tests, 34 behavioral scenarios, per-tool capability guides |

## The typical flow — one ticket

You don't paste everything at once. **Each paste of an iterate prompt is a fresh round:** the agent re-reads the current documents, re-scores, finds the *new* biggest gap, and closes only that. It never redoes settled work just because the instruction is in the prompt again (the Settled Facts Ledger records what's verified, with the round and date).

```text
01 primer (or 00 bootstrap)      → rules of engagement
02 + your ticket                 → first understanding, classified
03 iterate plan ↔ 04 new understanding    ← repeat until problem
   understanding is a REAL 100: all 15 definition lines answered,
   no open gap that would change the build
05 implement plan                → the exact build plan
06 iterate execution ↔ build     ← repeat until airtight, then code
07 readme/docs                   → scores the writing humans read
```

**Why two loops?** Problem understanding and execution are different phases. Understanding reaches 100% by reasoning plus targeted probes — if running something would *change the plan* (measure the data shape, reproduce the bug), it runs it now. Building comes after, through the `UNDERSTANDING_COMPLETE` gate. That's what kills the classic stall where the agent says "I'm at 80%, I can't be sure" and stops.

### What a round actually looks like in chat

```text
Gaps closed since last round: retry semantics measured (was inferred),
  dashboard requirement confirmed against the API.

This Round's Job: class=backend · gap=failure paths unverified ·
  work=reproduce timeout + trace rollback · not this round=UI copy.

Findings:
  F-014 | retry has no backoff | severity high | evidence: src/queue.py:88
  F-015 | rollback path untested | severity high | evidence: no test found

Score: 91/100 — every lost point has a closer: F-014 (+6, add backoff,
  prove with fault-injection test), F-015 (+3, rollback test).

Next step, and I'm taking it: reproduce the timeout, then patch backoff.
Handoff: settled=retry semantics, queue shape · open=F-014, F-015 ·
  next=fault-injection test, then 05.
```

The next paste of `03` starts from that handoff — it doesn't restart.

### Sizing the loop

The framework says out loud which depth a task deserves:

| Depth | Signal | Route |
|---|---|---|
| Shallow | one-line fix, known file, known cause | straight to execution |
| Standard | normal ticket, clear acceptance criterion | 02 → gate → 05 → 06 |
| Deep | ambiguous, high-stakes, unfamiliar domain | the full spine from 00/01 |

## Joining a company — how to use it as your job

**Chat 1 — the Orchestrator (long-lived).** Open one chat and paste `10-onboarding-orchestrator.md`. It will:

1. **Get programmatic access first** (`11`) — works out what you need (repos, board, Slack, cloud, Grafana, kubectl), verifies each with a harmless read, and records it all in `ACCESS.md`. When something blocks it, it records the blocker; when something unblocks it, it records **the exact route that worked plus the dead ends**, so no future chat re-walks them.
2. **Learn who you are** — asks once: name, role, level, team, manager, which repos/channels/projects are yours.
3. **Read the full context** — repos, git history, PRs, your Slack channels (you just stay logged in in the browser; no bot needed) — to understand what exists and *why*, not to suggest changes on day one.
4. **Build the question bank** — drafts manager questions, each passed through a skeptic rubric ("would a senior engineer need to ask this?"), so you only ask questions that make you look thorough.
5. **Ingest meetings** — paste transcripts here; `12` distils them into `EXPERIENCE.md` and updates your proactive backlog.
6. **Rank proactive work** — ask "what should I pick up?" and it answers from a WSJF-ranked backlog (value ÷ effort), with what to say to your manager.

**One chat per ticket**, named after the ticket (`PAY-1234 — fix retry storm`). Paste `00-agent-bootstrap.md`, then the ticket. The orchestrator tracks them all in `TICKETS.md`; your board's priorities always outrank the backlog.

**What the first month looks like:**

```text
Day 1:   orchestrator chat → access verified, profile taken, repos queued
Week 1:  full context read → EXPERIENCE.md fills (system map, standards,
         known challenges with their why) → question bank for your 1:1
Week 2:  first tickets in their own chats; transcripts ingested after
         every meeting; first proactive suggestion offered to manager
Week 3–4: EXPERIENCE.md starts paying: tickets start at the standard of
         the house, commit messages match team style, the backlog has
         your next three wins ranked
```

**Works the same in Cursor and Claude Code** (and Codex/Copilot/Kimi) — `CAPABILITIES.md` and `adapters/<tool>.md` tell the agent what your tool actually supports (subagents, hooks, background tasks, scheduling), so it uses real features instead of guessing.

## When the model says "I can't" — troubleshooting

The most common failure: the model hits something it doesn't know and rests there — "I can't verify this," "I'd need to ask," ending at 80 with a shrug. The framework's rule (**A Gap Is A Task, Not A Stop**):

1. **Try to close it yourself first, this round.** Read the code, run the query, measure, reproduce. With programmatic access, most "questions" are lookups it hasn't done yet. If it needs a probe, it builds the probe now.
2. **Then classify what's left:** **Closed** (with evidence) · **Closable** (the exact probe, done next) · **Human-only** (a drafted question with its hypothesis and what it already checked — so you know exactly what's being asked and why).
3. **"I don't know" is only legal with what it tried attached.**
4. **Unclosable gaps don't cap the score.** Everything closable goes to 100; each unclosable item becomes a labelled assumption with a flip condition. The score reads **"100 given assumptions A, B, C"** — never 80 because a human hasn't replied yet.

If your model stalls anyway, paste: *"Every gap is a task. Close what you can this round — run it, measure it, check the code. Classify the rest Closed/Closable/Human-only. The ceiling is 100 given assumptions, not 80."*

## How it compounds

- **`EXPERIENCE.md`** — after every ticket, `09` banks what was learned about *this company*: system map, standards, known challenges with their why, ranked backlog. Six months in, every ticket starts like a colleague who's been there six months.
- **`RULES.md`** — when the agent makes a reasoning mistake, it writes a rule so it never recurs. 98 rules, all from real sessions.
- **It improves itself on GitHub** — if your workspace is the framework repo, when a session exposes a framework gap it proposes the fix and, with your approval, commits and pushes it.
- **It drives the loop itself** — every round ends with the score, the biggest remaining gap, and the next step *taken*, not suggested. It tells you when a task is too shallow for the full loop, and when to open the next chat.

## Glossary (the five terms you'll see everywhere)

- **Settled Facts Ledger** — facts verified once (key works, version confirmed), with date; not re-verified unless something changed.
- **Definition of Perfect** — the two-tier bar for this problem: Done (minimum that genuinely solves it) and Perfect (what perfect looks like *for this context*).
- **UNDERSTANDING_COMPLETE** — the hard gate between understanding and building; 15 definition lines answered, findings closed, published in chat.
- **WSJF** — Weighted Shortest Job First: value + urgency + risk-reduction, divided by job size. How the proactive backlog is ranked.
- **Finding ID** — a stable identifier for a defect in the scoring doc; the same defect keeps the same ID and is never deducted for twice.

## The honest limits

The validators, 74 tests, and 34 behavioral scenarios verify the framework *says and structurally enforces* the right things. Whether a given model on a given day follows it perfectly is only proven by running it — `evals/results-template.json` exists to record exactly that as you use it. Start with one real ticket and watch it work.
