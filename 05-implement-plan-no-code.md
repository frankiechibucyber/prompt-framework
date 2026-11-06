# Implement Plan (No Code)

Use this prompt when your understanding is solid and you are ready to create a detailed implementation plan. You are still not writing code. You are creating a plan so detailed that anyone could follow it.

---

**Hard entry gate:** planning requires a passed `UNDERSTANDING_COMPLETE` gate in the understanding doc (or an explicit user instruction to plan anyway). If absent, return to 02/03/04 until understanding converges.

## Step 0 — Close The Last Round's Gaps First

**Do this before you write the plan.**

If a **Handoff To The Next Round** block exists (in `<TICKET>-scoring.md` or `<TICKET>-understanding.md`, whichever was written last), it is your opening instruction set:

1. **Run everything** under "What we should run." Report the actual command and its real output.
2. **Measure everything** under "What we should measure." Report the numbers against their thresholds.
3. **Close every unknown you can** before planning around it. A plan built on an unknown you could have closed in two minutes is a plan with a hole in it.
4. **Report what you skipped and why.**

Then write the plan with that evidence in hand.

---

## Before The Plan

**Check the proven way before you build — don't guess then troubleshoot.** Before writing any step you're not certain about, look up how the world-class implement this exact thing (docs, known issues, best-practice write-ups) and confirm the facts it depends on — the API, the parameter names, the data shape, the version. The plan should pick the proven way on evidence, not the first thing that comes to mind (`RESEARCH.md`, **Check The Proven Way First**). "Oh, that's the wrong variable" at build time means the plan guessed.

## The Prompt

IMPLEMENT PLAN CURSOR (NO CODE)

IMPLEMENT PLAN (NO CODE):

Please please can you implement the plan now? So what this plan is is that we're not actually writing any code but we are reading it and actually not hallucinating things. We're looking at what is there, we're looking at potential strategies, whereas every single thing that is in the problem statement, we've understood. We're looking at different ways to solve the same thing and then coming up with one decisive option. So, we can score each of the options for each particular task as we go through it, and then basically say, Okay, this is the best one to do it. But the point is, we're coming up with a plan. And that plan is something that when it's done, it should be able to be followed and implemented and be perfect. But it's not based on guesses. You should read the entire code base each time. You should understand the files. You should understand the suggestions. And then give me that plan for implementation with all the features, the rationale for the context that we've given, connecting back to the problem statements, connecting that back to the fact that we're not trying to over engineer, but we're trying to have really smart features.

We should have a section for really smart features that most people wouldn't think about that add value to this. It shouldn't be over engineered. It shouldn't be nitpicky. Make sure that you're not writing code, please, at this point. We're coming up with a very, very detailed North Star plan to follow.

NO NEW MD FILES. Write this into the understanding doc.

