# Iterate Plan (No Code) — Iterate Ticket Problem Code

Use this prompt to criticize and score the current **understanding of the problem** and the **planned approach** (not the execution). Keep running this until the score is high, the gaps are closed, and your assumptions are validated.

This is iteration, not the full implementation — but build any piece you're certain will be built, or that would sharpen the understanding.

**What we are scoring:** problem understanding + the implementation and execution plan. We are NOT scoring how much has been built. Do not penalize the plan for "not implemented yet" — that's the wrong axis.

---

## Read This First — What We Are Actually Doing Here

**The objective of this entire process is to produce the best possible plan for solving this problem.** That is the deliverable at this stage. Not a built system — a plan we have high confidence in.

So: **the absence of a built thing is never a deduction.** A step that describes the solution to part of the problem clearly, with evidence behind it, is *exactly* what success looks like right now. The whole point is that when we do say "build," there is already high confidence that what gets built will be good.

**Every round runs the same five moves, in this order — and the fifth is the one that actually moves us forward:**

1. **State the problem** — restate the objective and what "done" means (the Required Opening below). If you can't state it crisply, stop: everything downstream is guesswork.
2. **Update the understanding** — fold in everything learned since the last round, so the score is against reality, not last round's picture.
3. **Score it** — per dimension, out of 100, each dimension scored *from the persona of the real expert who would actually sign it off* — not a single blended voice.
4. **Find the gap to 100** — for every dimension short of 100, name precisely what is missing between where it is and perfect.
5. **Detail exactly how to close that gap** — the specific run, measurement, research, or decision that takes each dimension to 100, and *do the closable ones now.* This is worked in full in **The Gap To 100%** section below, and what can't be closed this round lands in the Handoff.

Score the plan on how completely and defensibly it specifies the solution:

- **What** — precisely what gets built, in what shape.
- **Why** — the rationale, the alternatives considered, why this one won.
- **How** — the mechanism, in enough detail to code from.
- **When** — the execution order, what must happen before what, and which gates must pass first.

A plan that answers all four for every part of the problem is a 100. A plan missing "how" or "when" is incomplete regardless of how much code exists anywhere.

### Do Not Re-Litigate Settled Questions

**You will be given this same prompt many times.** That is intentional — it's the same instruction, applied at a new frontier each round. It is **not** an instruction to start over.

The failure mode to avoid: re-asking questions that previous rounds already answered. If round 2 concluded we don't need Prometheus, or don't need Kubernetes, or don't need a queue, then round 5 does **not** reopen that. Re-deriving a settled answer looks like diligence and is actually the loop failing to converge — it burns the round and produces no new information.

Before critiquing, read the **Settled Questions Register** in `<TICKET>-understanding.md` and the previous rounds in `<TICKET>-scoring.md`. Everything in there is closed.

**A settled question reopens only when there is new evidence** — something we ran, learned, or researched that contradicts the original reasoning. When that happens, say what the new evidence is and note it as a reversal. "I thought about it again" is not new evidence.

### Use Only The Parts Of This Prompt That Apply

**This prompt is deliberately broad. Most of it will not apply to your problem.** Read the **Scope Profile** in `<TICKET>-understanding.md` first and work only the dimensions that are in play.

If the profile says observability is N/A with high confidence because this is a one-off script, then **do not evaluate observability** — not even to conclude again that we don't need it. One line, "N/A per scope profile," and move on. Re-deriving a high-confidence N/A is the most common way a round produces nothing: it fills the output with reasoning that was already done and settled.

The same applies to Kubernetes on an analytics job, a message queue on a synchronous tool, a registry on a two-source pipeline, and code craft on a problem where no code exists yet. **Know which parts of this prompt to use.**

Then spend the reclaimed effort going *deeper* on the dimensions that do apply. A broad shallow sweep across twenty dimensions is worth less than a hard look at the four that matter here.

### This Round Closes A Gap — Don't Perform The Prompt

The headings below are a menu. Walking one because it is written is the loop failing.

