# New Understanding

Use this prompt after iterating to get the refined, updated view of the problem **and** how we plan to fix it.

**This is a hybrid document.** By the end of it you should understand two things completely: *what the problem actually is*, and *how exactly we intend to solve it*. Not a vague direction — the specific approach, why it beat the alternatives, and how it will be executed, described precisely enough that `03` can attack it and `05` can turn it straight into an implementation plan.

Everything goes into **one** markdown named after the ticket: `<TICKET>-understanding.md`. Create it on the first round, then update it in place every round after. Never a new version, never a v2 file — the same document for this ticket, gaining context each round.

---

## Step 0 — Close The Last Round's Gaps First

**Do this before you write a single line of the new understanding.**

The previous iterate round ended with a **Handoff To The Next Round** block in `<TICKET>-scoring.md`. That block is your opening instruction set, not background reading. Work through it:

1. **Run everything** under "What we should run." Report the actual command and its real output.
2. **Measure everything** under "What we should measure." Report the numbers against their thresholds.
3. **Close every unknown you can.** Research it, query it, spike it, A/B it. Escalate to a person only when you can justify why nothing else could have answered it.
4. **Report what you skipped and why.**

Then write the new understanding *informed by what you just learned*. This is the difference between a refined understanding and a reworded one — the refinement should be driven by new evidence, not by rephrasing the same knowledge more confidently.

If there is no previous handoff, this is round 1: say so and continue.

---

## The Prompt

NEW UNDERSTANDING OF PROBLEM

I want you to give me the new and improved understanding of the problem, all the context, all the detail. What is left to definition and how I'm defining that, what is not, where those lines are. Talk about everything you understand, talk about where we can go beyond where we can have really smart suggestions on what are those without over engineering, what are the things that are really really smart additions that we could be really doing here, or really give me your full understanding of this problem with all the nuances and context. And connecting back to what we're trying to achieve and restating the problem statement.

For this, you're going to update a markdown that has in your understanding of the problem. Please, when you're talking about different things, there's a tendency for us to say the things that we don't know, we end up iterating in the future and then getting them. So if it's something that we can possibly get the details in the future. Let's not just say, oh, ask the manager, let's say this is something that we don't know, but in the next round we're going to do deeper search on and then also detail where we're going to search and strategies to search for that to find that information to keep on closing the gap.

We should only properly say things with validation of why it's something that we would not be able to find through any kind of research, any kind of details, any kind of investigation that we can do, but that's something that we should be doing later on. Then we keep on hitting the same roadblocks and identify the reasoning for that too.

Let's also try to make sure that we're also looking at verifications that we can run and should run right now to give further things in the answer. There's if there's things where you're like, oh, I don't know this, but it's something that you can verify now. Maybe we should verify that now. If there's something that maybe the verification is only after we've actually built a project, then you can say that too later. But let's put all that context in.

Make sure that any markdown that you create here you keep on updating that same markdown rather than creating different versions of the markdown you're updating one problem understanding markdown with new context.

Let's keep in mind that this is an assessment that they gave us without any extra information, so keep that context there, please.

I also want this document to detail the execution plan in the best way possible. For every meaningful decision, give me all the options, score them, and pick the best choice for that particular thing with the reasoning for why — so that the next iteration can criticize that choice properly. Use words to explain the exact code and how it will be executed. Run verifications, run A/Bs, write throwaway code to test things out and be sure. Use Valyu and the browser to research and find people facing this same problem and what the best thing they do is.

Search with one question in mind and answer it directly: **is this what people actually do to solve this problem, given our context?** Find the people who have solved this exact problem and what they did. I want things validated externally, not just reasoned about internally — that's how we avoid over-engineering and avoid stupid solutions. What I want out of this is a genuinely smart, high-quality solution, and the fastest way to know whether ours is one is to find out what the people who've already done it chose.

**Run everything now. Measure everything now. Try to close every gap you don't know. And build what you have to build, if building it is what tells us the answer.**

Do not hand me a document full of things you could have found out this round. If there's a command that settles it, run it. If there's a number we're guessing at, measure it. If there's something you don't know, go close it — research it, query it, read the source, spike it. If the only way to know whether something works is to build a piece of it, build that piece. Then tell me what you ran, what it returned, what you closed, and what's genuinely left open and why.

**Give me the new and improved plan. Validate and verify everything. And keep asking, out loud: what here is over-engineering or over-complex? What do we need, and what do we not need, to achieve perfection?**

Those are two separate questions and I want both answered every round. The first one prunes — it catches the thing we're building because it looks like good practice rather than because this problem needs it. The second one is what stops pruning from turning into under-building, because cutting everything questionable leaves something thin. Perfection isn't the maximum amount of work, it's exactly the right work and nothing else — so name what's necessary, name what's unnecessary, and cut the second list.

At the end of this I want to understand the problem **and** how we plan on fixing the problem.

---

## Where This Goes

**File:** `<TICKET>-understanding.md` — named after the ticket this is solving. Use the ticket ID if there is one (`DATA-1234-understanding.md`); otherwise a short problem slug (`sms-backfill-understanding.md`).

- **First round:** create it.
- **Every round after:** update that same file in place. Revise the sections that changed, don't append a new copy of the document underneath the old one.
- **Never** create `-v2`, `-final`, `-round3`, or a dated variant. One ticket, one understanding doc.
- This is the **only** file you write in this step. The scores and critiques live in `<TICKET>-scoring.md`, which belongs to `03` and `06` — **do not edit it here.** If you rewrite the critique, we lose the record of what was actually criticized.
- `05` writes into this same file when it produces the step-by-step plan. That's intentional: the problem, the chosen approach, and the plan to build it are one continuous document.