The plan includes **the setup it needs**: accounts, keys, environments, test data, and how many of each, as steps the agent performs, not questions for me (`RESEARCH.md`, **Act, Don't Ask**). It includes **the workflow**: every step a user or operator takes, end to end, including the additions the flow needs, such as a dashboard, an alert, or a review step. It includes **how done is proven**, written before anything is built: the tests, checks, or evals for each step. And it includes **what to watch after it ships**, and the signal that means rolling back.

Now give me the plan in as much detail as possible. Every context, every rationale should be there. This is what we're going to be implementing. Just give me the last no code plan in as much detail as possible, please.

Also also make sure you identify places where we have to basically run something to get some information that will now decide on how we move forward. If there are anything like that, if there aren't, it's fine. But make sure you identify that if there are places we need to run. And that now kind of is important for context on the next steps to follow on how we implement certain other steps.

This should create the plan that will solve everything fully and completely. Run verifications and validations to be sure. Search for all tools, techniques, strategies, modules, and anything else out there to look for the smartest possible plan.

Plan the **system**, not a pile of steps. State the architecture as a shape first — the components and the data flowing between them — then each component's internals. For every part: what it promises the others, how its output will be consumed and by whom, the data format and structure with keys and units and identity semantics, whether a set of things wants to be a catalog or registry or YAML rather than scattered through code, whether every step is idempotent and safe to re-run, what's configurable versus constant, and what breaks when a field or rule changes later. **An output designed without knowing its consumer is usually the wrong shape**, and a wrong data model means every consumer carries a workaround forever.

Include the **code structure** in the plan: the directory layout and why it's split that way, the naming vocabulary (matching the domain terms in the understanding doc), and where comments are needed — comments that record **why**, the constraint or tradeoff or non-obvious reason a reader can't recover from the code itself, never a restatement of what the line does. On a project that grows to thousands of lines this is what makes later change possible. Keep it proportionate: solving the problem correctly matters far more than a tidy tree, so specify the structure and move on.

Respect the **Scope Profile** in the understanding doc — do not plan for dimensions marked N/A there, and don't re-argue them. If something in this planning round fires one of their `Revisit if` triggers, say so and bring the dimension back in.

**Give every component a completion definition**, written now rather than improvised once it looks finished: which requirements it must satisfy, which criteria of the Definition of Perfect apply to it, its exit check if it's a gate, the error paths and edge cases that must be implemented rather than stubbed, and how we confirm it runs clean from scratch. "It runs" is not "it's complete," and the standard for complete has to exist before the thing is built or it will be set to whatever was achieved.

Say **where the effort should go.** Tier the parts — must be perfect, must be solid, must be adequate, out of scope — and allocate accordingly. Uniform effort across unequal stakes is how a project runs out of time with the important part unfinished.

Compare **at every step, not once for the whole thing.** A single scored table at the architecture level settles the shape and leaves every individual step as whatever came out first — one deliberate choice sitting on twenty accidental ones, which is the usual shape of a plan that looks rigorous and is mediocre in the detail. So break the work into its individual executions, and for each separable piece — a parsing routine, a lookup, a join, an aggregation, a query shape, the structure holding intermediate state, the retry strategy — list the real options, **score them out of 100**, pick one, and say why. If two competent engineers would plausibly do it differently, it gets its own comparison. Ask it directly each time: **is there a smarter, shorter but a lot smarter way to do this, or is this already the best?** "Already the best" is a real answer when you checked; not asking is not. And "shorter but smarter" means fewer moving parts because the approach is better, never the same work compressed. Keep it proportionate — a trivial step needs one sentence naming what you rejected, not a table.

For every part of the plan, detail the **what**, the **why**, the **how**, and the **when** — what gets built, the rationale and alternatives, the mechanism in enough detail to code from, and where it sits in the execution order.

Then detail the **execution order and its gates** explicitly. If this problem has prerequisite stages — preprocessing, cleaning, normalization, deduplication, schema alignment, index building — they come first in the plan, with the reason the later stage depends on each one, each gate's own definition of perfect, and the exit check that says the gate passed. Do not jump to the interesting stage (training the model, generating the output, serving the query) and leave the stage that actually determines its quality implicit. If the problem genuinely has no ordering constraints, say so explicitly rather than omitting the section.

Order the plan by the **Component Status Ledger** in the understanding doc. Components marked **Settled** are cleared to build now — plan them first and in full detail, and say explicitly that they're ready to go. Components still marked **Researching** get a research plan, not a build plan; do not write build steps for something whose approach isn't chosen yet. For components already **Built**, the plan is about verifying and improving the real thing rather than describing it again.

Also state the plan against the **Definition of Perfect** in that document: which criteria this plan satisfies, which it doesn't yet, and what would close the gap.

Research this like the expert in the domain would — use Valyu and the browser, and follow `RESEARCH.md` (**This Round's Job**): class first, context detailed to that class, the mechanism searched outside this product category until that's settled, two to four personas who would change the open decision, and a depth dial. Stop when more machinery would be over-engineering. Present a close call instead of burying it. Novel ideas only when the state of the art has a gap this context hits. Say what we must build, what we shouldn't build, and what would be unnecessary here.

---

### 100 Is Reachable — But Is It A Real 100?

We can get to 100. The iterate ↔ implement loop exists to drive the work to a genuine 100 by reasoning, before and without running anything. For a plan, a spec, an architecture, a proof, or an interview answer where you can't run the grader, the reasoning artifact *is* the deliverable, and converging it to 100 is the design working. Don't cap the score at 80 because nothing has been run, and don't judge a reasoning deliverable as if it were a run-it-and-measure product. That's the mistake we keep making.

The ceiling isn't the problem. **Calibration is.** The question isn't "can the loop reach 100?" but "when it says 100, is it a real 100?" Before you write 100, check:

- **Every requirement and every Definition of Perfect criterion is met**, each with the evidence or the reasoning that shows it, and nothing is still a gap.
- **A hostile expert can't break it.** Have the strongest critic for this domain attack it; 100 means they found nothing that would change the answer.
- **Nothing is assumed that could be checked.** If something *can* be run, measured, or verified this round, do it — a run beats an argument. If it can't, the reasoning has to be complete enough to stand in for it.
- **The number didn't move just because the round happened.** Name what changed since the last score. No new evidence, no new points.

If any of these fails, it isn't 100 — say exactly what's missing and close it. If all pass, say 100 and mean it.

## Where This Goes

The plan goes into the ticket's existing understanding document: **`<TICKET>-understanding.md`** — the same file `04` created and has been updating.

- Update that file in place, adding or replacing its implementation-plan section. The problem, the chosen approach, and the plan to build it belong in one continuous document.
- **Do not create a new markdown file.** That is what `NO NEW MD FILES` above means: no new files, no `-plan.md`, no `-v2`, no dated copies. There is one understanding doc per ticket and this writes into it.
- Do not touch `<TICKET>-scoring.md`. That file belongs to `03` and `06`.
- The approach should already be chosen and defended in `04`. This step turns a settled approach into ordered, followable steps — it is not the place to reopen the decision. If you find yourself wanting to reopen it, that's a finding for the next iterate round, so say it explicitly.

---

## Required Closing — Handoff To The Next Round

**End with this block**, so the execution-plan iteration starts by executing it instead of rediscovering the same gaps.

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

This is where the "places where we have to run something to get information that decides how we move forward" instruction in the prompt above lands. Every one of those goes in the run table with the decision it unblocks.

Rules: specific and executable, every run item tied to a decision, every metric given a threshold, "does it matter?" answered honestly, anything you could run now gets run now, and anything still outstanding from the previous handoff carries forward with a count of how many rounds it has been open.

Then end the chat reply with the status (`RESEARCH.md`, **Tell Me In Chat**): where the plan stands, what changed, what's built, what's open, what's next, and the calls worth my attention.