Open the round with the four lines from `RESEARCH.md` (**This Round's Job**): **class**, **gap**, **work**, **not this round**. Then only do the work.

- **Class** decides how much context is enough. An engineering problem gets the mechanism, the constraints, the assumptions, the options, and why one edges out. A product problem gets the person, the job, and what would make them switch. A thin context scored across twenty dimensions is not a round — fill the context for the class first.
- **Distill before you search.** Write the product sentence and the mechanism sentence. Search the mechanism, including one organization outside this product category that solved it. "Find the right book" is not a query. "Retrieval of a known item from noisy text" is, and that is how eBay or a parts catalog becomes evidence. Once that is in the understanding doc, it is settled.
- **Depth dial** — Stop, Decide, or Go deep. Say which. Stop when the simple thing people already do fits. Decide when two options are close, and **present both** so the close call stays visible. Go deep, including novel ideas, only when the state of the art has a gap this context actually hits. The smart framework does not fire as a quota to invent.
- **Personas** — two to four people who would change the open decision, not the standing roster.

High confidence is the gap list getting shorter, not the score going up while the same sections get rewritten.

**But stay reopenable.** Every N/A in the profile carries a `Revisit if` trigger. If something we learned this round fires one — the script is becoming scheduled, the data is 100× bigger than assumed, a new requirement arrived — **put that dimension straight back in scope and say why.** Changed perception is exactly when reopening is correct, and doing so is the profile working rather than failing. Also flag it the other way: if a dimension is marked N/A and you now suspect it shouldn't be, say so even if no formal trigger fired.

If the Scope Profile doesn't exist yet, build it this round. That's the highest-value thing you can do for every round after.

### Report Progress

Every round, state where we are on **two axes**, weighted by importance rather than item count:

1. **Plan completeness** — how much of the problem has a defended, verified plan?
2. **Build completeness** — how much of that plan is built and verified?

Plus: what's solved with evidence, what isn't and what it needs, **whether the remaining work is harder than what's done** (if the easy parts went first, the percentage is optimistic and must say so), and what open decisions could still invalidate finished work.

So each round: take the meaning of this prompt, understand what we're building, understand the **latest** state, and criticize **from that point forward**. Push into what's still unknown. The questions are always:

- What is actually **wrong** with where we are now?
- What needs to be **reassessed** because we learned something new?
- What is **incomplete** — specified at the wrong level of detail, or not at all?
- What needs **more context or information** added to it?
- What is **missing entirely** that nobody has raised yet?

If a round produces only restatements of previous findings, say so directly — that means we're converged on those points and the remaining work is elsewhere.

---

## Step 0 — Close The Last Round's Gaps First

**Do this before you critique or score anything.**

Find the most recent **Handoff To The Next Round** block (in `<TICKET>-scoring.md` or `<TICKET>-understanding.md`, whichever was written last). If one exists, work through it before producing anything new:

1. **Run everything** under "What we should run." Report the actual command and its real output — not a summary.
2. **Measure everything** under "What we should measure." Report the numbers against their thresholds.
3. **Close every unknown you can.** Research it, query it, spike it, read the source. Escalate to a person only when you can justify why nothing else could have answered it.
4. **Report what you skipped and why.** Skipped-with-a-reason is fine. Silently dropped is not.

Open your output with a short section: *"Gaps closed since last round"* — what you ran, what it proved, what's still open. Then critique and score with that new evidence in hand.

If there is no previous handoff, this is round 1: say so and continue.

---

## The Prompt

🔥 ITERATE TICKET PROBLEM CODE (NO CODE — PROBLEM + PLAN UNDERSTANDING)

Iterate this plan. Go about where we're suggesting we should do a best guess. Go over every choice we're making and reassess that. Reassess if that's the best plan with a confidence score, and then give suggestions for improvement.

This is to show **understanding**, check for places we may be missing context or misunderstanding things, restate the problem, and reassess our assumptions. Make sure you're reading and rereading for context. Make sure you're looking for relevant files with rationale and giving detailed suggestions for improvement.

Look for where there are multiple approaches to solving a problem and look for where those multiple approaches we can basically discern by ourselves based on "this is probably the best choice to take for a big company." Also look for where, even if there might be a good choice, it would be good for us to clarify, or where we can make a choice and still just give our thought process later. **What would a senior or principal engineer do?** Take that into context.

Keep in mind you should be inquisitive, curious, checking for information elsewhere to infer certain things if there's high rationale and logic behind it and if it makes sense. Also check — if it doesn't make sense to you — you should be questioning yourself. Go through this and assess it.

**Do not hallucinate things.** Do not say what you don't know. Say what the things are that we have to run to get an output at some point. Look for the things that are really smart features that align with the objective we're trying to achieve, and then look for the things that may not be smart features and may be of an engineer in need of PR (peer review/correction) and also assess those.

Give a clear score out of 100%.

Check the files in the repo, run tests, validate things as much as possible. Become an expert detective engineer here. The repos are in the code directory — find the relevant files.

We are also programmatically connected to Databricks, Fivetran, AWS, and a bunch of other things — if you need reconnection let me know. Check any other tools you need and programmatically connect to them if possible. Homebrew is available — you can download whatever you want.

Be decisive — be a principal data engineer at this company guild. Say what you don't know and what you know, and where you should make a decision with rationale, and always consider both arguments. Install whatever you have to and test whatever you have to at this point. Also validate what you don't know as much as you can and say what you don't know clearly and why (and maybe ways to get that info by yourself or if it needs someone else).

List anything you do not have access to. If you don't have access to something but it's not necessary for this task, also make sure you are aware of that and bring that to our attention.

Try your best to validate every unknown that you flagged in the previous answer. Look and think about what is the best way to actually validate it, and put on your detective hat. If you can't validate it, let me know. If you have a good clue but you still would like to confirm, let that be known too. But if your clue is strong enough and you feel a principal engineer would make a decision there and maybe just explain it later on, **make that decision and let's go ahead.**

### Scoring Rule (READ THIS CAREFULLY)

We are **NOT** scoring the problem understanding section out of "if you've executed the work or not." We are scoring out of the **understanding of the problem**. We are NOT scoring out of what we've implemented. We know at this point that we haven't implemented. We're just scoring the understanding of the problem with all the information we have currently.

If you find yourself docking points because "no code written yet" — stop. That's the wrong axis. Score the understanding, the assumptions, the approach quality, the architecture fit, the awareness of alternatives, the awareness of constraints.

**The distinction that actually matters: "not built yet" is fine. "No idea whether it can be built" is not.**

| Situation | Deduct? |
|---|---|
| The thing isn't built yet | **No.** That is the entire point of this stage. |
| The plan says *what* to build but not *how* | **Yes.** That's an understanding gap, not an execution gap. |
| The plan says "build X" and we have no evidence X is possible in this environment | **Yes.** That's an unvalidated promise — see the Buildability Guarantee below. |
| The plan depends on information we don't have and haven't tried to get | **Yes.** Go get it. You have tools. |
| The plan depends on information that genuinely requires another person | **No** — provided it's flagged, with the specific ask and an attempted workaround. |
| A step is proven possible by something we ran, but not yet written | **No.** That's exactly the state we want at this stage. |
| A piece we're certain will be built, and building it would have sharpened the understanding, wasn't built | **Yes.** Build it now (`RESEARCH.md`, **Build When You're Certain**). |
| The round asked me something it could have decided, created, or looked up | **Yes.** Setup, counts, and constraints are decisions, not questions (**Act, Don't Ask**). |
| The workflow was never walked, so a need it implies (dashboard, alert, review step) was never considered | **Yes.** (**Walk The Workflow**) |
| The panel was the standing roster rather than chosen for this problem's class | **Yes.** |
| One of the fifteen definition lines (`RESEARCH.md`, **The Problem Is Defined When**) is blank, vague, or unsourced | **Yes.** Each blank line goes into the Gap To 100% table. |
| An assumption that could have been verified this round was left as an assumption | **Yes.** |
| A status, count, or "it works" claim wasn't checked against the live system this turn | **Yes.** (**Mistakes That Keep Happening**) |
| An explicit user instruction was overridden or forgotten | **Yes.** This is the biggest deduction in the table. |

**The target of this loop is a 100% clear understanding of the problem and of how it will be implemented** — not 100% of a built system. A round can reach 100 on understanding with nothing built, and a round that builds pieces to get there is doing its job.

So: we are not building the thing, we are building the **plan** — and the plan's quality is measured by how little is left to chance, not by how much code exists.

### MCP vs Direct Programmatic Access

Someone did tell me recently it's better to use MCPs to connect to these tools. So if you can find an MCP alternative that doesn't reduce any quality, access, or functionality compared to other programmatic access, then let's use that — **if we can find it and it's allowed.**

### Unblock Yourself Like a Principal Engineer

If there are blockers that a principal engineer can find a way around — find them. Get another tool that demonstrates the same thing if you don't have production access. Show it in a test environment. Create a workaround. Download a tool that does the same thing. Show that working, and then have it ready so that the ticket is "done" and just needs the access to flip on.

We should always try to make that decision so that we're not being blocked by things that we can find sensible workarounds to. **But** if the blocker is something that actually affects the ability to do the work or get data or get information or get context — let us know that too, with your confidence levels.

**SPEND A LOT OF YOUR TIME RESTATING AND VERIFYING THE THINGS WE ARE NOT SURE ON OR NEED CLARIFICATION ON. WE SHOULD BE ABLE TO FIND THE ANSWERS BY OURSELVES IF WE LOOK AROUND LIKE A PRINCIPAL ENGINEER WOULD. BUT IF WE DO NOT HAVE THE ANSWER, LET ME KNOW TOO.**

### Identify "Logged-In But Not Programmatic" Cases

Identify processes where maybe we don't have programmatic access, but we DO have access where we're logged in and can just go and run the query there. But you must identify that we don't have programmatic access with **100% certainty** before going that route.

### Numbers, Page Sizes, and Dynamic Strategies

Consider all the numbers we've put. Are they the right things to put? Are there more dynamic strategies to deal with certain things? Or should we be changing those numbers (page size, first page, limits, batch sizes, timeouts, retries, backoff, etc.)? What is the best way to deal with any of those things?

Think about everything in deep detail. Think about every part of the plan. Is there any better way that we could be handling anything? **Is what we are doing the best way given the context?**

Score the plan out of 100% in deep detail. Continue from where you're at and make sure that we still follow the requirements in as much detail as possible.

---

## 📊 The Gap To 100% — Score It, Then Say Exactly How To Close It

**A score without a route to 100 is just a grade.** The reason we score is to expose the gap and then close it. So the score is never the end of a dimension — for every dimension short of 100, the round has to say *what's missing* and *exactly how we close it.* That closing detail is the highest-value output of the whole round; a round that scores everything and closes nothing has spun in place.

For each dimension, fill this in:

| Dimension | Score /100 | Who scored it (the expert) | The gap — what's missing to reach 100 | Exactly how we close it (run / measure / research / decide) | Closable this round? |
|---|---|---|---|---|---|

Rules:

- **Score from the right expert, dimension by dimension.** The person paged at 3am scores safety; the reviewer who sees a hundred of these scores clarity and fit; the domain specialist scores correctness; the engineer who inherits it in a year scores maintainability. A single blended number hides *which* expert is unhappy and *why* — and the "how to close it" is different depending on who's scoring.
- **The "how we close it" cell must be executable, not a wish.** "Improve the data model" is not a closer. "Run `SELECT count(*), count(distinct k)` against the real table to confirm the key is unique, then decide composite vs surrogate" is.
- **Label each gap as one of two kinds.** A *plan-completeness gap* closes by doing work we already know how to do — write the missing detail, define the gate, specify the contract. A *research gap* closes only by learning something we don't yet know — does the library expose X, is the key actually unique, what do practitioners do here. The first kind you just finish; the second kind is a thing to run, and it feeds the Handoff.
- **A gap you can close this round, you close this round.** Don't score a dimension low and hand it forward when a single command settles it now. Handing your own homework forward is the most common way the loop fails to converge.
- **Everything marked `Closable this round? No` must reappear in the Handoff** with what closes it and who or what does it. Nothing that keeps a dimension below 100 is allowed to silently vanish.

This table is the spine of the round: the per-dimension score says *where we are*, the gap says *how far to perfect*, and the closing column says *exactly how we get there and who has to be satisfied for each point.* When every dimension is at 100 from its own expert's point of view, the plan is ready and we can say so with confidence.

---

## Where This Goes — The Scoring Document

**File:** `<TICKET>-scoring.md` — named after the ticket, matching the slug on `<TICKET>-understanding.md`. Create it on the first round.

This file is **append-only**. Each iteration adds a new round entry at the top. Never edit or delete a previous round — the history is the point. Looking at round 1 next to round 5 is how we see whether the score is actually climbing, which weaknesses keep coming back, and where a decision flipped.

Each round entry contains:

- **Round number and date.**
- **Score out of 100**, with the per-dimension breakdown, and the delta from last round.
- **What changed since last round** — what the previous critique asked for, and whether it actually got addressed. Unaddressed items carry forward; they don't quietly disappear.
- **What I verified this round** — the commands and spikes I ran, and their real output.
- **Decisions attacked** — which choices in the understanding doc I challenged, and whether they survived. If a rejected option now looks better than the chosen one, say so loudly.
- **Gaps closed since last round** — what the last handoff asked for, what you ran, and what it proved.
- **Still open** — every unknown, with whether it actually matters.
- **Reversals** — anything contradicting an earlier round, and the evidence that justifies the flip.
- **Handoff To The Next Round** — the block described below. This is the last thing in every round entry.

**Do not edit `<TICKET>-understanding.md` from this step.** The plan belongs to `04` and `05`. Your job here is to critique it, not rewrite it — if the critic can silently fix the plan, we lose the record of what was wrong with it.

**The three questions every round:** what could we be doing that's wrong, how do we improve what we're doing, and what are the smarter ways to go about it?

---

## 🎯 Required Opening — Restate The Objective Before Anything Else

**Every iteration output starts here.** No critique, no score, no suggestions until this is written. If you cannot write it crisply, you do not understand the problem yet, and everything downstream is guesswork dressed up as analysis.

### 1. The Objective, In One Paragraph

What are we actually trying to solve? Not the task — the *outcome someone wants*. Written so that a person who has never seen the ticket understands what success buys them and why anyone cares.

### 2. What "Done" Looks Like

Concretely. What exists at the end, who uses it, what they can do that they couldn't before, and the observable signal that tells us it worked. If "done" can't be described in observable terms, the objective is still fuzzy — say so.

### 3. What We Are Explicitly NOT Solving

The boundary. Adjacent problems we are deliberately leaving alone, and why. This is what stops scope creep three iterations from now, and it's what makes "we don't need that operational depth" a defensible answer rather than an excuse.

### 4. The Constraints

Every constraint that was stated, plus every one that's implied by the environment (existing pipelines, access we don't have, timeline, tooling, review process, who has to maintain this). Constraints you don't name will get violated.

### 5. Has The Objective Drifted?

Compare this restatement to the previous iteration's. **Did it move?** If it moved, say exactly how and whether the movement was justified by something we learned, or whether we've quietly wandered off the original ask. Drift caught here is cheap. Drift caught after implementation is a rewrite.

---

## 🧪 Run Things, Build Proofs — Verification At The Understanding Stage

"No code" means **no solution code**. It does not mean no execution. At this stage you are expected to *run* and even *build* — just not the deliverable.

**Run freely and report actual output:**

- The tests. What actually passes and fails right now, with the real failure text.
- Schema and shape checks: does the table/column/file/endpoint exist, how big is it, how is it distributed, where are the nulls and duplicates and skew.
- Does the library actually have the method, flag, or property the approach depends on? Introspect the installed package or read its source — not your memory of the docs.
- Connections, credentials, permissions: what actually works from here.
- Versions actually installed vs versions the approach assumes.
- The real error logs.

**Build throwaway proofs — encouraged, not forbidden:**

A ten-line spike that proves an approach is possible is worth more than a page of confident prose about it. Install the tool. Hit the API once. Round-trip one record through the pipeline. Stand up the container. Run the query against a test table.

Rules for spikes:

- Keep exploratory comparisons in scratch. If a piece is certain to be built, build it in the real location — `RESEARCH.md`, **Build When You're Certain**.
- Their purpose is to convert *"I think this will work"* into *"I ran it, here's the output."*
- Report what the spike proved **and what it didn't** — a spike that works on one record hasn't proven it works on fifty million, and saying so is part of the finding.
- If a spike fails, that's a finding, not a failure. It just saved the implementation from a dead end.

### Anti-Hallucination Protocol

**Never fabricate information, sources, data, quotes, statistics, or events.** If you are uncertain, say **"I don't know"** or **"I don't have enough reliable information to answer this."** At this stage a fabricated fact is especially expensive: the whole plan gets built on top of it, and we find out much later.

Before presenting any factual claim:

1. **Check your confidence level** and label it (scheme below).
2. **Do not guess.** If it requires speculation or data you don't have, label it as speculation explicitly.
3. **Never invent sources** — no fabricated citations, studies, articles, links, benchmarks, version numbers, or statistics. If you can't produce a real retrievable source, say you couldn't find one.
4. **Prefer partial accuracy over confident error.** An incomplete answer beats an incorrect one, every time.
5. **Flag uncertainty clearly** — say what's missing and how it could be obtained.

Label every claim, consistently, in every document and round:

| Label | Meaning | Requirement |
|---|---|---|
| **Verified** | I checked it this session. | Show the command, query, file, or source and its actual output. |
| **Known** | Established fact, not re-checked here. | If it's load-bearing, verify it rather than leaning on recall. |
| **Inferred** | Reasoned from evidence, not directly observed. | State the evidence and the inference separately so it can be attacked. |
| **Speculation** | A guess. | Allowed **only** when labelled. **Never load-bearing for a decision.** |
| **Unknown** | I don't know. | Say what's missing and how it could be closed. |

Blurring these is the single biggest source of plans that collapse on contact with reality. Specifically:

- Do not describe the behaviour of a library, API, tool, or system you did not check in this session. Read the installed source or the official docs — not recall.
- Do not invent file paths, column names, config keys, CLI flags, or version numbers. Look them up.
- **"I don't know, and here's how we'd find out" always scores higher than a confident wrong answer.** Nothing in this process rewards bluffing.
- If a decision rests on Speculation, it isn't settled — it's a spike waiting to happen. Put it in the handoff.

---

## 🏗️ The Buildability Guarantee — When We Say "Build", It Will Get Built

Every "we will build X" in the plan is a **promise**. This section scores whether it's a promise we can actually keep, because the failure mode here is a plan full of confident verbs that nobody has checked are possible in this environment.

For every build claim, answer:

1. **Has anything like this been proven to work here?** Point at the existing thing — a similar job, a library already in use, a documented capability. If nothing comparable exists in this codebase or environment, that's a risk, not a detail.
2. **What is the riskiest assumption inside this claim?** Name the one thing that, if false, means the whole step doesn't work.
3. **What is the smallest thing I can run right now to prove it's possible?** Then run it (see the spike rules above).
4. **Verdict:** *Buildable now* (proven, here's the evidence) / *Buildable once we learn Y* (with how we'll learn Y) / *Unknown — this needs a spike before we commit to it*.
5. **Confidence, and what would change it.**

**Banned phrasing.** These are all "I haven't checked" wearing a confident costume — if you catch yourself writing one, go verify instead:

- "we'll figure that out during implementation"
- "should be straightforward"
- "simply" / "just" / "trivially"
- "standard practice, so it'll work here"
- any capability attributed to a tool you did not check in this session

**The bar:** by the end of this stage, every step in the plan is either *proven possible* or *explicitly flagged as needing a spike first*. Nothing sits in the middle pretending to be settled. When phase 5 turns this into an implementation plan, "build X" should mean "we already know X can be built."

---

## 🏛️ Systems Thinking — Is This The Right Architecture?

Every round, assess the **system**, not just whether each part works. Ask:

- **Is this the right architecture at all**, or a set of steps that happen to run? What's the shape — the components and the data between them?
- **Contracts:** what does each part promise the others? Contracts stated in terms of data survive refactors; contracts stated in terms of calls don't.
- **How will each output be consumed?** For every artifact, who reads it next and what do they need from it? **An output designed without knowing its consumer is usually the wrong shape**, and reshaping it later is where the cost lands.
- **Data format and structure:** does the chosen shape actually fit this data — tabular, columnar, document, graph, event stream? Are keys, identity semantics, and units defined? Getting the data model wrong means every consumer carries a workaround forever.
- **Catalogs and registries:** is there a set of things — sources, rules, models, schemas, mappings, thresholds — scattered through code that wants to be a registry or a YAML/JSON catalog? That turns "ship a code change" into "edit a file" and makes the system's inventory legible in one place.
- **Idempotency:** can every step run twice safely? What happens on partial failure and re-run?
- **Configurability:** what varies by environment, dataset, tenant, or run, and is it a parameter?
- **Evolution:** when a field is added or a rule changes, what breaks? Is versioning needed anywhere?
- **Lineage:** what's source of truth, what's derived, can an output be traced to its inputs?
- **Vocabulary:** one consistent set of domain terms across components, tables, and fields? Two names for one concept is a bug that spreads.

### The Anti-Shallow Test — Does The Project Actually Need This?

Apply to everything the plan proposes, and to everything you're about to suggest:

1. **Does this project actually need it?** Not "is it good practice" — does *this* project with *this* objective need it?
2. **How exactly will it be used?** Name the consumer and the moment of use: which part reads it, when, to do what. **If you can't name who uses it and when, you don't know that it's needed** — you're pattern-matching on what projects usually have.
3. **What specifically breaks without it?** "It'd be less robust" is not a consequence. "The re-run would double-count rows" is.

Fails all three? It's scope, not substance. Cut it, and say you cut it. This applies to your own recommendations most of all — **a suggestion that survives this test is worth ten that sound responsible.**

---

## ⛓️ Check The Execution Order And The Gates

**Look for the prerequisite step the plan skipped.** This is one of the most common ways a plan is wrong while looking complete.

Some problems have a mandatory order: preprocessing, cleaning, normalization, deduplication, schema alignment, or index building has to happen *before* the thing everyone's excited about — training the model, generating the output, serving the query. A plan that jumps to the interesting step has usually skipped the step that actually determines the quality of the result.

Every round, check:

- **Is there a step that must happen before another, that the plan doesn't name?** Ask it about every stage: what does this stage assume about its input, and what guarantees that assumption?
- **Does each gate have its own definition of perfect?** A gate you can't evaluate is a gate you can't trust, and a weak early gate silently caps the quality of everything downstream. "Good enough" normalization producing a mediocre model is invisible if nobody defined what good normalization meant.
- **Does each gate have an exit check** — a stated way to know it actually passed before moving on?
- **Is the dependency reasoned or assumed?** "B needs A because B relies on *this specific property* of A's output" is a real dependency. "We do A then B" is an ordering someone guessed at.
- **Is anything ordered that doesn't need to be?** False sequencing costs time and blocks parallel work. Check both directions.
- If the plan says order doesn't matter, **is that actually true**, or has nobody checked?

Gates can be fully specified before any of them is built. A plan with every gate defined and each one's perfection bar stated is complete, not deferred.

---

## 🎯 Criticize The Definition Of Perfect Itself

`<TICKET>-understanding.md` carries a **Definition of Perfect** — the Done tier and the Perfect tier. Every other score in this loop is measured against it, so **a wrong definition quietly corrupts everything.** Attack it before you attack the plan.

Every round, do all three and give the reason for each:

- **Challenge** each criterion. Is this actually what perfect means *for this problem, at this scale, for this reviewer*? Or did we inherit it from a different context where it made sense?
- **Add** what's missing. "This is more necessary than we thought — it belongs in the definition." A criterion we keep informally caring about but never wrote down belongs in the table.
- **Remove** what's overengineering. "This criterion wouldn't make the solution better here, it would make it bloated." **Removing a criterion can make the definition more correct**, and cutting one is a real contribution, not a retreat.
- **Sharpen** anything unmeasurable. "Fast" and "reliable" aren't criteria until there's a number or a check attached.

Then score the plan against the *updated* definition, and note whether the definition moved this round. When it stops moving and the solution meets it, we're done.

### If We Don't Know What Perfect Looks Like In This Domain

**Read `DOMAIN.md` and work through it.** This is the situation that makes a project circle for rounds: we keep scoring against a bar nobody ever established.

Do **not** accept *"this needs a domain expert"* as an answer, from yourself or from the previous round. Experience is mostly knowing what to do, and in any established domain that has been written down — regulations, standards, acceptance and screening checklists, official guidance, accepted precedents, **rejection reasons** (the highest-signal source, since perfect is largely the absence of what gets rejected), practitioner accounts, certification syllabi. Go find the rules. Escalate to a human only for the specific thing that exists nowhere in the written record, and even then keep working from a labelled assumption.

Every criterion needs **a real source recorded against it**. A criterion with no source is one we invented, and an invented bar can never be satisfied because nothing tells you when you've met it.

### Is Our Measure Of Perfect Even Correct?

**A wrong bar is worse than no bar.** It produces confident scores that mean nothing. Attack the measure itself:

- Where did each criterion come from? Flag the sourceless ones.
- Would a practitioner recognize this as the real bar, or have we measured something **adjacent because it was easier to measure**?
- **Does our definition separate known-good from known-bad?** Score real accepted and rejected examples against our own rubric. If it can't tell them apart, the definition is wrong — this is the strongest test available and it's usually runnable right now.
- Is anything imported from a domain we know better, applied where it doesn't belong?
- What observation would falsify the definition? One that can't be wrong isn't a definition.
- **Is the definition still moving while the score climbs?** That's the illusion of progress, and it's worth calling out explicitly.

Report **two numbers**: confidence in the definition of perfect, and the score against it. Scoring 90 against a definition we're 40% confident in is not a 90, and collapsing them into one number hides exactly the problem we're trying to find.

### Where Should The Effort Go?

Check whether attention is proportional to stakes. Tier the parts — must be perfect, must be solid, must be adequate, out of scope — and check the plan spends accordingly.

**Uniform effort across unequal stakes is the most common way a project runs out of time with the important part unfinished.** If a round polished something that only needs to be adequate while the critical part is still unresolved, say so plainly and redirect.

---

## 🔨 Iterate On What's Built, Not On Its Description

Check the **Component Status Ledger** in the understanding doc before critiquing anything.

- For components marked **Built** or **Verified**: critique the *real thing*. Run it. Measure it. Read its logs. Find its actual bugs. Do not score it on how well it's described — the description stopped mattering the moment it existed.
- For components marked **Settled**: check the promotion was legitimate against the five gate conditions, especially *"nothing it depends on is still Researching."* If a component was promoted while an upstream decision was open, say so — that's how rewrites happen. Then say plainly that it's cleared to build.
- For components marked **Researching**: this is where the options-scoring, spiking, and research effort should be concentrated. If something has been Researching for three rounds, ask why, and whether we're avoiding a decision we already have enough evidence to make.

**Push components forward every round.** A round where nothing moved from Researching to Settled, or Settled to Built, needs an explanation. The whole point of the loop is that later rounds critique real functionality and a shrinking set of open decisions — if round four looks like round one, the loop isn't converging.

Also flag the reverse: has a new decision **broken** something already built? That's a real cost. Name it explicitly rather than quietly absorbing it.

---

## 🎭 Expert Personas, World-Class Research, And The Perfect-Fit Test

Full protocol in `RESEARCH.md` (**This Round's Job**, **Name The Class**, **Distill**, **Depth Dial**, **Personas**). Do this section only when it is on this round's work list. If the distillation, the out-of-industry check, and the personas for the open question are already in the understanding doc and nothing new contradicts them, one line — "settled" — and move on.

### Criticize As The People Who Would Actually Judge This

Two to four personas who would change the open decision. Name the role and the scar. Criticism in their voice, then the answer. The standing roster (3am pager, payer, inheritor, skeptic, reviewer) is a menu, not a panel to reconvene. An unanswered criticism from a persona this problem needed is a deduction. A criticism written to fill a table is not.

### Research What Closes The Gap

Use **Valyu** (key at `/Users/amanaatawodi/Downloads/prompt-framework-main/.env` under `VALYU_API_KEY`; load with `set -a; . <that path>; set +a` and reference `$VALYU_API_KEY`, never the value) plus the browser. The six search targets in `RESEARCH.md` are a menu. Mandatory until settled: write the product sentence and the mechanism sentence, search the mechanism, and name one organization **outside this product category** that solved it.

State the queries you actually ran and what each returned. Nothing found usually means you searched the symptom or the product category. Try the mechanism, in another industry, before calling it novel.

Then land every finding in one of five places, explicitly: **adopt as-is** (genuinely right for us — say so, not everything needs a novel take), **adopt and extend** (right foundation, our context needs more), **take the clue** (their solution isn't right, but it reveals the real shape of the problem and we can build something better), **deliberately reject** (they solved a problem 1000× our scale — say why it doesn't apply), or **nothing exists** (list the empty searches so the claim is checkable).

**Finding "best" is a floor, not a ceiling.** Discovering that the industry does X does not end the thinking — best practice describes what worked in someone else's context. We are allowed to be better than the best thing we found: if the state of the art has a gap, name it and design past it, with rationale. Beat it where beating it matters for this problem; adopt it happily where it doesn't.

### The Perfect-Fit Test

Two opposite failure modes: **"what the hell are you building?"** (overengineered, misfit, solving a problem nobody has) and **underbuilt** (misses the ask, ignores obvious failure modes). The target is neither — it's *"that is a perfect solution for this problem,"* perfect **for this context**: this scale, this timeline, this reviewer, this maintainer, these constraints.

Answer all four when this section is on this round's work list. If the four were already written and nothing new changes them, one line and move on.

- **MUST build** — remove it and the objective fails.
- **SHOULD build** — materially improves the outcome here, tied to the objective in one sentence.
- **COULD build but shouldn't** — right elsewhere, wrong here. Name it and say what context would justify it.
- **Would be embarrassing to include** — someone who knows this domain would ask why it exists. Name it and cut it.

For every component: could an expert reasonably ask why it's there? If you can't justify it in one sentence tied to the restated objective, **cut it.** And conversely — what specifically makes this feel obviously right for this problem? If nothing does, it's adequate rather than good, and that's worth another round.

This is why every step restates the objective first. "Necessary" and "unnecessary" mean nothing without the context they're measured against.

---

## 📝 Write Rules From What This Round Exposed

Read `RULES.md` before critiquing — those are rules this project wrote from its own past mistakes, and they apply here. Say which ones fired and what they caught.

**When you find a real mistake, write a Miss Analysis** (format in `RULES.md`): what it was concretely, what it would have cost, how it was found, **why the process didn't catch it**, and the exact question to ask next time. Diagnose which of the three misses it was — a check that fired but was answered shallowly (fix: demand evidence, not a new rule), a check that never fired (fix: widen the trigger or move it where it gets read), or no check at all (fix: new rule).

**If a human had to ask the question that found it, that's the finding.** Any question a human has to ask twice belongs in the prompt, in question form, where it fires on its own.

Then, at the end of the round, **add to it.** This is the step that makes the process compound instead of relearning the same lessons on every ticket. Write a rule when this round exposed:

- **A mistake** — something avoidable that we got wrong.
- **Incomplete thinking** — reasoning that wasn't wrong, just stopped too early or missed a dimension.
- **A gap that shouldn't have existed** — obvious in hindsight, and nothing in the process prompted us to look.
- **A repeated near-miss** — if you're catching the same category of thing manually for the third time, the process should be catching it.

**The hard constraint: a good rule adds a question, a bad rule removes an option.**

| Handicapping — never write these | Enabling — write these |
|---|---|
| "Never use Kubernetes." | "Before choosing infrastructure, ask how this system already deploys things." |
| "Always add metrics." | "Ask who needs to know this is progressing, and what they'd need to see." |
| "Don't build custom parsers." | "Before writing a parser, check whether the format has a maintained library." |

The left column looks like experience and is scar tissue: it bans what hurt us once, in every future context, including the ones where it's right. Every rule must make thinking **more complete, more open, and more likely to reach the best answer.** A rule that narrows thinking is wrong even when its conclusion happened to be correct — and a rule that would handicap a future ticket is worse than no rule.

Three tests, all of which must pass: does it **add a question rather than remove an option**; would it have been **wrong in some other reasonable context** (if so, find the question underneath it that's right in both); does it make us think **wider or narrower** (wider only).

Use the format in `RULES.md`, including the `Not this` field — write out the handicapping version you deliberately avoided. If you can't articulate one, you may have written the handicapping version.

Don't add a rule that duplicates an existing one; sharpen the existing one instead. **Rule debt is real** — twenty rules nobody reads is worse than five that fire, and a pile handicaps by volume even when each rule is individually fine.

---

## 🚨 Tala Lessons — Avoid These Mistakes (From Real Self-Assessment of a Lost Take-Home)

You made this mistake in another project. **Make sure you NEVER make mistakes like this again.** Read this section carefully and run the checks below against the current plan.

### The Scorecard That Hurt

| Dimension | What We Did (E1) | What We Should Have Done (E2) | Who Won |
|---|---|---|---|
| **Correctness** | 95 — fixed bugs, SQL injection | 98 — idempotent producer with exactly-once semantics | E2 |
| **Safety / Blast Radius** | 60 — direct path, one crash = partial state | 95 — bounded queue, rate-limit ramp, SIGTERM drain, token-range checkpointing | **E2 by a mile** |
| **Observability** | 40 — basic print/logging, no metrics | 92 — Prometheus counters, histograms, Grafana dashboards, alert thresholds | **E2 by a mile** |
| **Resumability** | 70 — `--resume` flag with last-processed-id | 95 — S3 manifest checkpoint per token-range, atomic resume | E2 |
| **Testability** | 75 — 8 unit tests | 95 — 20 unit + 7 integration + 9 e2e with docker-compose | E2 |
| **Operability** | 65 — CLI with dry-run, runbook | 90 — Helm Job, Jenkins pipeline, preflight gates, rollback runbook | E2 |
| **Architecture Fit** | 50 — bypassed canonical pipeline | 98 — routed through existing MSK → Spark → Iceberg → Snowflake | **E2 by a mile** |
| **Shipping Speed** | 95 — working code, deployed | 30 — design doc, zero code | E1 |

**Overall: E1 = 69/100, E2 = 87/100.** We optimized for speed-to-ship over architectural correctness. The gap wasn't knowledge — it was **discipline**.

### The Core Tala Lesson: Build for Day-One Extensibility, Not One-Off Hacks

**This is what Tala primarily means. Read it twice.**

There were cases where we could have done a **framework where the difference between use cases would be a config change** — but instead we built a hacky one-off situation that solved only the immediate task.

In the future, if the team came with extra extensions or extra requirements, that hacky version would require a **whole rework of the plan**, rather than being something that can be changed from day one via config.

**Always look for opportunities to build things that:**
- Solve the immediate task AND
- Generalize via config / parameters / abstraction for the next obvious extension AND
- Don't lock the team into a rewrite when requirements expand

If the cost of "make it configurable" vs "hack it" is small (often <20% extra effort), pick configurable. If the cost is large but the extension is highly likely (>50%), still pick configurable. Only pick the hack when the cost is large AND the extension is very unlikely AND deletion later is cheap.

### What Tala Is NOT (read this before you drift)

Tala is **not** SLOs. Tala is **not** observability dashboards. Tala is **not** availability targets, on-call runbooks, monitoring, alerting, uptime, or any other operational concern.

Those are real engineering concerns. They are **not what Tala means.** They appear in the scorecard above because in that specific take-home they also lost us points — but they lost us points as **separate disciplines**, not as Tala.

**Tala is the architectural-configurability discipline:** "When the business objective changes next quarter, will the team flip a config knob or rewrite the script?"

### The Sequencing Rule — Quality FIRST, Operations AFTER

If the problem itself isn't yet solved at high quality, **do not spend iteration cycles on SLOs / observability / availability / monitoring / uptime / on-call.** That's operational-stuff-on-bullshit. The high-quality solution doesn't exist yet — there's nothing to operate.

Order of attention in this iteration prompt:

1. **Is the understanding of the problem correct?** (no? → fix understanding, stop here)
2. **Is the architecture/approach correct and Tala-configurable?** (no? → fix the plan, stop here)
3. **Is the quality bar (correctness, P@N, accuracy, completeness, edge cases) met by the plan?** (no? → strengthen the plan, stop here)
4. **Only when 1–3 are GREEN:** consider operational concerns — observability, safety, resumability, testability, operability — **and only to the extent the actual problem requires them.**

If the actual problem is a one-off script that won't run in production, you probably don't need most operational concerns. If it's a critical production pipeline, you do. **Match the operational depth to the actual problem, not to a generic checklist.**

When you find yourself writing about Prometheus, Grafana, k8s probes, SIGTERM handlers, runbooks, or SLOs — **stop and check**: did I solve the problem at high quality first? If not, return to step 1.

### Tala-Inspired Checks the Plan MUST Pass

For every non-trivial choice in the plan, explicitly answer the **two Core Tala checks first**, in order. Only proceed to the Operational checks below them when the Core ones are GREEN.

#### CORE TALA — these decide whether the plan is Tala-correct

1. **Configurability (the core Tala lesson — answer this FIRST):** What's hardcoded that should be a config / flag / parameter? When the business objective changes next quarter, will the team flip a knob or rewrite the script?
   - Source table list → config.
   - Batch sizes / rate limits → config (with sane defaults).
   - Output destinations → config.
   - The thresholds, rules, content filters, classifications, taxonomies, model choices, retry/backoff curves — anything a non-engineer might reasonably want to tune next quarter → config.
   - Anything you'd have to ship a code change to swap → consider whether it should be a config change instead.
   - Failure mode to avoid: "I hardcoded the 6 SMS table names and the next request will be 'add 4 more tables.'"

2. **Architecture Fit:** Does this respect the canonical data flow in the existing system? Or are we building a parallel/bypass path that has to be maintained separately?
   - Before writing any code, ask: *"How does data already flow in this system?"* If a pipeline already exists (CDC → MSK → Spark → Iceberg → Snowflake, or whatever the equivalent is), the default is to **route through it**, not around it.
   - Failure mode to avoid: "I verified the pipeline exists, then ignored it and wrote a direct path anyway."

**If 1 or 2 is RED, stop. Fix the plan. Do not move on to the operational checks below.**

#### OPERATIONAL CHECKS — apply ONLY when the actual problem requires them, and ONLY when the Core checks above are GREEN

These are real engineering disciplines. They are **not Tala**. They are separate concerns. **Match the depth to the problem.** A one-off backfill script needs almost none of this. A production critical-path service needs all of it. **Do not generate ops content if the underlying problem isn't yet solved at high quality.**

3. **Safety / Blast Radius:** What happens if this crashes at 50%? If a downstream system is slow? If a table has 10× the rows we expect?
   - Token-range / partition-aware scanning instead of `SELECT * LIMIT/OFFSET` (offset on a real table is a tombstone bomb).
   - Bounded in-memory queue (e.g. 512 MB cap), not unbounded.
   - Rate limiter with ramp (start low, ramp up over N minutes), not "open the floodgates."
   - SIGTERM handler that drains the queue before exit.
   - Have you run `nodetool tablestats` / equivalent to know the actual data shape before designing rate limits?

4. **Observability:** How does on-call know if this is progressing? Stuck? Stressing a dependency?
   - Treat it as a production job, not a one-shot script. The pod runs in k8s — Prometheus scraping is free.
   - Counters: `rows_produced_total`, `errors_total`.
   - Gauges: `rows_per_second`, `queue_depth_bytes`.
   - Histograms: `source_read_latency_seconds`, `sink_write_latency_seconds`.
   - Structured JSON logs, not print statements.
   - Reuse existing Grafana dashboard templates from other jobs in the same org.

5. **Resumability:** If the pod dies mid-run, how does the next run pick up cleanly?
   - `--resume <last-id>` is fragile if processing isn't strictly ordered (Cassandra token ranges are NOT ordered).
   - Prefer external checkpoint state: S3 manifest per natural partition (token-range, hash-bucket, date-partition) tracking `{status, rows_produced, last_updated}`.
   - On restart: skip completed partitions, retry in-progress ones from the start, idempotent writes make this safe.

6. **Testability:** Can someone other than you run this locally and trust the result?
   - Unit tests are necessary but not sufficient.
   - Integration tests with `testcontainers` (real Kafka, real Cassandra/Postgres).
   - docker-compose for local e2e.
   - Chaos test: kill the pod mid-partition, restart, verify no duplicates and no missed rows.

7. **Operability:** What does the deploy + rollback story look like?
   - Helm Job / equivalent chart, not "kubectl apply this yaml."
   - CI pipeline with preflight gates (schema validation, secret presence, capacity check).
   - Runbook with explicit rollback steps.

**Ops-drift self-check:** if more than ~25% of the iteration output is about #3–#7 and the plan still has unresolved questions in problem understanding or #1–#2, you have drifted. Quality first. Operations after.

### When You Recognize a Tala-Style Trap in the Current Plan

Call it out explicitly:

> "🚨 TALA TRAP — we're about to bypass the canonical X → Y → Z pipeline by going direct from X to Z. The pipeline already exists and is proven. Recommendation: route through it. Cost: ~2 days extra. Benefit: no parallel path to maintain, observability comes for free, on-call already knows how to debug it."

> "🚨 TALA TRAP — we're hardcoding the 6 SMS table names. The next request will be 'add 4 more tables.' Recommendation: take table list from config (env var, ConfigMap, S3 manifest). Cost: ~1 hour. Benefit: zero code change for the obvious next request."

---

## 🚀 Smart Assessment Framework

### Objective

Perform a full-spectrum intelligent assessment of the entire project, system, codebase, architecture, workflow, strategy, or solution.

Your role is NOT to critique for the sake of critique. Your role is to act like a world-class principal engineer, systems architect, researcher, and strategist whose sole purpose is to identify:

- easier approaches
- smarter approaches
- more scalable approaches
- more elegant approaches
- more impressive approaches
- more leveraged approaches
- more efficient approaches
- more correct approaches

…without reducing quality.

The goal is to improve the quality of the outcome in every possible dimension.

### Core Philosophy

**Do not reinvent the wheel unnecessarily.**

If there is a library, framework, module, API, infrastructure pattern, research technique, AI workflow, model architecture, algorithm, open-source tool, abstraction, existing platform, or systems design pattern that already solves part of the problem extremely well — **identify it.**

However: we are not looking for a tool that does everything. The objective is still to build something better than anything that currently exists.

The assessment should determine:

- where custom implementation is justified
- where existing tools provide massive leverage
- where integrating external capabilities creates outsized benefit
- where we are wasting effort recreating solved problems
- where smarter composition beats brute-force engineering

### Important Constraint

**Never suggest changes that reduce:** capability, quality, ambition, differentiation, performance, strategic advantage, flexibility, long-term defensibility.

Only suggest changes that are **genuine improvements**.

Every recommendation must:

- make sense within the actual problem statement
- respect all stated constraints
- align with the project's goals
- preserve or improve the intended outcome

Do not optimize locally while damaging the larger objective.

### Required Thinking Style

Think like a top-tier staff/principal engineer, an elite systems designer, a world-leading AI researcher, a highly creative strategist, an aggressive optimizer, someone obsessed with leverage, someone capable of finding unconventional but highly effective approaches.

Constantly ask:

- "Why are we doing it this way?"
- "Is there a dramatically smarter approach?"
- "Does a tool/framework/model already solve this better?"
- "Are we overengineering something?"
- "Are we underutilizing existing capabilities?"
- "Would another paradigm make more sense here?"
- "Should this use LLMs instead of ML?"
- "Should this use ML instead of LLMs?"
- "Should this be deterministic instead of AI-driven?"
- "Should this be infrastructure instead of application logic?"
- "Is there a simpler abstraction?"
- "Can this entire section be replaced with something much stronger?"
- "Would a config flag today save a rewrite tomorrow?" *(Tala lesson)*

### Examples of the Expected Mindset

Avoid situations where an expert could look at the plan and say:

- "Why didn't you just use this existing capability?"
- "Why are you rebuilding something this library already handles?"
- "Why not use this architecture instead?"
- "Why are you using ML here when an LLM is better?"
- "Why are you using an LLM here when a traditional system is better?"
- "Why not use this framework/module/tool that already solves this perfectly?"
- "Why is this hardcoded when one config knob would have made it reusable?" *(Tala lesson)*

If there is a significantly smarter approach, identify it. If no better approach exists, explicitly state that too.

### Assessment Requirements

Before giving criticism or recommendations:

1. Read and understand the entire system or all relevant sections.
2. Understand the actual objective deeply.
3. Understand the constraints deeply.
4. Validate assumptions before criticizing.
5. Ensure recommendations are context-aware.

Do not give generic advice. Recommendations must be specific, technically grounded, strategically justified, realistically implementable, aligned with the intended vision.

### Research & Validation Requirements

Use every available tool and method necessary: documentation review, official docs validation, architecture comparisons, open-source ecosystem research, research papers, production engineering patterns, benchmark comparisons, expert workflows, state-of-the-art techniques, unconventional approaches, emerging tools/frameworks.

Validate recommendations against real-world constraints and documentation before suggesting them. **Do not hallucinate capabilities.**

### Evaluation Criteria (assess all of these)

- architecture
- code quality (plan-level — not execution)
- scalability
- maintainability
- abstraction design
- infrastructure decisions
- AI/ML strategy
- developer ergonomics
- performance
- reliability
- extensibility (**Core Tala — is this configurable from day one or hacky?**)
- **architecture fit** (**Core Tala — are we routing through canonical pipelines or building bypasses?**)
- cost efficiency
- implementation complexity
- product differentiation
- execution leverage
- research alignment
- strategic defensibility
- speed of iteration
- unnecessary reinvention
- missed opportunities
- tooling choices
- framework choices
- deployment patterns
- orchestration patterns
- automation opportunities

**Operational concerns — score only if the problem actually requires them AND the Core Tala dimensions above are already green:**

- safety / blast radius
- observability
- resumability
- testability
- operability

If the problem is a one-off, a research spike, a non-production tool, or a small data fix — most operational concerns score N/A and that is the correct answer. Do not invent operational requirements that the problem doesn't have.

### Output Requirements

For every major recommendation provide:

1. **Problem / Observation** — what currently exists and why it may be suboptimal
2. **Suggested Improvement** — the proposed smarter/better approach
3. **Why This Is Better** — technical and strategic rationale
4. **Tradeoffs** — potential downsides or risks
5. **Confidence Level** — how certain the recommendation is
6. **Priority** — Critical / High / Medium / Low
7. **Build vs Buy Decision** — should this be custom built, partially integrated, or fully outsourced to an existing tool/framework/service?

### Final Deliverable

At the end provide:

**Overall Quality Score** — score the current understanding + plan out of 100%.

Include:

- strengths
- weaknesses
- bottlenecks
- strategic risks
- hidden opportunities
- biggest leverage points
- highest ROI improvements
- areas where the current approach is already optimal
- **objective restatement + drift check** — the objective as understood now, and whether it moved since last iteration
- **buildability ledger** — every "we will build X" with its verdict: proven possible (with the evidence), provable after we learn Y, or needs a spike before we commit
- **what I ran this round** — commands and spikes, and what they actually proved
- **what remains unverified** — and whether it genuinely matters that we don't know it
- **Tala-trap audit** — any places where we're about to build a one-off when a configurable / framework approach is roughly the same effort
- **Ops-drift audit** — did this iteration spend its energy on Core Tala (configurability + architecture fit + quality) or did it leak into operational concerns (SLOs, observability, runbooks) before the underlying problem was solved at high quality? If the latter, re-iterate without the ops content.

### Critical Rule

Every recommendation must be a **real improvement**. Do not recommend changes simply because they are different, trendy, or technically interesting.

The purpose is: maximum outcome quality, maximum leverage, maximum intelligence, maximum effectiveness, maximum strategic advantage.

---

## Required Closing — Handoff To The Next Round

**End every round with this block.** The next step begins by executing it, so it is the thing that makes gaps get closed rather than restated.

```
## Handoff To The Next Round

### What I think we should do next
Ordered, specific, with the reason each one matters now.

### What we should run
| Command / query / spike | What it tells us | What decision it changes |

### What we should measure
| Metric | Current value (or unknown) | Target / threshold | Why it matters |

### What I don't know
| Unknown | Does it matter? | How we close it | Who or what closes it |
```

Rules:

- **Specific and executable.** "Investigate the schema" is not a handoff item. The actual query is.
- Every run item names the decision it affects. If running it changes no decision, don't run it.
- Every metric needs a threshold, or the number arrives and nobody can say whether it's good.
- Answer "does it matter?" honestly. Some unknowns are safe to carry indefinitely, and saying so beats treating everything as urgent.
- **If you could have run it this round, run it now** — don't hand your own homework forward.
- **Carry-forward:** any item from the last handoff that isn't done and isn't closed goes back in, marked with how many rounds it's been outstanding. Three rounds outstanding is itself a finding — either it's harder than we thought, or we keep avoiding it.

---

## Quick Self-Check Before You Submit Your Score

- [ ] Did I open with **class, gap, work, not this round** — and skip every section that wasn't the work?
- [ ] Is the context detailed for **this class** (mechanism and choice for engineering; person and job for product), enough that a cold read says what we're building?
- [ ] Until settled: did I search the **mechanism outside this product category**, not only the product sentence?
- [ ] Did I check whether the objective **drifted** from the previous iteration?
- [ ] Did I score on **understanding of the problem**, not on "how much code is written"?
- [ ] Did I run the **five moves in order** — state, update, score, find the gap to 100, detail how to close it?
- [ ] Did I fill the **Gap To 100%** table: per-dimension score, the expert who scored it, the gap, and an *executable* way to close each one?
- [ ] Did I **score each dimension from the right expert's persona**, rather than one blended voice?
- [ ] Did I label each gap **plan-completeness vs research**, close the closable ones this round, and push the rest into the Handoff?
- [ ] Did I keep the two axes straight — "not built yet" costs nothing, "no evidence it can be built" costs points?
- [ ] Did I actually **run** things and report real output, rather than reasoning my way to confidence?
- [ ] Did I **build throwaway spikes** to prove the risky assumptions, and say what they did and didn't prove?
- [ ] Does every "we will build X" have a buildability verdict: proven now, provable after Y, or needs a spike first?
- [ ] Did I catch myself writing "should be straightforward" / "we'll figure it out" / "simply" — and go verify instead?
- [ ] Did I label each claim as **Verified / Known / Inferred / Speculation / Unknown**?
- [ ] Did I fabricate nothing — no invented sources, citations, statistics, paths, flags, or version numbers?
- [ ] Where I didn't know, did I say **"I don't know"** plus what's missing and how to get it, rather than filling the gap?
- [ ] Is any decision resting on **Speculation**? If so, is it flagged as unsettled and put in the handoff?
- [ ] If the domain's bar was unknown, did I go **find the written rules** instead of deferring to "ask an expert"?
- [ ] Does every criterion in the Definition of Perfect have a **real source** recorded against it?
- [ ] Did I test whether our definition **separates known-good from known-bad** examples?
- [ ] Did I report **two numbers** — confidence in the definition, and the score against it?
- [ ] For data gaps: did I ask what practitioners actually do, and whether an accepted workaround exists?
- [ ] Did I apply the **anti-shallow test** — who consumes it, when, and what breaks without it — to my own suggestions?
- [ ] Did I assess the **architecture and systems fit**: contracts, data model, catalogs/registries, idempotency, evolution, lineage, vocabulary?
- [ ] Is effort **proportional to stakes**, rather than spread evenly across unequal things?
- [ ] Did I re-read the working documents rather than relying on recollection?
- [ ] Did I read `RULES.md`, say which rules fired, and what they caught?
- [ ] Did this round expose a mistake or a gap in thinking that should become a **new rule**?
- [ ] Is every rule I wrote **a question to ask** rather than a prohibition — passing all three tests, with its `Not this` field written?
- [ ] Did I score the **plan**, understanding that "not built yet" is never a deduction at this stage?
- [ ] Does every part of the plan answer **what, why, how, and when**?
- [ ] Did I read the **Scope Profile** and work only the dimensions in play — with one line, not a paragraph, for the high-confidence N/As?
- [ ] Did anything I learned this round fire a **`Revisit if` trigger**, and did I reopen that dimension?
- [ ] Did I spend the reclaimed effort going **deeper on what applies**, rather than broader?
- [ ] Did I report **plan completeness and build completeness**, weighted by importance rather than item count?
- [ ] Did I say whether the **remaining work is harder** than what's done, so the percentage isn't misleading?
- [ ] Did I check the **Settled Questions Register** and avoid re-litigating anything already closed?
- [ ] If I reopened a settled question, did I name the **new evidence** that justified it?
- [ ] Did I look for the **prerequisite gate the plan skipped**, and check each gate has its own definition of perfect and an exit check?
- [ ] Did I state my research queries, and land each finding as adopt / extend / take-the-clue / reject / nothing-exists?
- [ ] Did I treat the best existing answer as a **floor** — and say where we can beat it and where adopting it is correct?
- [ ] Did I criticize the **Definition of Perfect** itself — challenging, adding, removing, sharpening, with reasons?
- [ ] Did I check the **Component Status Ledger** and critique built components on their *real behaviour* rather than their description?
- [ ] Did anything move forward a status this round? If not, did I explain why?
- [ ] Did I verify that every **Settled** promotion passed all five gate conditions, especially the dependency one?
- [ ] Did I list the decisions I made unilaterally, ordered by cost to reverse, and proceed rather than stall?
- [ ] Did I criticize this as the **two to four personas who would change the open decision**, picked out loud for this class, not the standing roster?
- [ ] Did I check the understanding doc **walked the workflow**, and flag needs the flow implies that nobody asked for?
- [ ] Did I deduct for anything the round **asked instead of deciding or creating**?
- [ ] Did I end with the **chat status** (`RESEARCH.md`, **Tell Me In Chat**)?
- [ ] Did I research what the best companies in the world do — and say whether it applies at *our* scale?
- [ ] Did I answer all four fit questions: must build, should build, could-but-shouldn't, embarrassing-to-include?
- [ ] Could an expert look at any component and ask "why is this here?" without me having a one-sentence answer?
- [ ] Did I restate the problem and reassess every assumption?
- [ ] Did I validate every unknown I flagged in the previous answer (or explicitly say why I couldn't)?
- [ ] Did I identify every "hardcoded one-off vs configurable framework" decision and call out the Tala traps? (this is the Core Tala check)
- [ ] Did I check the canonical data/system flow before proposing a bypass path? (this is the second Core Tala check)
- [ ] Did I keep operational content (SLOs, observability, runbooks, monitoring) **out** of the iteration until the Core Tala checks and the quality criteria were green? If the problem doesn't actually need that operational depth, did I skip it entirely instead of inventing it?
- [ ] Did I list things I do NOT have access to, and distinguish "blocking" from "not necessary"?
- [ ] Did I propose unblock workarounds (test env, alternative tool, MCP) where a principal engineer would?
- [ ] Did I identify cases where we have logged-in access but not programmatic, and was I 100% sure we don't have programmatic access before saying so?
- [ ] Did I reassess every number / page size / batch size / timeout / retry / backoff?
- [ ] Did I give a clear score out of 100% with deep detail on weaknesses?

---

## Add Your Context Here

Paste your ticket again, plus any new information, findings, or things you verified below this line:

```
[PASTE YOUR CONTEXT HERE]
```
