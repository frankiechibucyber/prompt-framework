# Iterate Plan — Score The Understanding

Use this to criticize and score the current **understanding of the problem and the plan to solve it**. Paste it again each round; each paste is the next round, not a restart.

**What we're scoring:** the understanding and the implementation plan, not how much is built. "Not built yet" is never a deduction. Building a piece you're certain of, or one that sharpens the understanding, is encouraged.

---

## Before Anything — Thirty Seconds Of Setup

1. **Re-read, don't remember.** Read `<TICKET>-understanding.md` (Definition of Perfect, Scope Profile, **Settled Facts Ledger**, Settled Questions Register, Component Ledger), the last rounds of `<TICKET>-scoring.md`, the **Index** at the top of `RULES.md` (then the full text only of rules that fire), and the user's explicit instructions so far.
   - **Everything in the ledgers is closed.** Do not re-verify a settled fact (the API key, a connection, a version) or re-argue a settled decision just because the prompt mentions it. A re-verification with no trigger is a failed round (`RESEARCH.md`, **The Settled Facts Ledger**). The round's job is only what is *not* yet in those ledgers.
2. **Gaps are tasks, not stops.** Before any unknown survives this round, try to close it yourself — check the code, run it, measure it, use the access you have (`RESEARCH.md`, **A Gap Is A Task, Not A Stop**). What's left gets classified: **Closed** (with evidence), **Closable** (the exact probe, done next), or **Human-only** (drafted question + your hypothesis). "I don't know" with nothing tried is a failed round. And unclosable gaps become labelled assumptions with flip conditions — the score is "100 given these assumptions," never capped at 80 because some items need a human.
3. **Is the doc honest?** Check that the main sections match the doc's own changelog. A changelog that says "rebalanced" while the body still describes the old version is a gap. So is any section the 04 template requires that's missing, such as the fifteen definition lines. If an earlier scoring round edited the plan instead of critiquing it, flag that too.
4. **Step 0.** Execute **every open handoff item**, not just the newest block. Items carried forward from older rounds count, and anything open for three rounds is a finding (`WORKFLOW.md`, **The Handoff Between Rounds**). Open with *"Gaps closed since last round."*
5. **Re-measure what was only inferred.** Every number the last round inferred or estimated gets measured now. State the method (for a talk, count only the spoken words, with stage directions stripped). **If anything can be run, no score until at least one command and its real output appear in this round.** If the deliverable is pure reasoning with nothing to run, the score is earned by reasoning (see **100 Is Reachable** below).
6. **This Round's Job.** Write four lines: class, gap, work, not this round (`RESEARCH.md`). The work list says which checks below to run. Settled questions and N/A dimensions get one line, not a re-argument. Research and personas follow the depth dial: at **Stop**, skip Valyu. Reuse the earlier panel unless the open decision changed.

---

## The Prompt

Iterate this plan. Go over where we're making a best guess. Go over every choice we're making and reassess it: is it the best plan, with a confidence score, and what are the suggestions for improvement?

This is to show **understanding**, check for places we may be missing context or misunderstanding things, and reassess our assumptions. Make sure you're reading and rereading for context, looking for the relevant files with rationale, and giving detailed suggestions for improvement.

Look for where there are multiple approaches, and where we can discern the best choice ourselves. Look for where we can make a choice and give our thought process later. **What would the strongest expert for this problem do?**

Be inquisitive and curious. Check for information elsewhere to infer things when the rationale is strong. If something doesn't make sense to you, question yourself.

**Do not hallucinate.** Say what you don't know, and say what we have to run to find out. Look for the really smart features that align with the objective, and for the ones that aren't smart and need correcting.

Give a clear score out of 100%.

Check the files, run tests, validate as much as possible. Become an expert detective. Connect programmatically to whatever this environment has: MCPs where they lose nothing, CLIs, APIs, the browser. Install what you need. If programmatic access genuinely isn't there but a logged-in session is, use that, but confirm the first with certainty.

Be decisive. Say what you know, what you don't, and where you're making a decision with rationale, and always consider both arguments. Validate every unknown flagged last round; put on your detective hat. If your clue is strong enough that the expert would decide and explain later, **make the decision and go ahead.**

If there are blockers you can find a way around, find them: a test environment, a stand-in tool, a workaround that's ready to flip on when access lands. Tell me only about blockers that actually stop the work, with your confidence.

Consider every number we've put — page sizes, limits, batch sizes, timeouts, retries. Are they right? Is there a more dynamic strategy? **Is what we're doing the best way given the context?**

