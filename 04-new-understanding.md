# New Understanding

Use this after iterating to get the refined understanding of the problem **and** how we plan to fix it. By the end, a reader knows what the problem is and exactly how it will be solved. That's precise enough for 03 to attack and for 05 to turn into steps.

Everything goes into **one** file, `<TICKET>-understanding.md`. Create it in round 1, then update it in place. Never a v2.

---

## Before Anything

1. **Re-read** the understanding doc, the last scoring round, `RULES.md`, and the user's explicit instructions.
2. **Step 0.** Execute the last handoff in `<TICKET>-scoring.md`: run, measure, close, and report anything skipped (`WORKFLOW.md`). The refinement must come from new evidence, not from rewording.
3. **This Round's Job** (`RESEARCH.md`): class, gap, work, not this round. Update only the sections the work touches. **But every section must match the changelog.** If an earlier round changed something and the body still describes the old version, fix the body now. If a section from the template below is missing, add it.

---

## The Prompt

I want you to give me the new and improved understanding of the problem, all the context, all the detail. Tell me what is left to definition and how I'm defining it, what is not, and where those lines are. Talk about everything you understand. Talk about where we can go beyond and where we can have really smart suggestions without over-engineering: what are the really smart additions we could be doing here? Give me your full understanding of this problem with all the nuances and context, connect it back to what we're trying to achieve, and restate the problem statement.

There's a tendency to say the things we don't know and then get them later. So if it's something we can get, don't say "ask the manager". Say we don't know it, and either close it now or say exactly where and how we'll search for it next round. Only call something unknowable with a validated reason why no research, investigation or experiment could find it. If we keep hitting the same roadblock, say why it keeps recurring.

Look at the verifications we can run right now, and run them. If a verification is only possible after we build, say so.

Keep updating the same document rather than creating new versions.

Detail the execution plan in the best way possible. For every meaningful decision, give me all the options, score them, and pick the best with the reasoning, so the next iteration can criticise that choice properly. Use words to explain the exact code and how it will be executed. Run verifications and A/Bs, and write throwaway code to be sure. Use Valyu and the browser to find people who faced this same problem and what they did. **Is this what people actually do to solve this problem, given our context?**

**Run everything now. Measure everything now. Close every gap you can. Build what you're certain will be built, and build what tells us the answer.** Don't hand me a document full of things you could have found out this round.

**And keep asking out loud: what here is over-engineering, and what do we need, and not need, to achieve perfection?** The first question prunes. The second stops pruning from turning into under-building. Perfection is exactly the right work and nothing else.

At the end of this I want to understand the problem **and** how we plan on fixing it.

---

## The Document — In This Order

Lead with prose a human can read once and get. The tables come after, as evidence. If a reader has to reverse-engineer the problem from the ledgers, the order is wrong.

**Part 1 — The problem**

1. **The story** — what's broken or missing, who feels it, what it costs, and what the world looks like once it's solved. A few tight paragraphs.
2. **Objective, done, not-solving, constraints** — and if any of these moved since last round, what moved them.
3. **The fifteen definition lines** (`RESEARCH.md`, **The Problem Is Defined When**), each answered and sourced. Any blank line goes on the gap list.
4. **Definition of Perfect** — Done and Perfect tiers, the check for each, and what moved this round. Give two numbers: confidence in the definition, and the score against it (`WORKFLOW.md`; check C8).
5. **Scope Profile** — which dimensions apply, each with a `Revisit if` trigger.
   **Settled Facts Ledger** (near the top) — environment facts verified once: the key, connections, versions, data shape, each with the round it was verified and the trigger that would force a re-check. Never re-verify these without a trigger (`RESEARCH.md`, **The Settled Facts Ledger**).
6. **Progress** — plan completeness and build completeness, weighted by importance, plus whether what's left is harder than what's done.
7. **Component Ledger** — Researching → Settled → Built → Verified. Promote a component only through the gate, and say which gate conditions were met.
8. **The workflow** — walked as its users live it (`RESEARCH.md`, **Walk The Workflow**). Two lists: **what was asked**, and **what I'm adding because the flow needs it**, such as a dashboard, an alert, a review step, or an export, each with a one-line reason. Also list what you left out because it failed the anti-shallow test.
9. **Nuances and where the lines are** — every judgement call, stated as a judgement call.
10. **Unknowns** — what we don't know, whether it matters, how we close it, and when. Anything verifiable now gets verified now.
11. **Decisions I made for you** — ordered by cost to reverse. *"This is my call, here's why, correct me if I'm wrong."* Silence means acceptance, and a question never replaces a decision.
12. **The panel** — the personas chosen for this class, kept and dropped, each criticism in their voice and then answered. Personas judge the plan; facts come from sources and runs.
13. **Rules applied** — which `RULES.md` questions fired and what they found. If this round exposed a mistake, add a new rule.

**Part 2 — How we fix it**

14. **Every decision: the options, scored, one winner.** Keep the rejected options, because 03 can't attack what it can't see.
15. **How the parts fit** — the shape, the contracts, who consumes what, the data model, and what should be configurable (checks C6 and C12).
16. **Execution gates** — the order, each gate's bar, and its exit check (C7).
17. **Settled Questions Register** — each closed question, the evidence that closed it, and what would reopen it.
18. **The exact code, in words** — precise enough to write it from.
19. **Proof** — what you ran, A/B'd, spiked or built this round, and what it proved and didn't (C4 and C5).
20. **External validation** — who solved this, what they chose, and where each finding lands (C10).
21. **Ready to build?** — say "ready", or "not ready: here's the blocker". Don't call it perfect too early.

---

## Close The Round

1. **Handoff** — replace the old block; don't append to it (`WORKFLOW.md` format).
2. **Changelog line** at the top of the doc: the round, the date, and what changed.
3. **Stop rule** — if all fifteen lines are answered and two rounds found no new gap, say so and move to 05.
4. **Chat status** — where it stands, what changed, what's built, what's open, what's next, and the calls worth my attention.

**Self-check:** Did I run Step 0? Is the prose readable before the tables? Did I walk the workflow? Did I choose the panel for this class? Did I build what I was certain of? Did I decide instead of asking? Did I check numbers live? Did I re-read the user's instructions?

---

## Add Your Context Here

```
[PASTE ANY NEW CONTEXT]
```
