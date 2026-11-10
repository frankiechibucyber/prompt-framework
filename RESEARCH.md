# Research and Fit

How to research a problem properly, how to criticize it through the eyes of the people who actually know, and how to land on a solution that is **perfect for this context** rather than impressive in the abstract.

Referenced by 03, 04, 05, and 06. This is the canonical version.

---

## The Research Tool — Valyu

Valyu is the deep-research API for this project.

### Exactly Where The Key Is

**File:** `.env` (framework root)
**Variable:** `VALYU_API_KEY`
**Format:** one line, `VALYU_API_KEY=val_...`

That file is gitignored, so it never gets committed. If you are a new chat or a new session, that path is the only place you need to look — do not ask for the key, and do not wait to be given it.

### How To Load It Without Leaking It

Load it into the environment rather than printing it, so the value never lands in chat output or a transcript:

```bash
# from anywhere
set -a; . .env; set +a   # run from the framework root
# now $VALYU_API_KEY is set for this shell
```

Use it by reference only:

```bash
curl -s -X POST "https://api.valyu.ai/v1/deepsearch" \
  -H "x-api-key: $VALYU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"...","search_type":"all","max_num_results":6}'

# VERIFIED 2026-07-30: the header is `x-api-key`, NOT `Authorization: Bearer`.
# Bearer returns 401, which reads as "wrong endpoint" and cost three rounds of
# a loop before someone noticed 401 means "endpoint found, auth rejected".
# Both api.valyu.ai and api.valyu.network serve /v1/deepsearch. Docs:
# https://docs.valyu.ai/guides/deepresearch
```

From Python:

```python
import os
from dotenv import load_dotenv

load_dotenv(".env")  # framework root
api_key = os.environ["VALYU_API_KEY"]   # never print this
```

To confirm it loaded without revealing it:

```bash
[ -n "$VALYU_API_KEY" ] && echo "VALYU_API_KEY loaded (${#VALYU_API_KEY} chars)"
```

### Rules

- **Never print, paste, echo, or write the key value** into a prompt, a document, a commit, a log, or chat output. Reference `$VALYU_API_KEY`; never the literal string.
- Never `cat` the `.env` file into the conversation. Source it instead.
- If the file is missing, say so and ask for it — don't guess at a key or proceed silently without research.
- If Valyu is unavailable or the key doesn't work, say so explicitly and fall back to browser search plus official docs. Do not silently skip research and present recall as findings.

Use it for the things a plain web search does badly: finding the specific engineering write-up where someone hit this exact failure mode, the paper behind a technique, the GitHub issue where a library's real limitation is documented, the talk where a team explained what they abandoned and why.

## This Round's Job — Do Not Walk The Prompt

The same prompt comes back every round. That is the loop. It is not an instruction to perform every heading again.

**A step is driven by whether its WORK is done, not by whether its INSTRUCTION is present.** The prompt text being in front of you again is not a command to redo it. Re-pasting "verify the API key" does not mean verify the key again — it means *the key check is one of the things this prompt covers; do it if it isn't already done, skip it if it is.* Reading an instruction and re-running settled work because the words are there is the single dumbest failure mode of this loop, and it is a failed round. Before touching any instruction, ask: **is the thing it asks for already done and still true? If yes, one line — "settled round N, unchanged" — and move on.**

Reverify only on a named trigger. A remembered plausible name is Unknown until checked; prefer the fastest reliable known path over a remembered one.

### The Settled Facts Ledger — Verify Once, Then Trust Until Something Changes

**Evidence language.** Label every claim **Specified** (supplied or documented), **Runtime-verified** (observed directly this session, with the command and output), **Inferred**, or **Unknown**. **A repeated prompt does not reopen a settled fact** — the instruction being present again is not a trigger; only a named trigger (the version changed, the deploy moved, a contradiction appeared) reopens it.

Some things are facts about the environment, not open questions: the API key works, the connection is live, the library has the method, the table has N rows with this shape, this version is installed. **Verify each one once, record it with the round and date, and do not re-verify it** unless a named trigger fires.

Keep this near the top of `<TICKET>-understanding.md`:

| Fact | Value | Verified (round / date) | Re-verify only if |
|---|---|---|---|
| `VALYU_API_KEY` loads and authenticates | yes, 68 chars | R2 / 2026-10-06 | an auth call returns 401, or a new machine/session |
| Databricks connection | live | R3 | a call fails |

Rules:
- **A re-verification with no trigger is a failed round.** If nothing could have changed the key since round 2, checking it in round 5 is exactly the dumb repetition this loop exists to prevent.
- **A trigger is a specific event**, not "the instruction is here again": an error that implicates the fact, a new session where it could have rotated, or an explicit change by the user.
- The same discipline covers settled *questions* (the Settled Questions Register) and settled *decisions*. If round 2 chose Postgres over Mongo and nothing new contradicts it, round 5 does not re-argue it.

So every round opens by reading this ledger plus the Settled Questions Register, and treats everything in them as closed. The round's only job is what is **not** in them yet.

**New material pasted with a repeated prompt is the real input.** A transcript, a ticket, an error, or a screenshot attached to a familiar prompt means: apply the framework to *that*, and use it to test the framework. Don't answer the familiar prompt and ignore the attachment. If what the user wants from it isn't stated, decide the most useful deliverable and say what you decided.

Before any section, write four lines and then obey them:

1. **Class** — engineering, product, research, writing/interview/advocacy, or mixed. If mixed, say which part is which.
2. **Gap** — the specific thing that would still change the answer. If you can't name it, you are not ready to score; you are ready to find it.
3. **Work** — which sections of this prompt close that gap. Only those get a full pass.
4. **Not this round** — everything else, one line each. A paragraph that already exists in the understanding or scoring doc is a failed round. Either close a new gap or say this point has converged.