At the top of the document keep a short changelog: round number, date, and one line on what changed. That's how we see whether we're converging or going in circles.

---

## Part 1 — The Problem

### Read This Like A Human Will — Write The Problem So It Lands

**Before the tables, ledgers, and registers, this document has to make a human reader *feel* the problem.** Someone who opens it should think, within the first page: *"yes — that is exactly the problem I'm trying to solve, and now I can see all the context, the constraints, the decisions, and the rationale behind every one of them."* If it reads like a machine-generated checklist that only an AI could love — correct in every cell but leaving a human with no clear picture — it has failed its most important test, no matter how rigorous the tables below are.

So **lead with the problem, in prose, told well**, and let the structure serve the reader rather than replace them:

- **Open with the story of the problem**, not the scaffolding. What is broken or missing, who feels it, what it costs today, and what the world looks like once it's solved. A few tight paragraphs a smart colleague could read once and completely get.
- **Then the context and constraints as a narrative** — not just a list of bullets, but *why* each constraint exists and what it forces on the solution. The reader should understand the box we're building inside and why its walls are where they are.
- **Then the shape of the solution and the reasoning** — what we intend to do and why, so the decisions read as a line of thinking a person can follow and disagree with at a specific step, not a pile of verdicts handed down.
- **Every table, ledger, and register below still gets filled in completely.** They are how we stay rigorous and how `03` attacks this. But they come *after* the readable account, as the evidence underneath it — not as a substitute for it.

The ordering is deliberate and it matters: a reader should be able to understand the problem *and* the plan from the prose alone, then drop into any table for the proof. If someone has to reverse-engineer what the problem even is out of a scope profile and a status ledger, the ordering is wrong. **Clarity first, then rigour — never rigour instead of clarity.**

### Restate The Objective

The outcome someone actually wants, in one paragraph, written for someone who has never seen the ticket. Then: what "done" looks like in observable terms, what we are explicitly **not** solving and why, and every constraint — the stated ones plus the ones implied by the environment.

If this restatement moved since the last round, say exactly how and what we learned that justified the movement.

### The Definition Of Perfect

**This section lives in the document permanently and stays near the top, always in view.** Everything else gets measured against it, so it's the first thing to get right and the first thing worth attacking.

We haven't found the perfect solution yet. That is not a reason to avoid saying what perfect would look like — write it now as a hypothesis and let it improve.

Two tiers:

**Done** — the minimum that genuinely satisfies the objective. Below this, we have not solved the problem.

**Perfect** — the best possible solution *for this context*: this scale, this timeline, this reviewer, this maintainer, these constraints. Not perfect in the abstract.

| Tier | Criterion | What it means concretely | How we'd know it's met | Met yet? |
|---|---|---|---|---|
| Done | … | … | the check, test, or measurement | ☐ |
| Perfect | … | … | … | ☐ |

**This definition is expected to change, and changing it is the work — not a sign we got it wrong.** Each round, record what moved:

- **Added** this criterion, because it turned out to be more necessary than we thought.
- **Removed** this one, because it would not make the solution better here — it would make it bloated. That's overengineering, and cutting it makes the definition *more* correct.
- **Sharpened** this one, because "fast" or "reliable" isn't measurable and now it is.

Keep a short changelog of those moves under the table. When the definition stops moving and the solution meets it, we're done.

**If we don't yet know what perfect looks like for this domain, read `DOMAIN.md` and work through it.** Do not write *"this needs a domain expert"* and stop — experience is mostly knowing what to do, and in any established domain that has been written down: regulations, standards, acceptance checklists, accepted precedents, rejection reasons, practitioner accounts, certification syllabi. Go find the rules and derive the bar from them, with a source recorded against every criterion. A criterion with no source is one we invented, and an invented bar is exactly why a project circles — nothing can ever tell you when you've met it.

### How We Know This Definition Is Correct

**A wrong bar is worse than no bar**, because it produces confident scores that mean nothing while you iterate against it indefinitely. So validate the measure itself, every round:

- **Where did each criterion come from?** Flag anything without a source.
- **Would a practitioner recognize this as the real bar** — or have we measured something adjacent because it was easier to measure?
- **Does it separate known-good from known-bad?** Score real accepted and rejected examples against our own rubric. **If our definition can't tell them apart, our definition is wrong.** This is the strongest available test and it's usually runnable.
- **Is anything unmeasurable?** "Robust" and "thorough" aren't criteria until a check is attached.
- **What would falsify it?** A definition of perfect that can't be wrong isn't a definition.
- **Has it stopped moving?** A score climbing against a still-moving definition is an illusion of progress.

Report **two** numbers, never collapsed into one:

1. **Confidence in the definition of perfect** — how sure are we this is the right bar, and on what evidence?
2. **Score against that definition** — how well does the current solution meet it?

Scoring 90 against a definition we're 40% confident in is not a 90.

### Does Every Part Need To Be Perfect?

Tier each part, because treating everything as critical is how a project stalls:

- **Must be perfect** — it's rejected, or someone is harmed, if this is wrong.
- **Must be solid** — right and defensible, not necessarily exemplary.
- **Must be adequate** — exists and isn't wrong; extra investment returns nothing.
- **Out of scope** — named, with the reason.

