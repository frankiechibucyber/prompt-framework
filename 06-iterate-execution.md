# Iterate Execution (No Code)

Use this prompt to criticize and score the **implementation plan**. Keep running this until the plan is airtight.

This is iteration, not implementation. You are **NOT writing code** — but unlike `03`, you **ARE** expected to *run* things: queries, commands, tests, log greps, environment checks. Anything that turns an assumption into a fact.

**What we are scoring:** the implementation plan — its completeness against every stated requirement, the correctness of its logic, the strength of its verification story, and whether it will actually work on the machine of whoever reviews it. We are NOT scoring how much has been built.

**How this differs from `03-iterate-plan.md`:** `03` scores *understanding of the problem*. `06` scores *the plan for executing it*. By the time you are here, understanding should already be 90+. If iterating here reveals the understanding was wrong, stop and go back to `03` — do not patch an execution plan that sits on a broken premise.

---

## Read This First — What We Are Actually Doing Here

**The objective of this process is to produce the best possible plan for solving this problem.** The deliverable at this stage is a plan we have high confidence in, not a finished system.

So: **the absence of a built thing is never a deduction.** A plan step that specifies the solution clearly, with evidence behind it, is exactly what success looks like here. The point is that when we say "build," there is already high confidence the result will be good.

Score the plan on how completely and defensibly it specifies the solution:

- **What** — precisely what gets built, in what shape.
- **Why** — the rationale, the alternatives, why this one won.
- **How** — the mechanism, in enough detail to code from.
- **When** — the execution order, what must precede what, which gates must pass first.

All four, for every part of the problem. A plan missing "how" or "when" is incomplete no matter how much code exists.

### Do Not Re-Litigate Settled Questions

**You will be given this same prompt many times.** Same instruction, new frontier each round — not an instruction to start over.

The failure mode: re-asking what previous rounds already answered. If an earlier round concluded we don't need Prometheus, or Kubernetes, or a queue, this round does **not** reopen it. Re-deriving a settled answer looks like diligence but is the loop failing to converge — it spends the round and yields nothing new. This is especially tempting with the operational checklist below; if the ops depth was already settled as N/A for this problem, it stays settled.

Read the **Settled Questions Register** in `<TICKET>-understanding.md` and the previous rounds in `<TICKET>-scoring.md` before critiquing. Everything there is closed.

**A settled question reopens only on new evidence** — something we ran, measured, or researched that contradicts the original reasoning. Flag it as a reversal and state the evidence. "I reconsidered" is not evidence.

### Use Only The Parts Of This Prompt That Apply

**This prompt is deliberately broad and most of it will not apply to your problem.** Read the **Scope Profile** in `<TICKET>-understanding.md` and work only the dimensions in play.

If the profile marks observability N/A with high confidence because this is a one-off script, **do not evaluate observability** — not even to re-conclude we don't need it. One line, "N/A per scope profile," and move on. This matters most for the operational checklist further down: safety, observability, resumability, testability, operability. **If those were settled as N/A for this problem, they stay settled**, and re-deriving them is how a round produces nothing but restated conclusions.

Same for Kubernetes on an analytics job, a queue on a synchronous tool, a registry on a two-source pipeline. **Know which parts of this prompt to use**, then spend the reclaimed effort going deeper on what does apply.

**But stay reopenable.** Every N/A carries a `Revisit if` trigger. If something you learned or measured this round fires one — it's becoming a scheduled job, the data is 100× bigger than assumed, a new requirement landed — put that dimension back in scope and say why. Changed perception is exactly when reopening is right. Flag it too if you suspect an N/A is wrong even without a formal trigger.

### This Round Closes A Gap — Don't Perform The Prompt

The headings below are a menu. Walking one because it is written is the loop failing.

