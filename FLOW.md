# The Ideal Flow — From Problem To Perfect, In Order

This is how the framework is supposed to work end to end: the path a ticket takes, what happens at each stage, and where each behavior is defined. It is the map, not the territory — every stage points at the file that owns the detail. If an agent (or a human) does these stages in this order, with the gates between them, the output is a real 100 instead of a confident 80.

The spine:

```text
RECEIVE → UNDERSTAND to 100 → RESEARCH (Valyu) → DISTILL across domains
→ DECIDE → PLAN → EXECUTE → SCORE/repair loop → CLOSE and bank
UNDERSTANDING_COMPLETE gates EXECUTION. Nothing skips it.
```

---

## 0. Setup — Read Before Anything

New chat: paste `00-agent-bootstrap.md` (autonomous) or `01-primer.md` (manual), then `02` with the ticket. The agent reads `RESEARCH.md`, `WORKFLOW.md`, the `RULES.md` index, and `EXPERIENCE.md` if this company has one. Joining a company rather than solving one ticket: start at `10-onboarding-orchestrator.md` instead, get access through `11`, then return here per ticket.

## 1. Receive The Problem (02)

**Size the loop to the problem first.** Not every ticket deserves the full spine, and the framework should say so out loud:

| Depth | Signal | Route |
|---|---|---|
| Shallow | One-line fix, known file, known cause | Straight to execution (06); understanding is a paragraph, not a phase |
| Standard | A normal ticket with a clear acceptance criterion | 02 → gate → 05 → 06 → 07 |
| Deep | Ambiguous, high-stakes, unfamiliar domain, or "get this perfect" | The full spine below, from 01/00 |

Whichever depth, the agent names it and why before starting — and a shallow ticket that keeps growing gets promoted honestly.

Classify before solving. Name the class (engineering, data, product, writing, research, operations), because the class decides what "perfect" means and which checks fire. Restate the real objective — the outcome the user wants, not the literal instruction (`RULES.md` R078). Produce the first `<TICKET>-understanding.md`.

**Do not write a detailed implementation plan here.** This phase may run *understanding probes* — disposable, reversible checks that answer a decision-changing question — but that is not production execution.

## 2. Understand To 100 (03 ↔ 04)

The loop that most processes skip and this one exists for. Problem understanding is done at **100, and 100 is reachable by reasoning** — you are demonstrating that you understand the problem fully, not that you've built something.

Understanding is 100 when **all fifteen definition lines have specific, sourced answers** (`RESEARCH.md`, *The Problem Is Defined When Every Line Here Has An Answer*): the real goal, who, non-goals, constraints, inputs and their real shape, the workflow walked end to end, options compared, pre-mortem, reversibility, how it's proven, the plan, assumptions with confidence labels, harm, conflicting evidence, budget.

The three legal endings to this phase:

- "I understand this fully, and here are the questions only a human can answer" (skeptic-reviewed, `10`).
- "I understand this fully, no questions needed."
- "I understand this fully, and here is what I **ran** to get here."

The illegal ending: "I need to run X to understand" left undone. If running something would change the understanding, **run it now** — measure the data shape, reproduce the bug, introspect the library. That is understanding work, and it belongs in this phase. What does *not* belong here: building the solution. The distinction that matters — running to **decide** the plan is understanding; running to **build** the thing is execution.

Iterate 03 (critique, score, gap-to-100) against 04 (rewrite understanding) until the stop rule: two rounds with no new gap, all lines answered, every remaining assumption labelled and cheap to reverse. Then publish the **UNDERSTANDING_COMPLETE gate** (`WORKFLOW.md`) — a hard phase gate, not a vibe. No PLAN or IMPLEMENT before it.