Then say where the effort goes. **Uniform effort across unequal stakes is the most common way a project runs out of time with the important part unfinished.**

### Scope Profile — Which Dimensions Actually Apply

**Keep this near the top of the document.** The iterate prompts are deliberately broad — operational depth, infrastructure, orchestration, data modelling, code craft, execution gates, domain research. Most of it does not apply to any given ticket, and without this table every round burns time re-deriving that we don't need Kubernetes on an analytics job or Prometheus on a one-off script.

| Dimension | Applies? | Confidence | Why | Revisit if |
|---|---|---|---|---|
| Observability / metrics | No | High | one-off script, nobody on-call for it | it becomes a scheduled production job |
| Container orchestration | No | High | single local process | it needs to run in the cluster |
| Resumability / checkpointing | ? | Low | depends on runtime, unmeasured | — (stays in scope until we know) |
| Data modelling / schema design | Yes | High | this is the core of the problem | — |

Rules:

- **Every "No" needs a `Revisit if`** — the specific change that would put it back in play. That's what makes this a scope decision rather than a blindfold.
- **Low confidence means it stays in scope.** This table is only for things we're genuinely sure about.
- **A "No" at high confidence is settled** — later rounds should note it in one line, not re-argue it.
- **Reopening is normal.** If something we learn fires a trigger, the dimension comes straight back in, and that's the profile working, not failing.
- Cover the dimensions this problem *does* have in more depth than a broad sweep would allow. That's what the reclaimed effort is for.

### Progress — How Much Of The Problem Is Solved

Report **two separate axes** every round:

1. **Plan completeness** — how much of the problem has a defended, verified plan?
2. **Build completeness** — how much of that plan is built and verified?

Both as percentages **weighted by importance, not item count** — use the must-be-perfect / solid / adequate tiering, because eight of ten components built means little if the two remaining are the hard ones.

Then state honestly:

- **What's solved**, with evidence.
- **What isn't**, and what it needs.
- **Is the remaining work harder or easier than what's done?** If the easy parts went first, say the number is optimistic. *"70% complete, and the remaining 30% holds the hardest unsolved question"* is far more useful than "70% complete."
- **What could still invalidate finished work?** Open decisions that would force a rebuild.

### Component Status Ledger — What's Settled Enough To Build

Looping doesn't mean nothing gets built until the end. Some parts get settled early. **Build those.** The goal is that each round has more real system in it and less prose, so that by later rounds we're iterating on the actual functionality of components — running them, measuring them, finding their real bugs — instead of re-reading descriptions.

| Component | Status | Why this status | Evidence | Next action |
|---|---|---|---|---|

- **Researching** — we don't yet know the best approach. **Do not build it.** Keep scoring options and spiking.
- **Settled** — approach chosen, defended, proven buildable. **Cleared to build.**
- **Built** — it exists and runs. Iteration now targets its real behaviour.
- **Verified** — built, plus measured against the Definition of Perfect above, with evidence.

**A component only becomes Settled when all five hold**, and you should state them explicitly when promoting one:

1. Its options were laid out, scored, and a winner defended.
2. Its buildability is proven by something we actually ran.
3. It's a MUST or SHOULD build, mapping to a real requirement.
4. **Nothing it depends on is still Researching** — or it sits behind an interface that won't change when that decision lands.
5. We know the cost of reversing it and accept it.
6. **Both ends of every contract it touches have been read together.** For each field crossing a boundary: what does the writer actually put in it, and what does the reader or validator assume? Read both sides in the code — **the field name describes intent, not content.** And every limit is derived from the worst legitimate case, not the typical one.

Point 6 catches the failure that per-component review structurally cannot: two components each internally consistent, never reconciled with each other. Point 4 is the one that bites. Building something whose *shape* depends on an unresolved upstream decision means rewriting it later, which is worse than never having built it, because now sunk cost argues for the wrong design. **When in doubt, it isn't settled.**

**Each component also gets a completion definition, written when it's planned — not improvised once it looks finished.** "It runs" is not "it's complete." A component reaches **Verified** only when all of this holds:

- **Requirement coverage** — every requirement mapped to it is satisfied, traceable to the requirement table.
- **Criteria met** — each applicable criterion from the Definition of Perfect, with evidence.
- **Exit check passed** — if it's a gate, its exit check actually ran and passed.
- **No stubs left** — no TODO, placeholder, `pass`, hardcoded sample response, or "handle later" branch. **Sweep for these explicitly.** This is the most common way something is believed complete and isn't.
- **Every path handled** — the error paths and edge cases the plan named are implemented, not just the happy path.
- **Runs clean from scratch** — fresh state, documented command, works.
- **No incomplete dependencies** — a component sitting on an unfinished dependency isn't done, however finished it looks.

Then say it plainly: **complete**, or **not complete, and here is precisely what remains.** Partial completion described as done is the most expensive inaccuracy in this process, because everything downstream gets planned on top of it.

### The Nuances

Everything you understand about the problem that isn't obvious from the ticket: the edge cases, the ambiguities, the places where two readings of the requirement lead to different builds, the details that only show up once you've read the data or the code.

### Where The Lines Are

What is left to definition, and **how you are defining it.** Every judgement call you made on the user's behalf, stated as a judgement call rather than smuggled in as a fact. This is what lets the next iteration overturn a definition instead of discovering it three steps later.