### Smart Assessment

Spend real time looking for easier, smarter ways to do what we're doing, if they exist. Someone asks "do you know this module already has that property?" and you realise you rebuilt it. I don't want any "why didn't you just do the smarter thing" moments. There may be no improvement, so say that, and what you checked. Keep every improvement in line with what was asked and the constraints. Only improve the quality of the answer. Use the browser and Valyu, search like an expert, and validate against the docs. If something can be made configurable, that's usually the better way, because it makes it dynamic.

For the verifications you can actually run, run them now so the score is based on information, not belief. Think about what you don't know and whether it even matters. Map everything back to what was asked so every request is handled.

---

### 100 Is Reachable — But Is It A Real 100?

We can get to 100. The iterate ↔ implement loop exists to drive the work to a genuine 100 by reasoning, before and without running anything. For a plan, a spec, an architecture, a proof, or an interview answer where you can't run the grader, the reasoning artifact *is* the deliverable, and converging it to 100 is the design working. Don't cap the score at 80 because nothing has been run, and don't judge a reasoning deliverable as if it were a run-it-and-measure product. That's the mistake we keep making.

The ceiling isn't the problem. **Calibration is.** The question isn't "can the loop reach 100?" but "when it says 100, is it a real 100?" Before you write 100, check:

- **Every requirement and every Definition of Perfect criterion is met**, each with the evidence or the reasoning that shows it, and nothing is still a gap.
- **A hostile expert can't break it.** Have the strongest critic for this domain attack it; 100 means they found nothing that would change the answer.
- **Nothing is assumed that could be checked.** If something *can* be run, measured, or verified this round, do it — a run beats an argument. If it can't, the reasoning has to be complete enough to stand in for it.
- **The number didn't move just because the round happened.** Name what changed since the last score. No new evidence, no new points.

If any of these fails, it isn't 100 — say exactly what's missing and close it. If all pass, say 100 and mean it.

## The Checks To Pick From

These are in `WORKFLOW.md`, **The Checks**. Run the ones on this round's work list, and go deep on those rather than skimming all of them.

| Usually every round | When the gap calls for it |
|---|---|
| C1 Scoring Rule · C2 Gap To 100 · C4 Run It · **C18 Suggest + take next step** · **C20 No skimming (coverage ledger)** | C3 Restate (when something moved) · C5 Buildability · C6 Systems / Anti-shallow · **C19 Choose the stack** · C7 Gates · C8 Definition of Perfect · C9 Built components · C10 Research · C11 Perfect-fit · C12 Tala · C13 Smart Assessment (Go deep) · **C16 Challenge The Frame (round 1 and every plateau)** · **C17 Documents the problem needs** · C15 Rules |

Also from `RESEARCH.md`: the fifteen definition lines in **The Problem Is Defined When Every Line Here Has An Answer** (any blank line is a gap; if the doc has no such section, that's the first gap), **Walk The Workflow**, **Act, Don't Ask**, **Build When You're Certain**, personas chosen for this class, and **Mistakes That Keep Happening**.

---

## Where This Goes

Append a round at the top of `<TICKET>-scoring.md`, and never edit earlier rounds. Include: the round, date, and score with per-dimension breakdown and change since last round; gaps closed since last round; what you ran and its real output; decisions attacked and whether they survived; what's still open and whether it matters; reversals and the evidence for each; **"Frames entered this round: none / <name>"** (two "none" in a row fires C16); and the handoff. **Don't edit the understanding doc from here.** That belongs to 04 and 05.

## Close The Round

1. **Handoff** — what to do next, what to run, what to measure, what's unknown (`WORKFLOW.md` format). Nothing you could have run this round goes in it.
2. **Stop rule** — if every definition line is answered and this round found no new gap for the second time running, say we're done and move to 05.
3. **Chat status** — where it stands, what changed, what's built, what's open, the calls worth my attention, and the ceiling line (`RESEARCH.md`, **Tell Me In Chat**).
4. **Next step, and take it** — re-read the files, name the step the gap needs and why, then run it (`RESEARCH.md`, **Suggest The Next Step, Then Take It**). Don't wait to be driven. Flag any domain this round surfaced that needs its own document — a user flow, PRD, TRD, UI map (C17).

**Self-check:** Did I run Step 0? Did I do only this round's work? Did I check every number live this turn? Did I re-read the user's instructions? Did I decide rather than ask? Does every gap have an executable closer?

---

## Add Your Context Here

```
[PASTE THE TICKET AGAIN, PLUS ANY NEW INFORMATION OR FINDINGS]
```