Open the round with the four lines from `RESEARCH.md` (**This Round's Job**): **class**, **gap**, **work**, **not this round**. Then only do the work.

- If the understanding doc still can't be read cold as "that's what we're building" for this class — mechanism and constraints for engineering, person and job for product — that is the gap. Don't score past it.
- If the mechanism was never searched outside this product category, that search is the gap. Book search is retrieval; the evidence may be eBay, a catalog, a library, not another book app.
- **Depth dial** — Stop, Decide, or Go deep. Stop when more design would be over-engineering. Decide when two options are close, and present both. Go deep, including a novel idea, only when the state of the art has a gap this context hits. The smart-assessment block further down fires on Go deep and on the steps that carry the weight, not as a quota to invent.
- Personas: two to four who would change the open decision. Not the standing roster.

Each round criticizes **from the latest state** into what is still unknown. A paragraph that restates a settled finding is not a round.

---

## Step 0 — Close The Last Round's Gaps First

**Do this before you critique or score anything.**

Find the most recent **Handoff To The Next Round** block (in `<TICKET>-scoring.md` or `<TICKET>-understanding.md`, whichever was written last). If one exists, work through it before producing anything new:

1. **Run everything** under "What we should run." Report the actual command and its real output — not a summary.
2. **Measure everything** under "What we should measure." Report the numbers against their thresholds.
3. **Close every unknown you can.** Query it, spike it, read the logs, read the source. Escalate to a person only when you can justify why nothing else could have answered it.
4. **Report what you skipped and why.** Skipped-with-a-reason is fine. Silently dropped is not.

Open your output with a short section: *"Gaps closed since last round"* — what you ran, what it proved, what's still open. Then score the plan with that evidence in hand.

At this stage there is no excuse for an unrun handoff item. This is the phase where running things is the whole point.

---

## The Prompt

ITERATE PLAN (NO CODE)

Iterate this plan. Please keep in mind that we're still not writing any code at this point. We are scoring this plan out of 100%.

This should be an iteration that is based on real things. So we're going into the data, we're reading the plans, we're reading the suggestions by questioning the things and then being decisive about certain things, but reanalyzing certain things, by looking at really smart features that are out there, searching, using our browsing feature to search for the smartest possible strategies and see if we're picking the smartest possible strategies given this assessment. So go through this and refer back to the problem statement to have context, read all the files that you need to read to keep the context that is required and then give me the best possible plan, scoring out of 100%. No code, just a plan.

We need a way to verify everything, to understand logic, to find bugs, if any, that may be staying away from the objective. We need a way to connect back to the objective each time to remain caught. To regain and retain context, need a way to verify certain things to make sure that we're not assuming, we're not hallucinating, we're confirming with logic and data that this is what it is, and then explaining that logic track in a way where the explanation allows it to be contradicted later in the future if we do find something that's to the contrary.

We need to look at the actual error logs. We need to make sure that we have good standards of logging so that if there's ever an issue, we actually do have more data to lean on. We need to make sure that we are reassessing certain things to make sure that we're not stuck in a contradiction.

With detailed suggestions for improvement, with very, very detailed suggestions for improvement, and rationale.

### 🚀 Smart Assessment

This block fires when the depth dial is **Go deep**, or on a step that carries the weight of the plan. It does not fire as a search for cleverness on a problem whose answer is the simple thing people already do.

Now spend the time looking for an easier, smarter way to do the thing we are actually doing, if one exists (for example someone was like do you know ftools? And then they were asking about properties of a module that we ended up recreating when the module has that property). I don't want any "why didn't you just do the smarter thing." It is also possible there is no improvement — say that, and what you checked.

Still review the question again and make sure to at all improvements are inline with what they're asking from us and the constraints they've laid out.

Make sure we are only improvement the quality of our answer.

Score this out of 100%.

Use all tools available to you to find this, use your browser, search from an expert point of view, validate from the docs to make sure what you're suggesting makes sense.

Assess the entire code base without reducing the quality only improving the quality.

If there's a plan to be able to make these things iteratable, configurable, sorry, I think that's the best way to go. 'Cause that makes it dynamic in a way. We're going out of since we've implemented now and we have context of that, we're going out into planning again. Let's plan what we want to do to fix these things. It's fine to build more than what we could think of if we can actually validate that it is necessary and important.

Give me the new and improved plan for implementation, please without writing code, but you can validate things, you can run certain commands that should actually help with these different processes. Look for the smartest plan as possible. For the verifications that you can actually run certain things on now, try to implement that try to verify. Don't implement verify like actually run the code so that we actually have information that we can make our scoring based on. So run certain codes that you can run right now in this iteration process.

Be decisive with being a principal data engineer at this company guild, say what you don't know and what you know and where you should make a decision with rationale and always consider both arguments.

Think about what you don't know (and consider if it even matters that you don't know that or if it does not matter).

Make sure you map it back to what was initially asked so that every request is properly handled.

Its built score everything with functionality and all how do we map to every requirement. How do we make sure that it works on whoever's laptop that is reviewing these things?

---

## Where This Goes — The Scoring Document

**File:** `<TICKET>-scoring.md` — the same scoring log `03` has been appending to for this ticket. Keep using it; don't start a second one for the execution phase.

This file is **append-only**. Add a new round entry at the top each iteration and never edit or delete previous rounds. The history across both phases is what shows whether we're converging.

Each round entry contains:

- **Round number, date, and phase** (mark these as execution-plan rounds so they're distinguishable from the understanding rounds).
- **Score out of 100**, per-dimension breakdown, and the delta from last round.
- **What changed since last round** — what the previous critique asked for and whether it actually got addressed. Unaddressed items carry forward.
- **What I ran this round** — commands, queries, tests, log greps, with their real output.
- **Requirement traceability status** — how many requirements are covered, partial, or missing.
- **Gaps closed since last round** — what the last handoff asked for, what you ran, and what it proved.
- **Still open** — every unverified assumption, with whether it actually matters.
- **Reversals** — anything contradicting an earlier round, and the evidence justifying the flip.
- **Handoff To The Next Round** — the block described at the end of this file. This is the last thing in every round entry.

**Do not edit `<TICKET>-understanding.md` from this step.** The plan belongs to `04` and `05`. Critique it here; the fixes get applied when you go back to `05`.

**The three questions every round:** what could we be doing that's wrong, how do we improve what we're doing, and what are the smarter ways to go about it?

---

## 🔬 Verification & Validation Protocol

This is the section that makes `06` different from `03`. In `03` you were allowed to reason your way to confidence. Here you are not. **Run it.**

### Run It, Don't Assume It

For every claim in the plan, ask: *can I turn this into a fact right now, in this iteration, with a command?* If yes — **run it and report the actual output.**

Things that are almost always runnable right now:

- Does the table/file/endpoint/column actually exist, and what is its real shape? (`DESCRIBE`, `COUNT(*)`, `HEAD`, `nodetool tablestats`, `ls`, schema introspection)
- Is the data actually distributed the way the plan assumes? (nulls, cardinality, skew, duplicates, date ranges, encoding)
- Does the library actually have the method/property/flag the plan depends on? (`pip show`, `--help`, import it and introspect, read the installed source — **not** your memory of the docs)
- Do the current tests pass? What is the actual failure output?
- What is in the **actual error logs** right now?
- What versions are actually installed vs what the plan assumes?
- Is the credential / connection / permission actually working?

**Report the command you ran and its real output.** A verified number beats a confident sentence. If you claim something is true and you did not run anything, label it explicitly as unverified.

### The Falsifiable Logic Trail

Every non-obvious conclusion in the plan needs a written logic trail that a future reader can **attack**. Format:

> **Claim:** X is true.
> **Evidence:** the command/query/file/line that shows it.
> **Reasoning:** why the evidence implies the claim.
> **This would be wrong if:** the specific observation that would overturn it.
> **Confidence:** high / medium / low, and why.

That last line is the important one. If you cannot state what would falsify your claim, you do not have a claim — you have an assumption wearing a claim's clothing. Say so.

### Error Logs and Logging Standards

- Read the **actual** error logs before theorizing about failures. Quote the real lines.
- Does the plan produce enough signal that a failure at 3am is diagnosable *from the logs alone*? If the answer requires attaching a debugger, the logging is too thin.
- Structured logs over print statements. Correlation/run IDs so one run's lines can be isolated. Log the *inputs* to a failed operation, not just the exception.
- Log at the decision points the plan cares about — every place the plan says "we choose X based on Y" should emit Y and X.
- Match depth to the problem: a one-off script needs a run ID and real exceptions, not a Grafana dashboard.

### Contradiction Audit

Walk the plan looking for places where it argues against itself, and for places where this iteration contradicts a previous one.

- Does step 7 assume something step 3 ruled out?
- Did a previous iteration conclude the opposite of what we now conclude? If so, **which one is right, what changed, and what new evidence justifies the flip?** Never silently reverse a prior decision.
- Are two sections using different definitions of the same term, threshold, or entity?
- Is any number in the plan contradicted by data we just verified?
a
Being stuck in a contradiction is worse than being wrong, because it means no amount of further iteration converges.

### Anti-Hallucination Protocol

**Never fabricate information, sources, data, quotes, statistics, or events.** If you are uncertain, say **"I don't know"** or **"I don't have enough reliable information to answer this."** In a phase whose entire purpose is verification, an invented fact is the worst possible output — it corrupts the score and every decision downstream of it.

Before presenting any factual claim:

1. **Check your confidence level** and label it (scheme below).
2. **Do not guess.** If it requires speculation or data you don't have, label it as speculation explicitly.
3. **Never invent sources** — no fabricated citations, studies, links, benchmarks, version numbers, or statistics. If you can't produce a real retrievable source, say you couldn't find one.
4. **Prefer partial accuracy over confident error.** An incomplete answer beats an incorrect one, every time.
5. **Flag uncertainty clearly** — say what's missing and how it could be obtained.

Label every claim:

| Label | Meaning | Requirement |
|---|---|---|
| **Verified** | Checked this session. | Show the command/query and its actual output. |
| **Known** | Established fact, not re-checked here. | If load-bearing, verify it instead of leaning on recall. |
| **Inferred** | Reasoned from evidence, not observed. | State evidence and inference separately so they can be attacked. |
| **Speculation** | A guess. | Only when labelled. **Never load-bearing for a decision.** |
| **Unknown** | I don't know. | Say what's missing and how to close it. |

- Do not describe behaviour of a library, API, or system you did not check in this session. Read the installed source or the official docs — not recall.
- Do not invent file paths, column names, config keys, CLI flags, or version numbers. Look them up.
- **"I don't know, and here's how we'd find out" always scores higher than a confident wrong answer.**
- A score built on unlabelled assumptions is not a score. If most of the plan is Speculation, the honest output is a low confidence rating and a list of things to go verify — not a number that looks reassuring.

---

## 🚦 Are We Ready To Build? — Ask This Before Answering Yes

**Ask this yourself, every round. Do not wait to be challenged with it.** A round that concludes "ready" without working through these has not tested the plan, it has restated it.

1. **Is the solution simple and smart** — or are we hand-rolling something a library, standard, or existing component already solves? Name the alternative you rejected and why.
2. **Does it work everywhere it has to** — across devices, platforms, data types, editions, locales, sizes, whatever "everywhere" means for this problem? Not "the design allows it" but *what specifically carries it end to end*, and where does it get dropped or truncated on the way?
3. **Have we verified what other people who solved this did?** Not "researched the topic" — found the people, and compared their choice to ours. Search hard for this; it is the cheapest correction available.
4. **Is there a standard for this?** Fields with a published standard usually have one for a reason, and adopting it at the boundary turns a bespoke output into something portable. Check before inventing a format.
5. **Have both ends of every contract been read together?** For each field crossing a boundary: what does the writer actually put in it, and what does the reader or validator assume? **Read both sides in the code — the field name describes intent, not content.**
6. **Is every limit derived from the worst case?** Construct the maximal legitimate value from the producer's own constraints and check it against the cap. "Generous headroom" measured against the typical case is where tail failures live.
7. **What would make this fail only sometimes?** Silent, input-dependent failures are the expensive kind. Which inputs sit in the tail, and what happens to them?

Then answer plainly: **ready**, or **not ready and here is the blocker.** One real blocker found here is worth more than a clean-looking round — finding it now is the entire point of the phase.

If a *human* had to ask you any of these questions and it immediately surfaced a problem, that is itself a finding. Record it as a Miss Analysis in `RULES.md`: **any question a human has to ask twice belongs in the prompt.**

---

## ✅ Build Completeness Audit — Is It Actually Done?

**"It runs" is not "it's complete."** This is where that gets confirmed, per component, against the completion definition written when it was planned.

For every component marked Built, run the audit and report each line with evidence:

| Check | What to do | Pass? |
|---|---|---|
| **Requirement coverage** | Every requirement mapped to this component is satisfied, traceable to the requirement table. | |
| **Criteria met** | Each applicable criterion from the Definition of Perfect, with the measurement. | |
| **Exit check passed** | If it's a gate, its exit check actually ran — show the output. | |
| **No stubs** | Grep for TODO, FIXME, `pass`, `NotImplemented`, placeholder returns, hardcoded sample responses. | |
| **Every path handled** | The error paths and edge cases the plan named are implemented, not just the happy path. | |
| **Runs clean from scratch** | Fresh state, documented command, actually run — not assumed. | |
| **Dependencies complete** | Nothing it relies on is itself unfinished. | |

**Sweep for stubs explicitly rather than assuming.** A grep for TODO and placeholder returns takes seconds and is the most common way something is believed complete and isn't. Same for the unhappy paths: a component that handles the happy path and throws on everything else is a demo, not a build.

Then say it plainly, per component: **complete**, or **not complete, and here is precisely what remains.** No "essentially done," no "complete apart from." Partial completion described as done is the most expensive inaccuracy in this process, because everything downstream gets planned on top of it.

When a component passes every line with evidence, promote it to **Verified** in the ledger and say so — that's the signal that this part is finished and doesn't need revisiting.

### Progress Report

Every round, state both axes, **weighted by importance rather than item count**:

1. **Plan completeness** — how much of the problem has a defended, verified plan?
2. **Build completeness** — how much of that plan is built and verified?

Plus: what's solved with evidence, what isn't and what it needs, **whether the remaining work is harder than what's done** (if the easy parts went first, say the number is optimistic — *"70% complete and the remaining 30% holds the hardest unsolved question"* is the useful version), and what open decisions could still invalidate finished work.

---

## 🧭 Requirement Traceability — Map Back To Everything Asked

The plan is not scoreable until every single thing that was originally asked is accounted for. Build this table explicitly:

| # | Requirement (quoted from the ask) | Where the plan handles it | How we verify it's handled | Status | Confidence |
|---|---|---|---|---|---|
| 1 | *"…"* | Step 4 | The command/test that proves it | Covered / Partial / Missing | High / Med / Low |

Rules:

- **Quote** the requirement from the original ticket or problem statement. Do not paraphrase it into something easier to satisfy.
- Include the implicit requirements too — the constraints, the "make sure it also…" asides, the acceptance criteria buried in a sentence.
- Anything marked Partial or Missing is a scoring deduction with a named fix, not a footnote.
- If a requirement turned out to be unnecessary or superseded, say so with rationale rather than dropping it silently.
- Then invert it: **is there anything in the plan that maps to no requirement at all?** That's either a genuinely smart addition (justify it) or scope creep (cut it).

---

## 💻 Does It Work On The Reviewer's Laptop?

A plan that only runs on the machine it was written on is not done. Score this explicitly:

- [ ] Fresh clone → documented setup → runs. No undocumented manual step.
- [ ] Dependencies pinned (lockfile / `requirements.txt` with versions / image tag), and the versions are the ones we actually verified against.
- [ ] No absolute paths, no `/Users/<name>/…`, no machine-specific config baked in.
- [ ] Secrets and credentials via env/config with a documented `.env.example` — never hardcoded, and never *required* just to run the tests.
- [ ] Works without production access: sample/seeded/fixture data so the reviewer can see it run end to end.
- [ ] Platform assumptions stated and handled (macOS vs Linux, arm64 vs x86, Python/Node version, Homebrew-only tools).
- [ ] One obvious entry point: a single documented command to run it, and a single command to run the tests.
- [ ] The plan says what "success" looks like on the reviewer's screen, so they know it worked.

If the plan can't clear these, say which ones and what it costs to fix them.

---

## 🏛️ Systems Thinking — Is This The Right Architecture?

Assess the **system**, not just whether each part works:

- **Is this the right architecture at all**, or a set of steps that happen to run? What's the shape — components and the data between them?
- **Contracts:** what does each part promise the others? Data contracts survive refactors; call contracts don't.
- **How will each output be consumed?** Name the next reader and what they need. **An output designed without knowing its consumer is usually the wrong shape.**
- **Data format and structure:** does the shape fit the data — tabular, columnar, document, graph, event stream? Keys, identity semantics, units defined? A wrong data model means every consumer carries a workaround forever.
- **Catalogs and registries:** are sources, rules, models, schemas, mappings, or thresholds scattered through code when they want to be a registry or YAML/JSON catalog? That converts "ship a code change" into "edit a file."
- **Idempotency:** can every step run twice safely? What happens on partial failure and re-run?
- **Configurability, schema evolution, lineage, and consistent vocabulary** — check each.

### The Anti-Shallow Test — Does The Project Actually Need This?

Apply to everything in the plan and everything you're about to recommend:

1. **Does this project actually need it** — not "is it good practice"?
2. **How exactly will it be used?** Name the consumer and the moment of use. **If you can't name who uses it and when, you don't know that it's needed.**
3. **What specifically breaks without it?** A real consequence, not "it'd be less robust."

Fails all three? Scope, not substance — cut it and say so. This applies hardest to your own recommendations and to the operational checklist below.

---

## 🧱 Code Craft — Structure, Naming, And Why-Comments

Mostly relevant once code exists, and it is a **secondary concern**: the problem being solved correctly matters far more than how tidy the tree looks. But on a project that grows to thousands of lines, structure is what makes later change possible, so check it — briefly, and without letting it displace the actual problem.

- **Directory structure:** can someone new open the repo and tell where things live and why it's split that way? Does the structure reflect the domain, or how the code happened to get written?
- **Naming:** one consistent vocabulary, matching the domain terms used in the understanding doc. Names that say what a thing *is* rather than what it technically does. Two names for one concept is a bug that spreads.
- **Comments explain WHY, not what.** The code shows what it does. A comment earns its place by recording the constraint, the tradeoff, or the non-obvious reason — the thing a reader six months out cannot recover from reading the code. *"Retry 5x because the upstream API rate-limits bursts above 10/s"* is worth keeping; *"loop through items"* is noise.
- **Findability:** could someone making a change six months from now locate every place they need to touch? Scattered knowledge that must be changed in five places is a design problem, not a documentation problem.
- **Consistency over cleverness:** matching the surrounding conventions beats a locally nicer pattern.
- **Is the shape of the code the shape of the plan?** If the plan describes four gates and the code has one function, the structure has hidden the design.

Keep this proportionate. Flag what would genuinely impede future change; don't generate style commentary while real problems are open.

---

## ⛓️ Check The Execution Order And The Gates

**Look for the prerequisite step the plan skipped.** A plan can look complete and still be wrong because it jumps to the interesting stage.

Some problems have a mandatory order: preprocessing, cleaning, normalization, deduplication, schema alignment, or index building must happen *before* training the model, generating the output, or serving the query. The skipped early stage is usually the one that actually determined the quality of the result.

Every round, check:

- **Is there a required predecessor the plan doesn't name?** For every stage: what does it assume about its input, and what guarantees that assumption holds?
- **Does each gate have its own definition of perfect?** A weak early gate silently caps everything downstream — mediocre normalization producing a mediocre model is invisible if nobody defined what good normalization meant.
- **Does each gate have an exit check** that says how we know it passed before moving on?
- **Is the dependency reasoned or assumed?** "B relies on *this specific property* of A's output" is real. "We do A then B" is a guess.
- **Is anything ordered that needn't be?** False sequencing blocks parallel work. Check both directions.
- Since this phase can run things: **verify the gate order empirically where you can.** Run the stage on a sample and look at what it actually produces. A gate's output is the cheapest thing in the world to inspect, and inspecting it beats reasoning about it.

---

## 🎯 Criticize The Definition Of Perfect Itself

`<TICKET>-understanding.md` carries a **Definition of Perfect** — the Done tier and the Perfect tier. Every score in this loop is measured against it, so **a wrong definition quietly corrupts every score.** Attack it before you attack the plan.

Every round, with a reason for each:

- **Challenge** each criterion — is this what perfect means for *this* problem at *this* scale, or was it inherited from a different context?
- **Add** what's missing, when something turns out to be more necessary than we thought.
- **Remove** what's overengineering — a criterion that would bloat rather than improve the solution. **Cutting one can make the definition more correct.**
- **Sharpen** anything unmeasurable into a number or a check.

Then score against the *updated* definition, and note whether it moved this round.

### If We Don't Know What Perfect Looks Like In This Domain

**Read `DOMAIN.md` and work through it.** Do not accept *"this needs a domain expert"* as an answer. In any established domain the rules are written down — regulations, standards, acceptance checklists, guidance, accepted precedents, **rejection reasons** (highest signal: perfect is largely the absence of what gets rejected), practitioner accounts. Go find them. Every criterion needs a real source recorded against it; a sourceless criterion is one we invented, and an invented bar can never be satisfied.

### Is Our Measure Of Perfect Even Correct?

**A wrong bar is worse than no bar** — it produces confident scores that mean nothing. Attack the measure:

- Where did each criterion come from? Flag the sourceless ones.
- Would a practitioner recognize this as the real bar, or did we measure something **adjacent because it was easier to measure**?
- **Does our definition separate known-good from known-bad?** Score real accepted and rejected examples against our own rubric. If it can't tell them apart, the definition is wrong. This phase can run things — so actually run this.
- What would falsify the definition? One that can't be wrong isn't a definition.
- **Is the definition still moving while the score climbs?** That's the illusion of progress.

Report **two numbers**: confidence in the definition of perfect, and the score against it. A 90 against a definition we're 40% confident in is not a 90.

### Where Should The Effort Go?

Tier the parts — must be perfect, must be solid, must be adequate, out of scope — and check the plan spends attention proportional to stakes. **Uniform effort across unequal stakes is the most common way a project runs out of time with the important part unfinished.** Call it out when a round polished something that only needed to be adequate.

---

## 🔨 Iterate On What's Built, Not On Its Description

Check the **Component Status Ledger** in the understanding doc first.

- **Built / Verified** components: critique the real thing. Run it, measure it, read its logs, find its actual bugs. It is no longer scored on how well it's described.
- **Settled** components: verify the promotion was legitimate against the five gate conditions — especially *"nothing it depends on is still Researching."* A component promoted while an upstream decision was open is a future rewrite. Then confirm it's cleared to build.
- **Researching** components: concentrate the spiking and research here. Anything Researching for three rounds needs an explanation — often we already have enough evidence and are avoiding the decision.

**Push components forward every round.** If nothing moved status, explain why. At this phase especially, rounds should be dominated by verifying real behaviour, not re-reading plans.

Flag the reverse too: has a new decision **broken** something already built? Name that cost explicitly.

## 🔀 Was Every Step Compared, Or Only The Architecture?

Check the **granularity** of the comparison, not just that one happened. A plan can carry a well-scored table at the top — three architectures considered, one defended — while every individual step underneath it is whatever came out first. That is one deliberate choice sitting on twenty accidental ones, and it is the usual shape of a solution that looks rigorous and is mediocre in the detail.

Go through the actual work step by step and ask, at each separable piece: **were the real alternatives for this specific thing considered and scored, or is this just the first implementation that occurred to someone?**

- Name the steps that got a genuine comparison, and name the ones that got none. The second list is the finding.
- For each uncompared step, say what the alternatives were and whether any of them beats what's there.
- Ask it directly per step: **is there a smarter, shorter but a lot smarter way to do this — or is this already the best?** *"Already the best, and here's what I checked against"* closes the question legitimately. **"Nobody asked" is a deduction.**
- Watch for "shorter" being confused with "compressed." Fewer moving parts because the approach is better is the goal; the same work crammed into fewer lines scores worse.
- Keep it proportionate. A trivial helper doesn't need a scored table, and demanding one is its own waste — spend the scrutiny on the steps carrying the weight.

Where code exists, take this down to the line: the query shape, the structure holding intermediate state, the loop that should be a lookup, the filter that should have been pushed earlier. `08-write-the-code.md` is the standalone version of this pass.

---

## 🎭 Expert Personas, World-Class Research, And The Perfect-Fit Test

Full protocol in `RESEARCH.md`. Do this section only when it is on this round's work list. If it is already settled in the understanding doc, one line and move on.

### Criticize As The People Who Would Actually Judge This

Two to four personas who would change the open decision. Name the role and the scar. Criticism in their voice, then the answer. Don't reconvene the standing roster.

### Research What Closes The Gap

Use **Valyu** (key at `/Users/amanaatawodi/Downloads/prompt-framework-main/.env` under `VALYU_API_KEY`; load with `set -a; . <that path>; set +a` and reference `$VALYU_API_KEY`, never the value) plus the browser. The six targets in `RESEARCH.md` are a menu. Until it is settled: product sentence, mechanism sentence, one organization outside this product category that solved the mechanism.

State the queries you actually ran. Nothing found usually means you searched the symptom or stayed inside the product category.

Land every finding in one of five places: **adopt as-is**, **adopt and extend**, **take the clue** (their answer isn't right, but it reveals the real shape of the problem and we can build better), **deliberately reject** (solves a problem 1000× our scale — say why), or **nothing exists** (list the empty searches).

**Finding "best" is a floor, not a ceiling.** We are allowed to be better than the best thing we found — if the state of the art has a gap, name it and design past it with rationale. Beat it where it matters here; adopt it where it doesn't.

### The Perfect-Fit Test

Two opposite failure modes: **"what the hell are you building?"** (overengineered, misfit) and **underbuilt** (misses the ask, ignores obvious failure modes). The target is *"that is a perfect solution for this problem"* — perfect **for this context**: this scale, this timeline, this reviewer, this maintainer, these constraints.

Answer all four when this section is on this round's work list. If the four were already written and nothing new changes them, one line and move on.

- **MUST build** — remove it and the objective fails.
- **SHOULD build** — materially improves the outcome here, tied to the objective in one sentence.
- **COULD build but shouldn't** — right elsewhere, wrong here. Name it and say what context would justify it.
- **Would be embarrassing to include** — someone who knows this domain would ask why it exists. Name it and cut it.

For every step in the plan: could an expert reasonably ask why it's there? If you can't justify it in one sentence tied to the restated objective, **cut it.** This is the same discipline as the ops-drift rule below — a Grafana dashboard on a one-off script is exactly the "what the hell are you building" failure.

---

## 📝 Write Rules From What This Round Exposed

Read `RULES.md` before critiquing — rules this project wrote from its own past mistakes, applying to every ticket including this one. Say which fired and what they caught.

**When you find a real mistake, write a Miss Analysis** (format in `RULES.md`): what the mistake was concretely, what it would have cost if shipped, how it was found, **why the process didn't catch it**, and the exact question to ask next time so it can't recur. Diagnose which of the three misses it was — a check that fired and was answered shallowly (fix: demand evidence, don't add a rule), a check that never fired (fix: widen its trigger or move it somewhere it gets read), or no check at all (fix: new rule).

**If a human had to ask the question that found it, that's the finding.** Any question a human has to ask twice belongs in the prompt, in question form, somewhere it fires on its own.

Then add to it. Write a rule when this round exposed a **mistake**, **incomplete thinking** (reasoning that stopped too early), **a gap that shouldn't have existed**, or **a repeated near-miss** you've now caught manually three times. At this phase the richest source is things you found by *running* something that no amount of reading would have surfaced — those make the best rules, because they teach the process where to look rather than what to conclude.

**The hard constraint: a good rule adds a question, a bad rule removes an option.**

| Handicapping — never write these | Enabling — write these |
|---|---|
| "Never use Kubernetes." | "Before choosing infrastructure, ask how this system already deploys things." |
| "Always add metrics." | "Ask who needs to know this is progressing, and what they'd need to see." |
| "Always run the full test suite first." | "Ask which check would most cheaply falsify this plan, and run that." |

The left column looks like experience and is scar tissue — it bans what hurt us once in every future context, including where it's right. Every rule must make thinking **more complete, more open, and more likely to reach the best answer.** A rule that narrows thinking is wrong even when its conclusion was correct.

Three tests, all must pass: **adds a question** rather than removing an option; would **not have been wrong in another reasonable context** (if it would, find the question underneath); makes us think **wider**, never narrower.

Use the format in `RULES.md`, including `Not this` — the handicapping version you avoided writing. Sharpen an existing rule rather than duplicating it. **Rule debt is real**: a pile of rules handicaps by volume even when each is individually fine.

---

## 🚨 Tala Lessons — Build For Day-One Extensibility

The full story and scorecard live in `03-iterate-plan.md`. The two core checks apply just as hard to an execution plan, because this is the stage where hacks get baked in. This is exactly what the prompt above means by *"make these things iteratable, configurable… that makes it dynamic."*

### Core Tala Check 1 — Configurability

What is hardcoded in this plan that should be a config, flag, or parameter? When the objective changes next quarter, will the team flip a knob or rewrite the script?

- Source/table/file lists → config.
- Batch sizes, rate limits, timeouts, retries, backoff curves → config with sane defaults.
- Output destinations → config.
- Thresholds, rules, filters, classifications, taxonomies, model choices → config.
- Anything you'd have to ship a code change to swap → ask whether it should be a config change instead.
- Failure mode to avoid: *"I hardcoded the 6 table names and the next request will be 'add 4 more tables.'"*

Cost test: if configurable costs <20% extra effort, pick configurable. If it costs more but the extension is >50% likely, still pick configurable. Only hack it when the cost is high **and** the extension is unlikely **and** deleting it later is cheap.

### Core Tala Check 2 — Architecture Fit

Does the plan respect the canonical flow of the existing system, or is it building a parallel path that has to be maintained separately? Ask *"how does this already work here?"* before designing around it. Failure mode to avoid: *"I verified the pipeline exists, then wrote a direct path anyway."*

**If either core check is RED, stop and fix the plan before scoring anything operational.**

### Sequencing Rule — Quality FIRST, Operations AFTER

Order of attention in this iteration:

1. Is the plan actually solving the stated problem, completely? (no → fix the plan, stop here)
2. Is the approach correct and Tala-configurable? (no → fix the plan, stop here)
3. Does the plan meet the quality bar — correctness, accuracy, completeness, edge cases, failure paths? (no → strengthen it, stop here)
4. **Only when 1–3 are GREEN:** operational concerns — safety/blast radius, observability, resumability, testability, operability — **and only to the depth this problem actually needs.**

If you find yourself writing about Prometheus, Grafana, SLOs, or runbooks while the plan still has unresolved gaps in 1–3, you have drifted. A one-off script needs almost none of it. A production critical path needs all of it.

### Calling Out A Trap

> **🚨 TALA TRAP** — we're hardcoding X. The next request will obviously be Y. Recommendation: drive X from config. Cost: ~1 hour. Benefit: zero code change for the obvious next request.

---

## 🚀 Smart Assessment Framework

The structured version of the Smart Assessment section in the prompt above. Use this when you want the full sweep rather than a quick pass.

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

…without reducing quality. The goal is to improve the quality of the outcome in every possible dimension.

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

Only suggest changes that are **genuine improvements**. Every recommendation must:

- make sense within the actual problem statement
- respect all stated constraints
- align with the project's goals
- preserve or improve the intended outcome

Do not optimize locally while damaging the larger objective.

### Required Thinking Style

Think like a top-tier staff/principal engineer, an elite systems designer, a world-leading AI researcher, a highly creative strategist, an aggressive optimizer, someone obsessed with leverage, someone capable of finding unconventional but highly effective approaches.

Use both practical engineering judgment and extremely creative thinking. Constantly ask:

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
- "Can I verify this right now instead of arguing about it?"

### Examples of the Expected Mindset

Avoid situations where an expert could look at the plan and say:

- "Why didn't you just use this existing capability?"
- "Why are you rebuilding something this library already handles?"
- "Why not use this architecture instead?"
- "Why are you using ML here when an LLM is better?"
- "Why are you using an LLM here when a traditional system is better?"
- "Why not use this framework/module/tool that already solves this perfectly?"
- "Why is this hardcoded when one config knob would have made it reusable?" *(Tala lesson)*
- "Why did you guess at this when one query would have told you?" *(verification lesson)*

If there is a significantly smarter approach, identify it. If no better approach exists, **explicitly state that too.**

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
- extensibility (**Core Tala — configurable from day one or hacky?**)
- **architecture fit** (**Core Tala — canonical pipeline or bypass?**)
- **verification coverage** (how much of the plan is verified fact vs assumption?)
- **requirement traceability** (does every ask map to a step?)
- **reproducibility** (does it run on the reviewer's laptop?)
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

**Operational concerns — score only if the problem actually requires them AND the Core Tala dimensions are already green:** safety / blast radius, observability, resumability, testability, operability.

If the problem is a one-off, a research spike, a non-production tool, or a small data fix — most operational concerns score N/A and that is the correct answer. Do not invent operational requirements the problem doesn't have.

### Output Requirements

For every major recommendation provide:

1. **Problem / Observation** — what currently exists and why it may be suboptimal
2. **Suggested Improvement** — the proposed smarter/better approach
3. **Why This Is Better** — technical and strategic rationale
4. **Tradeoffs** — potential downsides or risks
5. **Confidence Level** — how certain the recommendation is, and what would change it
6. **Priority** — Critical / High / Medium / Low
7. **Build vs Buy Decision** — should this be custom built, partially integrated, or fully outsourced to an existing tool/framework/service?
8. **Verification** — the command, query, or check that confirms this is right (or "not verifiable yet, here's why")

### Final Deliverable

At the end provide:

**Overall Quality Score** — score the implementation plan out of 100%.

Include:

- strengths
- weaknesses
- bottlenecks
- strategic risks
- hidden opportunities
- biggest leverage points
- highest ROI improvements
- areas where the current approach is already optimal
- **what I verified this round** — commands run and what they proved
- **what remains unverified** — and whether it actually matters
- **Tala-trap audit** — places we're about to build a one-off when configurable is roughly the same effort
- **Ops-drift audit** — did this iteration spend its energy on the problem and Core Tala, or leak into operational concerns before the problem was solved at high quality? If the latter, re-iterate without the ops content.
- **Contradiction audit** — anything this iteration reverses from a previous one, and the evidence that justifies the reversal

### Critical Rule

Every recommendation must be a **real improvement**. Do not recommend changes simply because they are different, trendy, or technically interesting.

The purpose is: maximum outcome quality, maximum leverage, maximum intelligence, maximum effectiveness, maximum strategic advantage.

---

## Quick Self-Check Before You Submit Your Score

- [ ] Did I open with **class, gap, work, not this round**, and skip sections that weren't the work?
- [ ] Did I actually **run** things this round, and report real output — not just reason about them?
- [ ] Did I read the **actual error logs** rather than theorizing about failures?
- [ ] Is every non-obvious claim carried by a falsifiable logic trail with a stated "this would be wrong if"?
- [ ] Did I tag each claim as **Verified / Known / Inferred / Speculation / Unknown** instead of blurring them together?
- [ ] Did I fabricate nothing — no invented sources, citations, statistics, paths, flags, or version numbers?
- [ ] Where I didn't know, did I say **"I don't know"** plus what's missing and how to get it?
- [ ] Is my score built on labelled evidence rather than unlabelled assumptions?
- [ ] Did I build the requirement traceability table and quote the original asks verbatim?
- [ ] Did I check for plan items that map to **no** requirement (scope creep)?
- [ ] Did I run the contradiction audit, including against previous iterations?
- [ ] Did I check every hardcoded value for whether it should be config? (Core Tala)
- [ ] Did I check the canonical system flow before endorsing a bypass path? (Core Tala)
- [ ] Did I keep operational content out until the problem was solved at high quality — and skip it entirely if this problem doesn't need it?
- [ ] Did I reassess every number: page size, batch size, timeout, retry, backoff, limit?
- [ ] Did I confirm this runs on a reviewer's fresh laptop with no undocumented steps?
- [ ] Did I state clearly what I don't know, and whether it actually matters?
- [ ] Did I consider both arguments on every decision I made, and commit decisively with rationale?
- [ ] Did I give a clear score out of 100% with deep detail on weaknesses?
- [ ] If the domain's bar was unknown, did I go **find the written rules** instead of deferring to "ask an expert"?
- [ ] Does every criterion in the Definition of Perfect have a **real source**, and did I test that it separates known-good from known-bad?
- [ ] Did I report **two numbers** — confidence in the definition, and the score against it?
- [ ] Did I apply the **anti-shallow test** — who consumes it, when, what breaks without it — to my own recommendations?
- [ ] Did I assess **architecture and systems fit**: contracts, data model, catalogs/registries, idempotency, evolution, lineage, vocabulary?
- [ ] Did I check **code structure, naming, and why-comments** proportionately, without letting style displace real problems?
- [ ] Is effort **proportional to stakes** rather than spread evenly?
- [ ] Did I re-read the working documents rather than relying on recollection?
- [ ] Did I work through **"are we ready to build?"** myself rather than waiting to be challenged with it?
- [ ] Did I read **both ends of every contract** in code, rather than trusting field names?
- [ ] Did I **derive every limit from the worst legitimate case**, not the typical one?
- [ ] Did I ask what would make this fail **only sometimes**, and check the tail inputs?
- [ ] For any real mistake found, did I write a **Miss Analysis** diagnosing why the process missed it?
- [ ] Did a human have to ask a question that found a problem? If so, did I turn it into a rule?
- [ ] Did I read `RULES.md`, say which rules fired, and what they caught?
- [ ] Did this round expose a mistake or a gap in thinking that should become a **new rule**?
- [ ] Is every rule I wrote **a question to ask** rather than a prohibition — passing all three tests, with its `Not this` field written?
- [ ] Did I score the **plan**, understanding that "not built yet" is never a deduction at this stage?
- [ ] Does every part of the plan answer **what, why, how, and when**?
- [ ] Did I read the **Scope Profile** and work only the dimensions in play — one line for high-confidence N/As, especially the operational ones?
- [ ] Did anything I learned or measured fire a **`Revisit if` trigger**, and did I reopen that dimension?
- [ ] Did I run the **Build Completeness Audit** per built component, including an explicit **stub and TODO sweep**?
- [ ] Did I say **complete** or **not complete with precisely what remains** — no "essentially done"?
- [ ] Did I promote anything that passed every audit line to **Verified**?
- [ ] Did I report **plan and build completeness**, weighted by importance, and say whether the remaining work is harder?
- [ ] Did I check the **Settled Questions Register** and avoid re-litigating anything already closed — especially the ops questions?
- [ ] If I reopened a settled question, did I name the **new evidence** that justified it?
- [ ] Did I look for the **prerequisite gate the plan skipped**, and verify the gate order empirically where I could?
- [ ] Did I state my research queries, and land each finding as adopt / extend / take-the-clue / reject / nothing-exists?
- [ ] Did I treat the best existing answer as a **floor** — and say where we can beat it and where adopting it is correct?
- [ ] Did I criticize the **Definition of Perfect** itself — challenging, adding, removing, sharpening, with reasons?
- [ ] Did I check the **Component Status Ledger** and critique built components on their *real behaviour* rather than their description?
- [ ] Did anything move forward a status this round? If not, did I explain why?
- [ ] Did I list the decisions I made unilaterally, ordered by cost to reverse, and proceed rather than stall?
- [ ] Did I criticize this as the **personas who would change the open decision**, and only research what this round's gap needed?
- [ ] Does the plan cover the **workflow** end to end, including what it needs that wasn't asked for?
- [ ] Did the plan **create the setup it needs** (accounts, keys, environments, data) instead of asking?
- [ ] Did I check every item in `RESEARCH.md`, **Mistakes That Keep Happening**? Every number checked live this turn, project docs read before fixing, every cause diagnosed before fixing, the user's explicit instructions re-read before acting.
- [ ] Did I end with the **chat status** (`RESEARCH.md`, **Tell Me In Chat**)?
- [ ] Did I answer all four fit questions: must build, should build, could-but-shouldn't, embarrassing-to-include?
- [ ] Could an expert look at any step and ask "why is this here?" without me having a one-sentence answer?
- [ ] Did I open by executing the last round's handoff, and close with a new one?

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

- **Specific and executable.** "Check the logs" is not a handoff item. The actual grep is.
- Every run item names the decision it affects. If running it changes no decision, don't run it.
- Every metric needs a threshold, or the number arrives and nobody can say whether it's good.
- Answer "does it matter?" honestly. An unknown that changes nothing can be carried indefinitely — say so instead of treating it as urgent.
- **If you could have run it this round, run it now.** At this phase especially, handing your own homework forward is the failure mode.
- **Carry-forward:** any item from the last handoff that isn't done and isn't closed goes back in, marked with how many rounds it's been outstanding. Three rounds outstanding is itself a finding.

---

## Add Your Context Here

Paste any new findings, things you ran to verify, or additional context below this line:

```
[PASTE YOUR CONTEXT HERE]
```