### Knowns, Unknowns, And How We Close Them

| # | Thing we don't know | Does it actually matter? | How we close it | When |
|---|---|---|---|---|
| 1 | … | blocks the approach / affects a number / cosmetic | the specific search, query, command, doc, or spike | now / next round / only after build |

Rules:

- **"Ask the manager" is a last resort, not a first answer.** Before writing it, state what research, search, investigation, or experiment could get the answer without them — and if it's gettable, go get it this round.
- Only escalate to a human when you can justify *why* no amount of research, docs, code reading, or experimentation could answer it. Say what makes it fundamentally unknowable from here.
- If we keep hitting the same roadblock across rounds, name the roadblock and the reason it keeps recurring. A repeated unknown is a signal, not an accident.
- Separate **verifiable now** from **only verifiable after we build**. Verify the first kind this round, and say so.
- **Never fabricate an answer to close a gap.** If you don't know, write **"I don't know"** plus what's missing and how it could be obtained. Label every claim in this document as **Verified** (checked this session, with the output), **Known** (established, not re-checked), **Inferred** (state the evidence separately), **Speculation** (a guess — labelled, and never load-bearing for a decision), or **Unknown**. An incomplete answer beats a confident wrong one, every time.

### Smart Additions

The things that are genuinely smart to add here — the ones most people wouldn't think of that materially improve the outcome. Each with a one-line justification tied to the objective. **Not over-engineering, not nitpicking.** If an addition can't be tied back to the objective, it doesn't belong.

### The Perfect-Fit Test — What To Build And What To Leave Out

There are two opposite ways to fail here: **"what the hell are you building?"** — overengineered, misfit, solving a problem nobody has — and **underbuilt**, missing part of the actual ask. The target is neither. It's *"that is a perfect solution for this problem"*, where perfect means **perfect for this context**: this scale, this timeline, this reviewer, this maintainer, these constraints.

So state, explicitly:

| | Question | Test |
|---|---|---|
| **MUST build** | Without this the problem isn't solved. | Remove it — does the objective fail? |
| **SHOULD build** | Materially improves the outcome in *this* context. | Can I tie it to the objective in one sentence? |
| **COULD build, but shouldn't** | Right in another context, wrong in ours. | Name it and say what context would justify it. |
| **Would be embarrassing to include** | Someone who knows this domain would ask why it exists. | Name it and cut it. |

For every component: could an expert reasonably ask why it's there? If you can't justify it in one sentence tied to the objective above, **cut it.** And conversely — what specifically would make someone say this is obviously the right solution for this problem? If nothing does, it's adequate rather than good.

**The anti-shallow test.** Before proposing anything, answer these three, and answer them concretely rather than by asserting relevance:

1. **Does the project actually need this?** Not "is this good practice" — does *this* project, with *this* objective, need it?
2. **How exactly will the project use it?** Name the consumer and the moment of use: which part of the system reads it, at what point, to do what. **If you can't name who uses it and when, you don't know that it's needed** — you're pattern-matching on what projects usually have.
3. **What breaks if we leave it out?** A specific consequence. "It'd be less robust" is not a consequence; "the re-run would double-count rows" is.

Anything that fails all three is scope, not substance. Say so and cut it, rather than carrying it forward because it sounds responsible.

### Rules Applied

Read `RULES.md` — rules this project wrote from its own past mistakes, applying to every ticket. For this problem, state which rules fire, and what each one surfaced when you asked its question.

A rule that fires and finds nothing is still worth recording: it means the question was asked and answered. A rule that *should* have fired but didn't apply cleanly is a signal that its `Fires when` needs sharpening — say so.

If working through this round exposed a mistake, a way of thinking that stopped too early, or a gap that shouldn't have been there, **write a new rule** — as a question to ask, never a prohibition. `RULES.md` has the format and the three tests.

### Decisions I Made For You — Correct Me If I'm Wrong

Every round, list the calls you made on my behalf, **ordered by what it would cost to reverse them.** That ordering is the useful part: it tells me which two or three decisions are actually worth my attention rather than making me read everything at the same scrutiny.

| Decision | Ratiaonale (short) | Cost to reverse | Questions I have about it |
|---|---|---|---|

The stance is: *"This is my decision, here's why, correct me if I'm wrong — I'm proceeding on this basis."*

- **Be decisive.** Make the call and keep moving. Don't stall waiting for confirmation.
- **Silence means acceptance.** If no correction comes, the decision stands and you continue.
- **Ask questions in the last column, not instead of deciding.** State the question, state the assumption you're proceeding on, carry on. A question is never a reason to stop.
- Write the rationale so a reader can follow the reasoning and disagree with a specific step of it — not just accept a conclusion.

### The Workflow — How This Will Actually Be Used

Walk it as the people who will live with it (`RESEARCH.md`, **Walk The Workflow**): first use, the normal day, the failure, the handover. Then two lists:

| What was asked | What I'm adding because the workflow needs it (one-line reason from the flow) |
|---|---|

A dashboard, an alert, a review step, an export, a runbook — include it when the flow can't work or is painful without it, and leave it out when it fails the anti-shallow test. Say which.

### Criticize It As The People Who Would Judge It

Pick the panel out loud for this problem's class (`RESEARCH.md`, **Personas For This Problem**): the candidate disciplines, the two to four you keep and why, the ones you drop. Each one's criticism in their voice, then answered. Personas judge the plan; facts come from sources and commands, not from the persona.