**Be decisive throughout.** Every open choice gets a decision with a confidence label (Specified / Runtime-verified / Inferred / Unknown) and what would flip it. "Could go either way" with no investigation is a deduction; so is asking the user something you could have found (`RESEARCH.md`, *Act, Don't Ask*).

## 3. Research — Valyu, Aimed At The Right Queries

Key at `.env` (`VALYU_API_KEY`), loaded by reference, never printed (`RESEARCH.md`, *The Research Tool*). Research is aimed, not ambient. The query set, in order:

1. **Best practices for this specific problem** — "X at N scale with Y constraint," not "how to handle X."
2. **People who hit this exact problem** — the engineering write-up, the GitHub issue documenting the real limitation, the postmortem. What did they do, what did they abandon, why.
3. **What perfect looks like for this problem class** — the accepted bar, scoring criteria, known-good and known-bad examples.
4. **What the best companies in the world do** for this mechanism — their blogs and talks, as a *floor*, not a ceiling: where their answer has a gap this context hits, design past it with rationale; where it doesn't, adopt it happily.

Citation integrity is non-negotiable: read the source, quote what it says, never invent one.

## 4. Distill — Leave The Domain To Find The Answer

The frame-jump stage (`RESEARCH.md`, *Distill, Then Leave The Industry*; *Abstract And Transpose*).

1. **Distill the problem to its engineering mechanism** — strip the domain nouns until only the objective function remains. "Search that ranks books a member will finish" becomes "retrieve and rank items by a sparse behavioral signal under a cold-start constraint."
2. **Search the unrelated fields that own that mechanism** — by name. A domain search returns the domain's players; the mechanism search returns the frame-jump (the book-search answer may live in eBay listing search, a parts catalog, a library system).
3. **Come back and translate.** What does their solution become in this domain, at this scale, with these constraints? Adopt, adapt, or deliberately reject — with the reason recorded.

If every source is from the same category, the distillation didn't happen, and "nothing better exists" is not yet a legal claim.

## 5. Decide — Options Scored, Winner Defended

Every material choice: at least the boring baseline and the best alternative, scored against what matters *here*, with the winner defended and the flip condition named. Reverse-expensive decisions get an independent second opinion (a genuinely fresh context — a resumed reviewer is continued review). Choose the stack deliberately (`C19`): survey data structures, algorithms, libraries, services; pick the smartest *combination*; say how each part plugs into the whole.

## 6. Plan (05)

The UNDERSTANDING_COMPLETE gate is the hard entry — absent, return to 02/03/04. Produce the implementation plan and the documents this problem's domains need (`C17`): PRD/user flows/UI map for product, TRD/ADR/API contract/data model for engineering, eval plan for ML, runbook for ops. Every justified deliverable gets **one canonical path** in the Artifact Registry — improved in place, never `-v2`. The plan names what proves each step, written before building, so "done" can't be declared early. Build for the likely future at the existing seam (the Tala rule, `C12`): configurable where variation is coming, no one-off hacks, no speculative knobs.

## 7. Execute (06 ↔ 05, code via 08)

- **Check the proven way first** (`RESEARCH.md`): before running anything uncertain, look up how the world-class do this exact thing and confirm the facts it depends on. Execute once on the checked way. Guessing a variable and troubleshooting by trial and error is the named failure.
- **Build when certain:** a component marked Settled gets built even while others are still Researching (Component Ledger: Researching → Settled → Built → Verified).
- **Run things properly — no skimming** (`C20`): commands run to completion and their output is actually read; coverage of any body of material is proven with the enumeration ledger (fully read / partially read with ranges / excluded with reason), never claimed with adjectives.
- **Failure discipline:** failure 1 → preserve the error, test one justified correction; failure 2 of the same approach → stop, research the proven alternative, change method. No third tweak.
- **Compare at every step** in judged code (08): each routine, lookup, and structure gets the comparison, not just the architecture.

## 8. Score And Repair (03 / 06 / SCORE)

Critique cites **stable Finding IDs against artifact + section**; builders close findings with evidence at the canonical path; after the baseline, review **the delta** (changed sections + dependents). One underlying defect is deducted once. Empty rounds are not required — convergence is closed findings, green checks, no decision-changing Unknown, one relevant review of the current revision.

**When the score says 100, it must be a real 100:** every criterion met with evidence, a hostile expert finds nothing, nothing assumed that could have been checked, and the lost points reconcile to zero. Below 100, the score states Improvable or Blocked — never At ceiling against an unmet 100 target. **The round never ends with a suggestion it could have executed** (`C18`): re-read the files, name the next step the gap needs, take it.

## 9. Close And Bank (09 → EXPERIENCE.md)

Every closure — shipped, partial, blocked, abandoned — runs `09-harvest-experience.md`: what this ticket taught about *this system* goes to `EXPERIENCE.md` (challenges with their why and verdict, standards observed, WSJF-ranked proactive backlog, ticket log); what it taught about *thinking anywhere* becomes a question in `RULES.md`. PR comments route by what they change (`16`): goal/scope → back to 03/04; implementation only → 06/05. Meetings feed `12`; manager communication is always a draft (`14`) — the human sends.

---

## The Anti-Patterns This Flow Exists To Kill

| Failure | Where it's killed |
|---|---|
| Skimming, then claiming coverage | `C20`, R097, coverage ledger |
| Guessing then troubleshooting | *Check The Proven Way First*, R092 |
| Capping at 80 "because nothing ran" | *100 Is Reachable*, understanding probes |
| Claiming 100 that isn't real | Score reconciliation, completion gates |
| Stopping to ask which prompt to run | `C18`, the stop-hook |
| Redoing settled work on a re-pasted prompt | Settled Facts Ledger, R079 |
| Duplicate docs, repeated rereads, double deductions | Artifact Registry, stable Finding IDs, delta review |
| Dumb suggestions on day one | `10`: context first, skeptic-reviewed questions |
| AI-sounding commits and messages | `14`: brief, human, draft-only |