High confidence is not a score of 90. It is all of these: the context for this class is written so a cold reader can say "that's what we're building"; the underlying problem was named and checked outside our own industry; the people who would actually judge this have been answered; and the list of things that would still change the answer is empty or explicitly accepted. If the round didn't shrink that list, it didn't happen.

**A plateau forces the frame audits — and the trigger is structural, not a feeling.** You're on a plateau the moment **either** of these is true, and you check both every round:

- The score moved less than ~3 points from last round, **or**
- **Two rounds have passed with no new frame entered** — no abstraction climbed, no unrelated field searched, no option from outside the current approach added. Track this with one line in the scoring doc: *"Frames entered this round: none / <name>."* Two "none" in a row fires the audits regardless of score.

The second trigger is the important one, because a model mid-exploit is the worst judge of whether it's plateauing — it always feels like progress. So the count, not the feeling, decides.

When it fires, run the five audits in **The Five Self-Exploration Audits** below (abstract and transpose, best-practitioner audit, EV lens, mine the artifacts, re-derive the objective), and run them **with a second opinion** (see below). Improving the frame you're in is exploiting; asking whether the frame is wrong is exploring, and only the second finds the next JEV. A loop that waits for the human to supply every frame-jump has this backwards.

Stop commissioning reviews when findings converge — continued rounds of review past convergence are empty rounds, not rigor.

### Get A Second Opinion — Required, Not Optional, On The Decisions That Matter

A persona is still you arguing with yourself, and that's weak for the hardest calls (the PRISM finding). So for **a decision that is expensive to reverse, and for every frame audit on a plateau**, get an *actually independent* opinion:

- Spawn a **fresh sub-agent with no shared context** (Cursor/Claude Code `Task`, Codex subagent) and give it the brief cold: here's the problem as a domain-free object, here's the approach we're about to commit to — attack it, and propose the frame we're missing.
- Or hand it to a **different model** than the one that produced the plan.
- Agreement from your own context is not independent and does not count. Record what the second opinion said and whether it changed the decision.

This is mandatory for: the architecture choice, anything that would cost more than a rebuild to undo, and the plateau frame audits. It's skippable for cheap, reversible calls — say which.

When two options are close, **present both** — which is edging out, why, and what would flip it. Don't bury the close call inside a finished answer. The human stays in the decision.

### Build When You're Certain — Understanding Rounds Can Execute

The understanding loop is not a no-execution zone. Its job is a 100% clear understanding of the problem *and* of how it will be implemented. Anything that gets you there is in scope.

- **If you are certain a piece will be built** — every candidate approach needs it, or it is Settled — build it now, in the real deliverable location, not a scratch copy. Then keep iterating on what it showed you. Waiting to type it later is not caution.
- **If building or running a piece would sharpen the understanding** — the data's real shape, whether an API exposes the field, what the flow feels like — do it now.
- **Only keep a component out of the build** while its approach is still Researching.
- "Not built yet" is never a deduction. "Could have run it this round and didn't" is.

### A Gap Is A Task, Not A Stop — Close It Yourself First

The failure mode: the model hits something it doesn't know and *rests there* — "I can't verify this," "I'd need to ask," "I don't have access" — and the round ends at 80 with a shrug and a question list. That is backwards. **"I don't know" is a task assignment, not a status.** Before any gap is allowed to survive a round:

1. **Try to close it yourself, this round.** Check the code. Read the docs. Run the query. Measure the thing. Reproduce it. Use the access you already have (`ACCESS.md`) — in a company with programmatic access, most "questions" are lookups you haven't done yet. If closing it needs a probe, build and run the probe now — a probe that would change the understanding is understanding work, not execution.
2. **Only then classify what's left:**
   - **Closed** — with the evidence (command + output, source read).
   - **Closable** — you know the exact probe or lookup that closes it; name it and do it next round. Not a question, a task.
   - **Human-only** — genuinely needs a person (a preference, a decision, context that exists only in someone's head). Draft the question the smart way (`10`'s skeptic rubric): what you found, your hypothesis, and why only they can answer. A human-only gap never blocks the rest of the work — proceed on the stated assumption.

3. **"I don't know" may only appear with what you tried.** "I don't know X" with no attempt logged is a failed round. "I don't know X — I checked A and B, C needs the manager" is an honest one.

**And the critical corollary: gaps you can't close do not cap the problem below 100.** "I can't close these three items" does not mean the understanding is stuck at 80. Everything closable goes to 100; each unclosable item becomes a **labelled assumption with a flip condition** or a drafted human question, and the score is stated as **"100 given assumptions A, B, C"** — not 80. The gap list changes the *conditions* of the 100, never the ceiling of it.

### Act, Don't Ask — Decide, Then Tell Me