Anything you can't answer goes into the handoff as an open item.

---

## Part 2 — How We Plan To Fix It

This is the half that makes the document a hybrid. `05` will turn it into a step-by-step plan; the point here is that by the end of this document, *the approach is chosen and defended*, not still open.

### Every Decision: All Options, Scored, One Winner

For each meaningful decision — architecture, tool, library, algorithm, data flow, storage, model, interface, deployment shape — do not present a single approach as if it were the only one. Lay them all out:

| Option | How it works | Strengths | Weaknesses | Score /100 | Verdict |
|---|---|---|---|---|---|
| A | … | … | … | 82 | **Chosen** |
| B | … | … | … | 71 | Rejected |
| C (do nothing / existing tool) | … | … | … | 64 | Rejected |

Score against: fit to the objective, simplicity, leverage (does something already solve this?), configurability from day one, performance, risk, reversibility if we're wrong, and how verifiable it is.

Then for the winner:

- **Why it won** — the specific reason, not a summary of the table.
- **What we're giving up** by not picking the runner-up.
- **What would make us switch** — the observation or number that flips the decision.
- **Confidence**, and whether it's based on something we ran or something we reasoned.

**Keep the rejected options in the document.** Do not delete them once a choice is made. The next iteration's job is to attack these decisions, and it can only do that if it can see what was considered and on what basis. A decision with no visible alternatives is unreviewable.

Always include the boring option — "use the existing tool / do the simple thing / don't build it" — as a real scored candidate, not a straw man.

### Systems Thinking — How The Parts Fit Together

Design the **system**, not a pile of steps that each work. The question that matters is how each part will be consumed by the others, because that's what determines whether this survives its second requirement.

Answer these explicitly:

- **Boundaries and contracts.** What are the components, and what does each promise to the others? A contract stated in terms of *data* survives refactors; one stated in terms of *calls* doesn't.
- **How will each output be consumed?** For every artifact this produces, who reads it next and what do they need from it? An output designed without knowing its consumer is usually the wrong shape, and reshaping it later is where the cost lands.
- **Data format and structure.** What actually fits this data — tabular, columnar, document, graph, event stream? What are the keys, the identity semantics, the units? **Getting the data model right makes downstream code simple; getting it wrong means every consumer carries a workaround forever.**
- **Catalogs, registries, and declarative config.** Is there a set of things — sources, rules, models, schemas, mappings, thresholds — that wants to be a registry or a YAML/JSON catalog rather than scattered through code? A declarative catalog turns "ship a code change" into "edit a file," and makes the system's inventory legible in one place.
- **Idempotency and re-runnability.** Can every step run twice safely? What happens on partial failure and re-run? Non-idempotent steps are the thing that makes operating a system painful long after it's built.
- **Configurability.** What varies by environment, dataset, tenant, or run — and is it a parameter rather than a constant?
- **Schema and interface evolution.** When a field is added or a rule changes, what breaks? Is there versioning where it's needed?
- **State and lineage.** What's the source of truth, what's derived, and can you trace an output back to the inputs that produced it?
- **Naming and vocabulary.** Do the components, tables, and fields use one consistent set of domain terms? Two names for one concept is a bug that spreads.

State the architecture as a shape — the components and the data flowing between them — before describing any component's internals. If the shape is wrong, no amount of internal quality rescues it.

### Execution Gates — The Order Of Operations

**This is the section most plans skip, and skipping it is why plans fail.**

There are problems where the work has a mandatory order: something must happen *before* the next thing, and doing the later thing first either fails outright or produces a much worse result. The classic failure is jumping straight to training a model, building the index, or generating the output — when the thing that actually determines quality was the preprocessing, cleaning, normalization, deduplication, or schema alignment that should have come first.

If this problem has that structure, lay out the gates explicitly:

| # | Gate | What it produces | Why the next gate needs it | How we know this gate passed | What breaks if we skip it |
|---|---|---|---|---|---|
| 1 | e.g. normalization | … | … | the check or measurement | the specific degradation |

Rules:

- **Each gate gets its own definition of perfect.** "Perfect normalization" for this problem is a different, concrete thing from "perfect model output." Define each one, because a gate you can't evaluate is a gate you can't trust — and a weak early gate silently caps the quality of everything downstream.
- **A gate has an exit check.** State how we know it actually passed before moving on, and what we'd measure.
- **Name the dependency explicitly.** Not "we do A then B" but "B needs A because *this specific property* of A's output is what B relies on."
- **Say what skipping it costs.** If the answer is "nothing measurable," it isn't a gate — it's just a step, so don't dress it up as one.
- **Gates can be planned in full before any of them is built.** Having every gate specified with its own perfection bar is a complete plan, not a deferral.
- If this problem genuinely has no ordering constraints, **say that explicitly** rather than leaving the section out. "Order doesn't matter here because each part is independent" is a real finding, and it stops the next round from wondering.

### Settled Questions Register

**This exists so we stop re-answering the same questions.** The iterate prompts get pasted repeatedly by design, and without this register each round drifts back into re-asking things round 2 already closed — do we need Prometheus, do we need Kubernetes, should this be a service. That's the loop spinning instead of converging.

| # | Question | Answer | Rationale (one line) | Settled in round | What would reopen it |
|---|---|---|---|---|---|

Rules:

- When a question gets decided with rationale, **write it here and treat it as closed.**
- The **"what would reopen it"** column is required. It names the specific evidence that would justify revisiting — a measurement, a scale change, a new requirement. Without it, "settled" becomes either dogma or a coin flip.
- Reopening requires that evidence to actually appear. "I thought about it again" doesn't qualify. When something does reopen, log it as a reversal with the evidence.
- Include the *negative* decisions especially — the things we decided **not** to do. Those are the ones that get re-litigated most, because the absence of a thing keeps looking like an oversight.

### Explain The Exact Code, In Words

No solution code in this document. But describe the implementation precisely enough that a competent engineer could type it out from the description alone and land in roughly the same place:

- **Structure:** the modules/files, what each is responsible for, how they call each other.
- **The main path, step by step:** what happens first, what it produces, what consumes it, in order, until the output exists.
- **Data:** the shapes going in and out — fields, types, units, keys, cardinality. Where it's transformed and into what.
- **Interfaces:** the function and class boundaries, their inputs and outputs, what each one promises.
- **State and storage:** what persists, where, in what format, and what happens on re-run.
- **Failure paths:** every place this can fail, what it does when it does, what's retried, what's fatal, what the operator sees.
- **Config knobs:** everything that should be a parameter rather than a hardcoded value, with defaults *(Tala — see `03`)*.
- **Execution order:** the actual sequence of work, what depends on what, what can happen in parallel, and where a step must be verified before the next one starts.

The test: could someone read this section and write the code without asking a follow-up question? If not, it isn't detailed enough yet.

### Prove It — Verifications, A/Bs, Throwaway Code

Do not argue about which approach is better when you can measure it. Write throwaway code and find out.

- **A/B the real candidates.** Two ways to parse, two libraries, two query shapes, two prompts, two model choices — run both against real (or realistic) data and report the actual numbers: correctness, latency, cost, memory, failure rate. A measured comparison outranks any amount of reasoning about which *should* win.
- **Spike the risky assumption.** For each decision above, the thing that would make it wrong is usually checkable in ten lines. Check it.
- **Report the command and its real output.** Not "this works" — the invocation and what came back.
- **Say what the test didn't prove.** A bake-off on a thousand rows hasn't settled behaviour at fifty million, and pretending otherwise is how a good decision becomes a bad one.
- Keep exploratory comparisons in scratch. But **if you're certain a piece will be built** — it's Settled, or every candidate needs it — build it in the real location now and iterate on what it shows you. See `RESEARCH.md`, **Build When You're Certain**. Only Researching components stay out of the deliverable.
- If a spike kills an option, that's the most valuable result you can get this round. Record it in the table.

### Research — Find Who Already Solved This

Someone has almost certainly hit this exact problem and written about it. Find them before inventing anything. Full protocol in `RESEARCH.md`.

- Use **Valyu** for deep research, and the browser for everything else. The key is at `/Users/amanaatawodi/Downloads/prompt-framework-main/.env` under `VALYU_API_KEY` — load it with `set -a; . /Users/amanaatawodi/Downloads/prompt-framework-main/.env; set +a`, reference `$VALYU_API_KEY`, and **never** print or write the value into a document, prompt, or chat output. If a research tool isn't available, say so and use what is.
- **Research what the best companies in the world do about this problem.** Engineering blogs, conference talks, postmortems, papers, and the issues filed against the tools they open-sourced. Postmortems are the highest-signal source available.
- Then decide whether their answer applies to **us**. A company at a thousand times our scale often has a solution that is actively wrong for our context, because the complexity they accepted was justified by a problem we don't have. Copying it is how you end up with a distributed system where a script would do. State adopt / adapt / deliberately not, with the reason tied to our actual scale and constraints.
- Look for: official docs, GitHub issues and PRs on the actual libraries, engineering blog posts, conference talks, papers, forum and Stack Overflow threads where someone describes this specific failure mode.
- What you're looking for is not "an article about the topic." It's **what people who did this in production landed on, and what they regretted.** The regret is often more useful than the recommendation.
- Note the approaches that were tried and abandoned, and why — that's how you avoid re-walking a dead end.
- **Cite what you found** with a real, retrievable link you actually retrieved, and note when it was written. A 2019 recommendation may be obsolete.
- **Never invent a source.** No fabricated posts, papers, talks, benchmarks, statistics, or quotes — not even as placeholders. Never attribute a claim to a company or author whose write-up you didn't read. If you can't produce the link, you don't have the source: say so. *"I searched X, Y, Z and found nothing directly applicable"* is a legitimate and useful result; a confident synthesis of half-remembered posts is not.
- Validate anything you plan to rely on against current official docs. Do not attribute a capability to a tool you didn't check.
- Then say plainly whether the field's best answer beats ours. If it does, adopt it. If ours is genuinely better, state why — that's a real finding too.

### External Validation — "Is This What People Actually Do?"

Run this as a **separate, narrower search with one job**: answer the question *"given our context, is this what people do to solve this problem?"*

This isn't the same as general research. General research asks what's out there. This asks a yes-or-no question about **our specific choice**, and it's the cheapest defence we have against two failures that internal reasoning cannot catch:

- **Over-engineering.** Nothing reveals "we're building a distributed system for something everyone else does with a script" faster than finding five teams who did it with a script.
- **Stupid solutions.** A choice can be internally coherent, well-argued, and still obviously wrong to anyone who has done this before. That verdict is only available from outside.

**We cannot validate our own taste from the inside.** A decision that survives our own reasoning has only been checked against our own assumptions.

