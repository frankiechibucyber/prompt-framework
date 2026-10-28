# Iterate Execution — Score The Plan And What's Built

Use this to criticize and score the implementation plan, and anything already built, until the plan is airtight. Paste it again each round; each paste is the next round.

The difference from 03: there, you could reason your way to confidence. **Here you can't. Run it.**

---

## Before Anything

1. **Re-read** the understanding doc (plan, Component Ledger, **Settled Facts Ledger**, Definition of Perfect), the last scoring rounds, the `RULES.md` **Index** (then only the rules that fire), and **the user's explicit instructions**. Re-read them again before any action that touches them. **Everything in the ledgers is closed — don't re-verify a settled fact or re-argue a settled decision because the prompt mentions it** (`RESEARCH.md`, **The Settled Facts Ledger**).
2. **Step 0.** Execute **every open handoff item**, including ones carried from older rounds. Report the real commands and real output (`WORKFLOW.md`). Check that the understanding doc's main sections match its changelog. Re-measure anything the last round only inferred. No score until a command and its output appear this round.
3. **Check live before you say anything about state.** Query the real system, whether that's the bucket, the queue, the process or the log tail, and show the number and the time. Check the project docs before retrying anything that failed (`RESEARCH.md`, **Mistakes That Keep Happening**).
4. **This Round's Job:** class, gap, work, not this round.

---

## The Prompt

Iterate this plan. We're scoring it out of 100%.

This should be an iteration based on real things. Go into the data, read the plans, read the suggestions. Question things, be decisive about some and reanalyze others. Look at the really smart features that are out there, and search for the smartest possible strategies to see whether we're picking them. Refer back to the problem statement for context, read every file you need, and give me the best possible plan, scored out of 100%.

We need a way to verify everything, to understand the logic, and to find any bugs that are keeping us from the objective. We need to connect back to the objective each time, to regain and retain context. We need to confirm with logic and data that this is what it is, not assume and not hallucinate. Then explain that logic trail so it can be contradicted later if we find something to the contrary.

Look at the actual error logs. Make sure we have good logging standards so that when there's an issue we have data to lean on. Reassess things so we're not stuck in a contradiction.

Give very detailed suggestions for improvement, with rationale.

### Smart Assessment

Spend the time looking for an easier, smarter way to do the thing we're actually doing, if one exists. Someone asks "do you know this module already has that property?" and it turns out we recreated it. I don't want any "why didn't you just do the smarter thing." There may be no improvement, so say that, and what you checked. Keep improvements in line with what was asked and the constraints. Only improve the quality. Use every tool: the browser, Valyu, the docs.

Making things configurable and iterable is usually the best way, because it makes them dynamic. Now that we've built and have that context, we're going back into planning: let's plan how to fix these things. It's fine to build more than we first thought of, if we can validate that it's necessary and important.

Give me the new and improved plan. Validate things and run the commands that help. For the verifications you can run now, run them, so the score is based on information.

Be decisive. Say what you know, what you don't, and where you're deciding with rationale, and consider both arguments. Think about what you don't know and whether it matters. Map back to what was initially asked so every request is handled.

### Experts At Every Step

Attack each gap one by one. Before each choice, reassess the state fully, bring in the experts who'd judge that piece, have them score it, then execute — and loop on that piece until it's expert-grade from every perspective, Steve Jobs's included: every dimension examined, nothing left "fine," the details nobody notices treated as though everyone will. Then move to the next piece. Obsessive about quality, not about scope — stop each piece at its contextual ceiling (`RESEARCH.md`, **Effectively Perfect**).

Score what's built on its functionality. How does it map to every requirement? How do we make sure it works on the laptop of whoever reviews it?

---

## The Checks To Pick From

From `WORKFLOW.md`, **The Checks**. Run what this round's gap needs, and go deep.

| Usually every round | When the gap calls for it |
|---|---|
| C1 Scoring · C2 Gap To 100 · C4 Run It · **C14 Execution checks** (ready to build, completeness and stub grep, requirement traceability, reviewer's laptop, logs, contradictions) | C5 Buildability · C6 Systems · C7 Gates, inspected on real output · C8 Definition of Perfect · C9 Built components · C10 Research · C11 Perfect-fit · C12 Tala · C13 Smart Assessment, per step · **C19 Choose the stack** · **C16 Challenge The Frame (every plateau)** · **C17 Documents the problem needs** · **C18 Suggest + take next step** · C15 Rules |

Also from `RESEARCH.md`: the plan covers **the workflow** end to end, **creates the setup it needs** instead of asking, and says **what to watch after it ships**.

---

## Where This Goes

Append to the same `<TICKET>-scoring.md`, marking the round as execution phase. Include the score and its change, what you ran and its output, requirement traceability counts (covered, partial, missing), gaps closed, still open, reversals, and the handoff. **Don't edit the understanding doc from here.** Fixes go through 05.

## Close The Round

1. **Handoff** (`WORKFLOW.md` format).
2. **Done?** All requirements Covered and verified, every Built component passing the completeness audit, and two rounds with no new gap. If so, say so and move to code and docs (08, 07).
3. **Chat status** — where it stands, what changed, what's built, what's open, the calls worth my attention, and the ceiling line.
4. **Next step, and take it** — re-read the files, name the step the gap needs, run it (`RESEARCH.md`, **Suggest The Next Step, Then Take It**). Flag any domain needing its own document (C17).

**Self-check:** Did I check every number live this turn? Did I read the docs before retrying a failure? Did I diagnose every cause before fixing? Did I re-read and follow the user's instructions? Did I avoid lowering the bar on my own? Did I give an ETA and a stall signal for anything long-running?

---

## Add Your Context Here

```
[PASTE NEW FINDINGS, THINGS YOU RAN, OR ADDITIONAL CONTEXT]
```