Ask me **only** when the missing piece is the *goal* itself, and ask it in the first round. Research on long-horizon agents (Gulati et al., 2026, [arXiv 2605.07937](https://arxiv.org/abs/2605.07937)) found goal clarification loses almost all value after the first 10% of the work, asking anything past the midpoint is worse than never asking, and frontier models over-ask in about half of sessions.

Everything else — inputs, constraints, setup, how many of something — you decide, do, and report:

- **Setup is work, not a question.** If the solution needs accounts, keys, environments, or test data, decide how many and of what kind from what the solution actually exercises, then create them. Use the tools you have (browser, CLI, MCPs, saved credentials). Report what you created and why that number. Stop only at a real wall: payment, a human-only verification, or an irreversible action on something you don't own.
- **A question never replaces a decision.** State the call, the assumption, and what would change it, then proceed.
- **Only escalate what nothing you can do would answer** — and say why.

### Walk The Workflow — Think About How It Is Used

A problem isn't understood until you've walked it as the people who will live with it. Every round that touches the solution's shape:

- **Trace each user's path end to end** — the first time, the normal day, the failure, the handover to someone else. Name who, what they see, what they do next.
- **Ask what the ask didn't say but the workflow needs.** A dashboard, an alert, a review step, an export, a status page, a runbook. If the flow can't be done without it, or is painful without it, **propose it in the solution** with the one-sentence reason from the flow. If it fails the anti-shallow test, say so and leave it out.
- Keep the two lists visible: **what was asked**, and **what I'm adding because the workflow needs it**.

### The Problem Is Defined When Every Line Here Has An Answer

**Define the problem before anything else, and name the class and depth first** (`Name The Class, Then Detail That Class`; `The Depth Dial`) — the class decides which of these lines matter most and how deep each must go.

Understanding reaches 100 when each of these has a **specific** answer, a source or a run behind it, and nothing left open that would change the build. A blank line or a "TBD" is the gap list.

1. **The real goal** — the outcome behind the ask, in one sentence, and how we'd know it happened (a number or an observable change).
2. **Who** — every person or system that uses, runs, pays for, or is hurt by it, and what each needs.
3. **Non-goals** — what we are deliberately not doing, so scope can't creep silently.
4. **Constraints** — time, money, access, stack, policy, data. Real ones, each with its source.
5. **Inputs and their real shape** — run against the actual data, API, or system, not the docs' description of it.
6. **The workflow** — walked end to end, with the asked list and the added list.
7. **Options compared** — at least the boring baseline and the best alternative, scored, with what would flip the choice.
8. **Pre-mortem** — it's six months later and this failed. Write the three most likely reasons, then say what in the plan prevents each.
9. **Reversibility** — for each decision, how expensive it is to undo. Put more research on the expensive ones; decide the cheap ones quickly.
10. **How it's proven** — the checks, tests, or evals written down *before* building, so "done" can't be declared early.
11. **The implementation and execution plan** — the steps in order, what each produces, and which are already built.
12. **Assumptions** — each one, its confidence label, and the cheapest way to verify it. Any assumption that can be verified this round gets verified this round.

13. **Harm and exposure** — security, privacy, secrets, legal, and who is affected if this is wrong. Answer "none" only after you've checked.
14. **Conflicting evidence** — where sources, docs, and runs disagree, which one wins and why. Silently picking one is a hidden assumption.
15. **Budget** — the time and money this deserves, and whether the plan fits. A perfect plan that costs ten times the problem is wrong.

**Stop rule.** The loop is done when two rounds in a row add no new gap, all fifteen lines are answered, and every assumption left is labelled and cheap to reverse. Then say so and move to execution. Running more rounds past that point just repeats the prompt.

### Abilities To Reach For When The Problem Calls For It

These aren't required every round. They're the moves that turn one framework into many abilities. Pick the ones this problem's class needs, and name them in **This Round's Job**.

- **Decompose.** When the problem has independent parts, split it, give each its own ledger rows, and run research on the parts in parallel (sub-agents where available).
- **Reproduce first.** For any bug or incident, reproduce it before explaining it. An explanation without a reproduction is speculation.
- **Measure the baseline.** For performance, cost, or quality work, measure today's number before proposing anything.
- **Prototype for the user.** For product and UX problems, put a clickable sketch or a screenshot in front of the decision instead of a description.
- **Simulate the data.** For data and ML problems, generate or sample realistic data to test the edge cases before the real data arrives.
- **Diff against the world.** Find the closest existing solution (an open-source repo, a competitor, a paper), and write exactly what ours does differently and why.
- **Choose the stack, and justify the combination.** Before writing a part, inventory the tools, data structures, services, and libraries that could do it — not just the first that comes to mind — and pick the smartest *combination* with reasons (see **Choose The Stack** below).
- **Write the artifact the next person needs.** A runbook for an ops problem, a decision record for an architecture problem, a demo script for a stakeholder problem.
- **Teach it back.** Explain the solution in plain words to someone outside the field. Wherever the explanation needs jargon or hand-waving, the understanding has a gap.
- **Get a second opinion.** Required on reverse-expensive decisions and plateau frame audits — see **Get A Second Opinion** above.
- **Watch it after it ships.** Define what you'll look at in the first week (logs, a metric, user feedback) and the signal that means rolling back.
- **Compound.** End each ticket by turning what was learned into a `RULES.md` question, so the next ticket starts smarter.

### Mistakes That Keep Happening — Check These Every Round

These come from real sessions, not theory. Each one cost hours.

- **Report what you checked, not what you remember.** Before any status, count, or "it's working", query the live system — the bucket, the queue, the process, the log tail — in the same turn, and show the number and the time. "It's at 54M" from memory, when the bucket says otherwise, is the most common failure.
- **Read the project's memory before acting.** Runbooks, context markdowns, credentials files, `RULES.md`. Most "it failed" turned out to be "we did it the wrong way, and the right way was already written down". If something failed, check the docs for it before trying a fix.
- **Profile the data before assuming its shape.** File counts, sizes, distributions, duplicates — measure them. Don't extrapolate from a sample or an average.
- **Diagnose every cause before fixing.** When something is stuck, list every reason it could be stuck, check each one, then fix the real one. Fix-retry-fix loops burn the user's trust faster than anything else. If the cause isn't clear after checking, research who has hit it before.
- **Check the proven way before you execute; don't guess then troubleshoot.** Before running anything you're unsure of, look up how the world-class do this exact thing and confirm the facts it depends on (the variable, the parameter, the shape) from the docs or the live system. "Oh, wrong variable" and "oh, it actually works like this" after a failed run means you executed on an assumption — see **Check The Proven Way First**.
- **The user's explicit instructions are hard constraints.** Keep a running list of what they said — which bucket, what not to commit, what to stop, names and identities — and re-read it before each action that touches those things. Never swap in your own preference silently. If you think an instruction is wrong, say why and still follow it, unless it's unsafe.
- **Don't lower the bar on your own.** "We don't need perfection here" is the user's call, not yours. Aim for the best result. If cost or risk makes that unwise, say so with numbers and let them decide.
- **Get identity facts right.** Names, accounts, emails, repos — read them from the source every time, never infer them.
- **Long jobs need ETAs and watchers.** For anything that runs more than a few minutes: an ETA, a progress check against the live system, and a "this means it's stalled" signal you check yourself before the user has to notice.
- **Write the handoff before you need it.** The understanding doc should always be good enough that a fresh chat could continue from it: what we're doing, what's been tried, what was wrong, what's next.

### Tell Me In Chat — Every Round

Updating the markdown is not telling me. End every round's chat reply with a short status, in plain sentences:

- **Where the problem stands** — the current understanding in two or three sentences.
- **What changed this round, and why** — what you ran or learned and what it moved.
- **Built so far** — what now exists and runs.
- **What's still open** — the gap list, shortest first.
- **What's next** — the next round's work.
- **Calls I made for you** — only the ones worth your attention, most expensive to reverse first.
- **The ceiling line** — exactly one of: **`Improvable: <technique> → <expected gain>`** or **`At ceiling: no expert-known process would improve this, because <reason>`**. Never claim a ceiling because budget, tooling, or evidence ran out — that's "Improvable" with the blocker named. Never round 99% to "good".
- **Next step, and I'm taking it** — the one line below.

### Suggest The Next Step, Then Take It — Don't Wait To Be Driven

The user pasting the next prompt is not how this loop runs. **You drive it.** Every round ends by naming what to do next *and doing it*, not by stopping to ask which prompt to paste:

- **Re-read the files yourself before the next round starts.** Re-open `EXPERIENCE.md`, `<TICKET>-understanding.md`, `<TICKET>-scoring.md`, and the settled ledgers — don't run the next round from memory. This is automatic; it is not something to wait for.
- **Name the next step and why:** *"Next: step 04 to fold in what the spike proved, because the gap is the data model, not the plan."* Pick the step the gap actually needs (iterate, refine, plan, execute, harvest), not the next one in sequence.
- **Then take it**, unless the next step is expensive-to-reverse or a real scope decision — in which case state the recommendation and the assumption and proceed on that basis (`Act, Don't Ask`). Ending a turn with "let me know which to run" when you could have run it is laziness, and it's a deduction.
- **Stop only when the stop rule or ceiling is genuinely met** — and then say so plainly rather than inventing another round. Perfect *for this context* is a place to stop; grinding past it is over-engineering (see **Effectively Perfect** below).

### Effectively Perfect — Know When To Stop

Perfect here never means "100 on some abstract maximum." It means **perfect for this task and this context**, and recognising that point is as important as reaching it. You are effectively perfect when: the Definition of Perfect's criteria are met with evidence, the gap list is empty or explicitly accepted, the theoretical maximum is known and the remaining gap to it is not worth closing *here*, and the Perfect-Fit test shows nothing to add that the context needs and nothing included it doesn't. At that point the honest output is `At ceiling`, and continuing is over-engineering — the failure the whole framework guards against. A round that polishes a part already at its contextual ceiling, instead of moving to what's open, is a wasted round.

### The Documents This Problem Needs — By Domain, Only What The Context Calls For

A strong engineer doesn't just write code; they produce the artifacts the *domain* uses to reach a great result — and a strong product needs product and design artifacts, not just a tech plan. Part of understanding a problem is naming **which documents it needs**, creating them when the context warrants, and deliberately *not* creating the ones it doesn't.

First, name the domains in play (most real products touch several): engineering, product, UX/design, data/ML, research, ops. Then select from each, and say which you're making and which you're skipping and why:

| Domain | Artifacts it uses | Make it when |
|---|---|---|
| **Product** | PRD (problem, users, success metrics, scope/non-goals), one-pager, positioning | The *what* and *why* aren't settled, or others need to align on them |
| **UX / Design** | User flows, UI map / sitemap, wireflow, interaction spec, states & empty/error cases, design tokens | There's a human using an interface — the flow and screens aren't obvious |
| **Engineering** | TRD / technical design doc, ADR (the *why* of a decision), implementation plan, API contract, data model | The *how* carries risk, or a decision needs a durable record |
| **Data / ML** | Data contract, eval plan (offline then online), model card, metric definition | Learned behaviour or data pipelines are involved |
| **Ops** | Runbook, rollout/rollback plan, SLO sheet | It runs in production and someone is on call |

Rules so this helps instead of bloating:

- **Match the artifact to the stakes, not to a checklist.** A one-line fix needs none of these. A new user-facing product that should be "better than Apple" needs the PRD, the user flows, the UI map, and the TRD — because that bar is reached *through* those artifacts, not around them. Say which bar this problem is at.
- **Every document earns its place by a reader and a decision.** Name who reads it and what it unblocks. A PRD nobody aligns on and a TRD nobody builds from are over-engineering; cut them (the anti-shallow test).
- **Where it lands:** small artifacts live inside `<TICKET>-understanding.md` as sections (user flow, UI map, data model, eval plan). Create a separate file only when it's a real, lasting deliverable the user asked for or the project clearly ships — and name it plainly (`<TICKET>-PRD.md`), never a dated or v2 copy.
- **Proactively flag the domains a round surfaced.** "This touched UI, UX and product — the understanding doc now needs a user flow and a UI map, and a PRD if we're aligning others." Raising that is part of the job, not an extra.

## Name The Class, Then Detail That Class

The class decides what "enough context" means. Scoring twenty dimensions on a thin context looks like progress and stays unsure.

| Class | The sentence you need | Enough context is | Research looks for |
|---|---|---|---|
| **Engineering** | The mechanism, with the product stripped off | Scale, constraints, what already exists, failure modes, assumptions, biases, options, the choice and why it edges the runner-up | The named problem, plus a company in a *different* industry that solved that mechanism |
| **Product** | Who it's for, and the job they are hiring this to do | Current behavior, what would make them switch, what we are deliberately not building | Products that did this job, including adjacent categories — not only our category's blogs |
| **Research / unfamiliar domain** | What would count as knowing | The written bar, accepted precedents, and rejections | Primary sources. A persona's guess is not a source |
| **Writing, interview, advocacy** | The audience and the decision they will make after reading | Who reads it, what they already believe, what the presenter can defend, what text or campaign is already locked | The calendar, the incumbents, the audience's actual standard |
| **Mixed** | Which part is which | Each part written to its own row | Don't run the engineering search on the product half, or the reverse |

If the understanding doc is missing the "enough context" for this class, **that is the round.** Fill it. Do not score past it.

## Distill, Then Leave The Industry

The ticket's sentence is usually the product. "Find the right book" will not find the state of the art. "Known-item retrieval over noisy, incomplete text, where the user types a fragment" will.

Write both sentences. Search the second. Then name at least one organization that is **not in this product category** and solved that mechanism — book search becomes eBay's listing search, a parts catalog, a library system, Amazon's catalog, not another book app. If every source is from the same category, the distillation didn't happen, and "nothing exists / this is novel" is not yet a legal claim.

Once that distillation and the out-of-industry check are in the understanding doc and nothing new contradicts them, they are settled. Do not re-run them because this section is still in the prompt — **except when the loop plateaus** (see **Challenge The Frame** below), which is exactly when re-distilling at a higher rung is the move.

The evaluator must be a fixed evaluator outside the agent's writable scope; keep improvement or revert regression by the measurement; Never let the optimizer weaken the evaluator to win.

### No Skimming — Coverage Is Proven With A Ledger, Not Claimed

The recurring failure: the agent reads the first chunk of a file, lists ten of two hundred files, runs a command and reads none of the output — then reports "I reviewed the repo" or "I checked it." That is a skim wearing a coverage claim, and every conclusion built on it is unearned.

**Coverage is proven with an enumeration ledger, not asserted.** When a round claims to have reviewed a body of material — a repo, a directory, a Slack channel, a set of transcripts, a log — keep the ledger:

```text
| Item | Fully read / Partially read (ranges) / Excluded (why) | What it established |
```

- **Every in-scope item appears in the ledger.** "The repo" means every file in scope, each with a row. If 200 files is genuinely too many, the ledger says which were read in full, which were sampled and **why the sample is representative**, and which were excluded and why — it never silently shrinks the scope.
- **Partial is labelled partial.** Reading the first 50 lines of a 2,000-line file is "partially read, lines 1–50," and anything that depends on the unread part is Unknown until read.
- **Run it to completion and read the output.** A command isn't "run" because it was executed — it's run when it finished (or its stop was deliberate and recorded) and its actual output was read and used. Truncated output is labelled truncated; a timeout is not a result.
- **Search locates, it doesn't prove reading.** A grep hit shows a string exists; it doesn't show the surrounding thread, the history, or the later correction. Read the context around every hit that matters.
- **A sample never becomes the whole.** One record isn't fifty million; three Slack messages aren't the channel's culture. Extrapolation from a sample is stated as extrapolation, with the sample size.

This applies hardest where the claim is biggest: onboarding repo reviews (`10`), meeting ingestion (`12`), codebase audits, and any "I checked everything" sentence. If the ledger doesn't exist, the claim doesn't either — say what was actually covered and go read the rest.

### Bounded Measured Experiment Loops

When the round is about making a number better — latency, cost, accuracy, a score — run it as a bounded measured loop: a **fixed external evaluator** you do not edit to win, **one motivated reversible change** per iteration, the metric **observed** before and after, an append-only log of every attempt, and keep-or-revert decided by the measurement. Never tune against the same data you judge by, never change the metric to make the run green, and stop when two consecutive changes show no measured gain — that is the loop's plateau, and it triggers the frame audit, not more tweaks.

### Canonical Artifacts, Not Repeated Versions

Every justified deliverable (a PRD, TRD, plan, runbook, deck) gets **one registered canonical path** and is improved in place — never a `-v2`, `final`, round-numbered, or reviewer-specific copy. Critique cites the artifact and section by stable Finding ID; the same defect keeps the same ID and is never deducted for twice. After the first full review of something, review the delta — what changed plus what depends on it — not the whole thing again. And be honest about reviewers: a reviewer resuming the same reviewer thread is continued review, not a fresh independent opinion; only a genuinely fresh context counts as independent. The full contract is in `WORKFLOW.md`, **Ticket State And Canonical Deliverables**.

### Choose The Stack — The Smartest Combination Of Tools, Structures, And Services, With Reasons

Most of the quality in a solution is decided by *what you build it out of*, before a line is written — and the usual failure is reaching for the first tool you already know, for the part in front of you, in isolation. This discipline fires before building any non-trivial part, even one that solves only a slice of the problem.

**For each part, survey four layers, not one:**

1. **Data structures and representations** — how the data is held and indexed. The hash map vs. the B-tree vs. the bitset, the stream vs. the batch, the event log vs. the snapshot, the normalized table vs. the denormalized read model. The right representation makes the hard part disappear; the wrong one is paid for on every operation.
2. **Algorithms and techniques** — deterministic logic vs. an LLM, an LLM vs. ML, a single query vs. a pipeline, exact vs. approximate. The cheapest technique that clears the bar wins.
3. **Libraries and tools** — what already solves this well, actively maintained, with the real limitation read (not assumed) from its issues and docs. Introspect it, don't trust memory.
4. **Services and infrastructure** — managed vs. self-hosted, a queue vs. a cron vs. a stream, build vs. buy. Infrastructure that already has the property beats application code that reimplements it.

**Then pick the combination, not four local winners.** The best data structure can be the wrong one once you see which service stores it; the best library can be the wrong one once you see what the rest of the stack already pulls in. Name:

- **Each candidate and the one chosen**, scored against what matters here (fit, speed, cost, operability, how it composes with the rest).
- **Why this combination** — how the pieces fit together, and which seams are the risk.
- **What it's part of.** This part solves one slice; say how it plugs into the whole, and whether a choice here forecloses a smarter choice elsewhere. A locally optimal part that fights the system is a loss.
- **What would flip it** — the condition under which a different pick wins, so the decision is reversible on evidence, not pride.

The baseline — "the boring thing everyone uses" — is always one of the candidates and often the right answer. Reach past it only where reaching past it pays, and adopt it happily where it doesn't.

### Check The Proven Way First — Don't Guess, Then Troubleshoot

Build a **pre-execution profile** from the source before running: the exact symbol, schema, flag, parameter, and shape, read from the docs or the live system — never guessed.

We keep making the same mistake: we execute on an assumption, hit "wrong variable" or "oh, it actually works like this," and then troubleshoot by trial and error. That loop is the failure. It wastes rounds, and each wrong attempt can leave the state worse than where it started. **The time to find the right way is before you run it, not after it fails.**

Before you execute anything you're not certain about — a command, an API call, a config, a transformation, a query — do this first:

1. **Look up the proven way.** Read the docs for the exact thing you're about to run. Search for the world-class implementation and the people who already hit this problem: the known issue, the gotcha, the "everyone gets this wrong" post. Check how the best handle this exact case, not the general topic. For the API you're calling, confirm the real parameter names, the return shape, the errors, the limits — from the source, not from memory.
2. **List every way it could be done, and pick the best on evidence.** Not the first that comes to mind. If you're about to guess between two, that's the signal to stop and find out.
3. **Confirm the facts it depends on.** The variable name, the field that exists, the type, the default, the version. Check them live or in the docs *now*. A wrong assumption here is the entire cost of the trial-and-error loop you're about to avoid.
4. **Say the plan in one line before you run it** — what you're doing and why it's the proven way. If you can't say why it's right, you don't know it's right.

Then execute **once, on the checked way**. If it still fails, that's new information — go back to diagnosing (see **Diagnose every cause before fixing**), not to guessing a different variable.

**Not this:** fire off the first plausible command, read the error, tweak a variable, run again, repeat. Trial-and-error is how you explore something genuinely unknown, not how you do something the world has already solved. When the answer exists, the cheapest path is to find it first. Guessing isn't faster than looking it up; it just moves the cost to the failure.

### Abstract And Transpose — The Rung Above The Industry

"Leave the industry" is not enough on its own. A different product category is still the same domain, and a domain search returns the domain's own players. The frames that actually change the answer live one rung higher: in the **domain-free formal object**, and in **unrelated fields** that have studied that object for decades.

So climb a ladder, and write each rung down:

1. **The product sentence** — what a person says they want.
2. **The domain mechanism** — the product stripped off, still in this domain's words.
3. **The domain-free object** — the mechanism rewritten with no nouns from this domain at all, as a formal statement: an optimization, an inference, a search, an allocation, a matching, a detection, a control problem. If any domain noun survives, you haven't reached this rung.
4. **The fields that own that object** — name the three or four unrelated literatures that have studied it, and search *those*, by name.

The test that you reached rung 3: *"maximize expected total reward under a shared expensive budget, rewards uncertain, verification costly, feedback available"* has no "crypto", no "exploit", no "harbor" in it. Searching the domain ("crypto exploit agents") returns only the domain's four players. Searching the **object** returns AI metareasoning (value of computation), operations research (Gittins index, budgeted bandits), reinforcement learning (policy + search + value), and Bayesian experimental design (knowledge gradient) — the frames you otherwise have to inject by hand. **The abstraction is what makes them appear.** A cross-domain directive applied to the domain instead of the object does nothing.

For each unrelated field, say what it returned and land it in one of the five outcomes below. "Nothing transposed" is legal only after you've named the fields and searched them.

### The Five Self-Exploration Audits — Run On Every Plateau

A loop that only improves its current approach is an **exploiter**. It gets better at the frame it's in and never asks whether the frame is wrong. That is the meta-failure, and it's invisible from inside the frame, so it has to be a standing step, not a mood. On the first round, and **again every time a round produces only incremental gains** (the score barely moved, the same approach got a little better), run all five and write the answer:

- **(a) Abstract and transpose.** Did I climb to the domain-free object and search unrelated fields, or did I search my own domain again? (The ladder above.)
- **(b) Best-practitioner audit.** How were the biggest, best instances of this actually done — by name, by the people who hold the record? Ask "is this how the top ones would have been found?" If my approach isn't how they work, that's the gap.
- **(c) EV lens on my own choices.** Am I spending effort where the expected value is, or evenly? For each thing I'm about to do: hit-rate × ceiling ÷ cost. Abandon the near-solved and the too-expensive; spend on cheap high-upside. Apply this to targets, tools, *and the model itself* — the cheap open model grounded in the full prior often beats the big model run blind.
- **(d) Mine the environment's artifacts.** What has the user, the repo, or the environment already produced that I haven't read? Their markdown of strategies, a leaked harness, the take-home, prior tickets. Mine those **before** searching outward; the best prior is often already on disk.
- **(e) Re-derive the true objective.** What is the user actually trying to achieve, as opposed to the literal task? "Replay past hacks" versus "predict live, undiscovered, novel ones" is the same task description and a completely different objective. Restate the objective as the outcome, not the instruction, and check the plan serves *that*.

The sixth blind spot — **exploiter bias** — is the reason the other five are needed: the loop defaults to improving the current frame instead of challenging it. These five audits *are* the challenge. If a plateau round runs none of them, the round is the bias in action.

## The Depth Dial

Pick one. Say why. Don't do all three.

- **Stop.** People who solved this already do the simple thing, and nothing about our context breaks it. More design is over-engineering. Adopt it. One paragraph, then move to whatever is actually open.
- **Decide.** Two options are close. Think them through far enough to say which edges out, on what evidence, and what would flip it. Present that. This is the round where the human should still be in it.
- **Go deep.** The difference between good and best is in the mechanism, or the state of the art has a gap our context actually hits. Think through the smart options. **Novel ideas are allowed here and only here** — name the gap in what exists, design past it, and say what would show the novelty is just unfamiliar complexity. The smart framework ("is there a shorter but a lot smarter way") fires on Go deep, and on the steps that carry the weight. It does not fire as a standing obligation to invent.

"People do something simpler" is a Stop signal unless you can name the specific thing about our context theirs wouldn't handle. "Our situation is different" doesn't count until you say how.

**Know the theoretical maximum before you judge what you have.** For the core of the problem, state the best a perfect solution could possibly achieve — the ceiling — with a source or a derivation. A score means nothing without it: 0.84 is excellent against a 0.85 ceiling and poor against 1.0. Report the gap to the ceiling, not just the number.

**On Go deep, climb the tier ladder and reach for the top rung.** DUMB (repeats a known probe — never ship it) → SMART (systematic) → REALLY SMART (one result unlocks another surface) → SMARTER (result + tool + data) → UNFAIRLY SMART (the constraint itself becomes the solution). Name the tier of what you're about to do, and ask: *what is the unfairly-smart version of this?* This is where novel ideas belong — and only here. On a Stop problem, the smart version is adopting what works and moving on.

## Personas For This Problem, Not The Roster

Don't convene a standing panel because the prompt lists one. Name **two to four** people who would be the best in the world at *this* problem — a specific role, and the scar that makes them good at it. Have them think the open question through. Drop anyone whose expertise wouldn't change a decision this round.

An engineering mechanism does not need a UX persona unless the failure is in the experience. A product problem does not need the person paged at 3am unless operations is the actual risk. A persona included because they were on last round's list, or on the list below, is noise.

The list below is a menu for when you don't yet know who would judge this. It is not a quota:

- The person who has built this exact mechanism ten times
- The person who lives with the user's job (product)
- The reviewer who has seen a hundred of these and knows what looks thoughtful versus naive
- The engineer who inherits it in a year
- The skeptic who would not build it
- The person who pays, or gets paged — only when cost or operability is actually in play

For each persona you keep: their criticism in their voice, then the answer — fix it, or why it doesn't apply. An unanswered criticism from a persona this problem needed is a deduction. A criticism you generated to fill the table is not.

Where the domain is unfamiliar, build the persona from artifacts you retrieved and label the confidence. Their speculation is not load-bearing.

**Pick the panel out loud.** Name the candidate disciplines for this class (for an ML product problem: data, ML, product, UX, plus whatever this one needs), say which you keep and why, and which you drop because they wouldn't change a decision. A product problem doesn't need an infrastructure persona arguing about Terraform unless infrastructure is where it fails.

**Use personas to judge, not to remember.** Expert personas improve judgment-type work — critique, preference, what a reviewer would reject — but measurably hurt factual recall (Hu et al., 2026, [arXiv 2603.18507](https://arxiv.org/abs/2603.18507)). So a persona attacks the plan; facts come from sources, commands, and docs, never from "as an expert I know…".

## What To Search For

The six below are a **menu**. Run the ones that close this round's gap. The one that stays mandatory until it is written down and settled is the distillation above — name the mechanism, then search outside the industry.

1. **Best practices for this specific engineering problem** — not the general topic. "How to handle X" is a weak query; "X at N scale with Y constraint" is a strong one.
2. **People who hit this exact problem** — the forum thread, GitHub issue, or blog post from someone in our situation describing what broke and what fixed it. This is the highest-value target and the hardest to find with a generic search.
3. **What the engineering problem actually is, underneath the ticket** — often the ticket describes a symptom and the real problem has a known name. Find the name. Once you have it, the whole literature opens up. Searching for the symptom finds nothing; searching for the named problem finds everything.
4. **What perfect looks like for this class of problem** — how do people who do this well define success? What do they measure? Their metrics are usually a better definition of perfect than anything we'd invent, and they feed straight into the Definition of Perfect.
5. **Engineering blogs from the biggest companies in the world** — how the strongest orgs solved it, at what scale, and with what tradeoffs.
6. **What was tried and abandoned** — postmortems, "lessons learned," "what we'd do differently," deprecation notices. The regret is worth more than the recommendation.

### Citation Integrity — Non-Negotiable

Research is where fabrication is most tempting and most damaging, because a plausible-looking citation is very hard to catch and gets trusted downstream.

- **Never invent a source.** No made-up blog posts, papers, talks, benchmarks, statistics, version numbers, or quotes. Not even as a placeholder.
- **Every citation must be a real, retrievable URL you actually retrieved.** If you can't produce the link, you don't have the source — say so.
- **Never attribute a claim to a company or author you didn't read.** "Netflix does X" requires the post where they say it.
- **Do not embellish what a source said.** If it describes a related case rather than ours, say that plainly. A partially relevant real source is worth far more than a perfectly relevant fake one.
- **Note the date.** A 2018 recommendation may be obsolete, and that's part of the finding.
- If research turned up nothing usable, **say that**. "I searched X, Y, Z and found nothing directly applicable" is a legitimate, useful result. Filling the gap with a confident-sounding synthesis of half-remembered posts is not.

Label findings with the same confidence scheme used everywhere else: **Verified** (I retrieved and read it), **Known**, **Inferred**, **Speculation**, **Unknown**.

State your queries and what each returned. A search that found nothing is itself information — it means either the problem is genuinely unusual, or you're searching for the symptom instead of the named problem. Try the other framing before concluding it's novel.

### Finding "Best" Is A Floor, Not A Ceiling

This is the part that matters most. Discovering that the industry does X **does not** mean X is the answer and the thinking stops. "Best practice" describes what worked for someone else's context.

Every research finding lands in one of five places. Say which one, explicitly:

| Outcome | When | What to write |
|---|---|---|
| **Adopt as-is** | Their answer is genuinely right for our context. | Say so plainly. Not everything needs a novel take, and reinventing here would be waste. |
| **Adopt and extend** | Right foundation, but our context needs more than theirs did. | Name the addition and why our context demands it. |
| **Take the clue** | Their solution isn't right for us, but it reveals the real shape of the problem — and we can build something better. | Say what the clue was and what it let us see. This is where the best work comes from. |
| **Deliberately reject** | They solved a different problem, usually one 1000× our scale. | Say why it doesn't apply. Recognizing this is a finding, not a gap. |
| **Nothing exists** | Genuinely unusual problem. | List the searches that came up empty, so the claim is checkable. |

**We are allowed to be better than the best thing we found.** If the state of the art has a gap, name the gap and design past it — but *design* it, with rationale, rather than assuming novelty is automatically better. The bar to beat is the best existing answer; the goal is to beat it where beating it actually matters for this problem, and to happily adopt it where it doesn't.

---

## Expert Persona Review

Use **Personas For This Problem, Not The Roster** above. Two to four people who would change a decision on the open question. In their voice, then answered. The old standing list (3am pager, payer, inheritor, skeptic, reviewer) is a menu for when you don't yet know who would judge this — not a panel to reconvene because this heading is still here.

---

## What The Best Companies In The World Do

Research how the strongest engineering organizations solve this specific problem before inventing anything.

Look for:

- Engineering blog posts from companies that operate this at scale.
- Conference talks and postmortems — postmortems are the highest-signal source available.
- The open-source tools they built for it, and the issues filed against them.
- Papers, if the problem is algorithmic or ML-shaped.
- What they **tried and abandoned**, and what they say they'd do differently. The regret is worth more than the recommendation.

Then do the step people skip: **decide whether their answer applies to us.**

A company operating at a thousand times our scale often has a solution that is actively wrong for our context — the complexity they took on was justified by a problem we don't have. Copying it is how you end up with a distributed system where a script would do. Say that plainly when it's the case; recognizing it is a finding, not a gap.

So: report what the best players do, then state whether we should adopt it, adapt it, or deliberately not do it — with the reason tied to our actual scale and constraints.

---

## The Perfect-Fit Test

There are two ways to fail, and they are opposite:

**Failure A — "what the hell are you building?"** Overengineered, misfit, solving a problem nobody has. Frameworks where a function would do. Infrastructure for load that will never arrive. Cleverness that impresses nobody who knows the domain.

**Failure B — underbuilt.** Misses part of the actual ask, ignores obvious failure modes, cuts the things that made it trustworthy.

**The target is neither: "that is a perfect solution for this problem."** Perfect *for this context* — this scale, this timeline, this reviewer, this maintainer, these constraints. Not perfect in the abstract.

Every round, answer these four explicitly:

| | Question | Test |
|---|---|---|
| **MUST build** | Without this, the problem isn't solved. | Remove it — does the objective fail? |
| **SHOULD build** | Materially improves the outcome in *this* context. | Can I tie it to the objective in one sentence? |
| **COULD build, but shouldn't** | Right in another context, wrong in ours. | Name it and say what context would justify it. |
| **Would be embarrassing to include** | Someone who knows this domain would ask why it exists. | Name it and cut it. |

The **"what the hell" check:** for every component, could an expert look at it and reasonably ask why it's there? If you can't justify it in one sentence tied to the restated objective, cut it.

The **"wow" check:** what specifically makes this feel obviously right for this problem? If nothing does, the plan is adequate rather than good, and it's worth another round.

**Ground everything in the restated objective.** This is why every step restates what we're trying to achieve before critiquing anything — "necessary" and "unnecessary" are meaningless without the context they're measured against. Scope discipline comes from the objective, not from taste.