Do this for each **major** decision — not every detail. Find the people who solved this problem, and record what they chose:

| Our choice | What people who solved this actually did | Source | Verdict |
|---|---|---|---|

Four possible verdicts, and each means something specific:

1. **This is what people do** → validated. Say so and move on; this is a good outcome, not a boring one.
2. **People do something simpler** → **strong signal we're over-engineering.** Default to their answer unless we can name the specific thing about our context that theirs wouldn't handle. "Our situation is different" doesn't count unless you can say *how*, and why that difference actually requires the extra machinery.
3. **People do something more involved** → we may be under-building, or they may be solving at a scale we don't have. Work out which, using our actual numbers.
4. **Nobody appears to do this** → stop and figure out why. It is either a genuine edge (the tooling is new, our constraint is unusual, the combination hasn't come up) or we're about to do something that experience has taught everyone else not to do. **The burden of proof rises sharply here.** Ask directly: *what would make a practitioner not choose this?* If you can't produce an answer, you haven't looked hard enough.

Then state the outcome plainly for each decision: **externally validated**, **externally contradicted** (and what we're changing), or **no external signal found** (and what that means for our confidence).

Verdict 4 deserves care in both directions. Novelty isn't automatically wrong — sometimes the reason nobody did it is that they couldn't until recently. But "nobody does this and I can't say why" is the single strongest predictor of a solution we'll regret.

### Are We Actually Ready To Say "Build"? — Don't Call It Perfect Too Early

The whole point of this document is to reach the moment where we can honestly say *"this plan is right — we should build it."* That is the goal, and when it's genuinely true we should say it plainly. But there are two opposite ways to get this wrong, and the second is the quiet, expensive one:

- **Saying "I don't understand it well enough to build"** when the gap is actually closable — when a command, a query, a spike, or a search would settle it right now. That's not caution, it's unfinished homework. Close it this round (that's what every section above is for) instead of deferring it and stalling.
- **Saying "this is perfect, let's build"** while research still exists that could *overturn* the approach, *improve* the idea, or *reveal a better shape.* Declaring build-readiness because we want to feel finished is more costly than any single gap, because everything downstream gets built on a decision we stopped interrogating one step too early — and by the time it's wrong, there's sunk cost arguing to keep it.

So before this document marks *any* part **ready to build**, pass this gate explicitly and say which way each major decision falls:

1. **Is every gap that could change the approach either closed, or proven un-closable from here?** If more research could still overturn it or materially improve it, it is **not** ready — name that research and go do it this round, or hand it forward if it genuinely needs another round to close.
2. **Has the external-validation question been answered for this decision** — is this actually what people who solved this problem do, given our context? A choice that's only survived our own reasoning is not build-ready, however elegant it looks from the inside.
3. **Would more research plausibly move this decision?** Answer honestly. If yes, the value of doing that research outweighs the comfort of declaring it done — so the honest status is *"strong candidate, one check away from ready,"* not *"ready."*
4. **If it is genuinely ready, say so with full force** — *"this is settled: the alternatives were beaten on evidence, further research has diminishing returns, build it."* Being decisive when the work is actually done matters as much as staying open while it isn't. Don't hedge a finished decision, and don't rush an open one.

The test in one line: **"ready to build" means we ran out of things that would change our mind — not that we ran out of patience.** State, per major decision, which of the two it is, and only the first one clears the gate.

---

## Required Closing — Handoff To The Next Round

**End the understanding document with this block**, so the next iterate round starts by executing it rather than rediscovering the same gaps.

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

- **Specific and executable.** "Look into the library" is not a handoff item. The import-and-introspect one-liner is.
- Every run item names the decision it affects — usually one of the scored option tables above. If it changes no decision, drop it.
- Every metric needs a threshold, or the number arrives and nobody can say whether it's good.
- Answer "does it matter?" honestly. An unknown that changes nothing is safe to carry; say so rather than inflating it.
- **If you could have run it this round, run it now** instead of handing your own homework forward.
- **Carry-forward:** anything from the last handoff still not done and not closed goes back in, marked with how many rounds it's been outstanding. Three rounds outstanding is a finding in itself.

This block replaces the previous round's handoff in the document — it isn't appended below it. The running history of what was asked and closed lives in `<TICKET>-scoring.md`.

**Then tell me in chat.** The document is the memory; the chat is how I follow along. End the reply with the status in `RESEARCH.md` (**Tell Me In Chat**): where the problem stands, what changed and why, what's built, what's open, what's next, and the calls worth my attention.

---

## Before You Hand This Back

- [ ] If the domain's bar was unknown, did I work through `DOMAIN.md` and **derive it from written sources** rather than deferring to an expert?
- [ ] Does every criterion have a **source**, and did I validate that the definition separates known-good from known-bad?
- [ ] Did I give **two numbers** — confidence in the definition of perfect, and the score against it?
- [ ] For every data gap: did I ask whether anyone has that data and what practitioners do without it?
- [ ] Did I tier the work — must be perfect / solid / adequate / out of scope — and say where effort goes?
- [ ] Did I state the **architecture as a shape** and answer the systems-thinking questions: contracts, consumers, data model, catalogs, idempotency, evolution, lineage, vocabulary?
- [ ] Did I apply the **anti-shallow test** to everything I proposed?
- [ ] Is this document readable **cold**, with no reliance on chat history?
- [ ] Does it **open with the problem in prose** — so a human reads the first page and thinks *"yes, that's exactly the problem, and here's all the context, constraints, decisions, and rationale"* — before any table?
- [ ] Is the **ordering clarity-first**: the readable account up top, the tables/ledgers/registers below as the evidence beneath it, not as a substitute for it?
- [ ] For each part I called **ready to build**, did I pass the gate — every approach-changing gap closed or proven un-closable, external validation answered, and honest about whether more research would move the decision?
- [ ] Did I avoid **preemptively declaring "perfect, build it"** while research remained that could overturn or improve it — and, where it *was* genuinely done, did I say **build it** with full force rather than hedging?
- [ ] Did I lay out the **execution gates** with each one's own definition of perfect and exit check — or state explicitly that order doesn't matter here?
- [ ] Did I update the **Settled Questions Register**, including the decisions to *not* do things, each with what would reopen it?
- [ ] Did I state my research queries and land each finding as adopt / extend / take-the-clue / reject / nothing-exists?
- [ ] Is the **Definition of Perfect** near the top of the document, with both tiers and a changelog of what moved?
- [ ] Is the **Scope Profile** present and current, with a `Revisit if` trigger on every N/A?
- [ ] Did I reopen any dimension whose trigger fired this round?
- [ ] Did I report **plan completeness and build completeness**, weighted by importance, and say whether the remaining work is harder?
- [ ] Does every component have a **completion definition** written before it's built?
- [ ] Did I update the **Component Status Ledger**, and state the five gate conditions for anything I promoted to Settled?
- [ ] Did I list the decisions I made for the user, ordered by cost to reverse, and proceed rather than wait?
- [ ] Did I **run everything runnable, measure everything measurable, and try to close every gap** this round — rather than describing what could be checked later?
- [ ] Where knowing required building a piece of something, did I **build that piece**?
- [ ] Did I report what I ran, what it returned, what got closed, and what's genuinely still open and why?
- [ ] Did I open by **executing the last round's handoff** — running, measuring, and closing what it asked for?
- [ ] Is the refinement driven by new evidence, rather than the same knowledge reworded more confidently?
- [ ] Did I end the document with a new handoff block, carrying forward anything still outstanding?
- [ ] Did I update the **same** markdown instead of creating a new version of it?
- [ ] Does the document answer both halves: what the problem is, **and** how we're fixing it?
- [ ] Did I restate the objective and flag any drift from the last round?
- [ ] Did I state every judgement call as a judgement call rather than a fact?
- [ ] Does every meaningful decision have all options laid out, scored, with one winner and the reason it won?
- [ ] Did I keep the rejected options visible so the next iteration can attack the choice?
- [ ] Did I include the boring option — existing tool, simple thing, don't build it — as a real candidate?
- [ ] Could someone write the code from my prose description without asking a follow-up?
- [ ] Did I A/B the close calls with throwaway code and report real numbers instead of arguing?
- [ ] Did I say what my tests **didn't** prove?
- [ ] For each major decision, did I answer **"is this what people actually do, given our context?"** with a source?
- [ ] Where people do something **simpler**, did I treat that as a signal of over-engineering and either adopt it or name the specific contextual reason it wouldn't work?
- [ ] Where **nobody appears to do this**, did I ask what would make a practitioner avoid it — rather than assuming novelty is fine?
- [ ] Did I mark each decision **externally validated / contradicted / no signal found**?
- [ ] Did I research who else has solved this, cite them, and say whether their answer beats ours?
- [ ] Did I research what the **best companies in the world** do, and say whether it applies at *our* scale?
- [ ] Did I **pick the panel out loud** for this class — kept, dropped, why — and use personas to judge, not to supply facts?
- [ ] Did I **walk the workflow** and list what the flow needs that wasn't asked for — dashboard, alert, review step — with the reason, or why it's left out?
- [ ] Did I **build** what I was certain would be built, instead of describing it?
- [ ] Did I **decide instead of ask** — creating the setup the solution needs (accounts, keys, test data) and only escalating a real wall?
- [ ] Do all fifteen lines in `RESEARCH.md` (**The Problem Is Defined When**) have a specific, sourced answer? Is the pre-mortem written, and are the checks for "done" written before the build? If two rounds in a row found no new gap, did I say we're done?
- [ ] Did I end with the **chat status** — where it stands, what changed, what's built, what's open, what's next?
- [ ] Did I answer all four fit questions: must build, should build, could-but-shouldn't, embarrassing-to-include?
- [ ] Did I keep the Valyu key out of every document, prompt, and chat output?
- [ ] Did I label every claim as **Verified / Known / Inferred / Speculation / Unknown**?
- [ ] Is every citation a real link I actually retrieved — no invented sources, statistics, or attributions?
- [ ] Where I didn't know, did I write **"I don't know"** plus what's missing, rather than filling the gap?
- [ ] For every unknown: did I try to close it myself before suggesting we ask a person?
- [ ] Did I verify everything that was verifiable now, and mark the rest as verifiable-only-after-build?
- [ ] Did I keep in mind that this is an assessment given to us with no extra information?
- [ ] Did I ask outright **what is over-engineering or over-complex here**, and answer it with specifics rather than a general reassurance?
- [ ] Did I say **what we need and what we do not need to achieve perfection** — two separate lists — and cut the second one?

---

## Add Your Context Here

Paste any new findings, iteration critiques, or additional context below this line:

```
[PASTE YOUR CONTEXT HERE]
```
