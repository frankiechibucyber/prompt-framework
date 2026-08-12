# Defining Perfect In A Domain You Don't Know

Some problems come with a known bar. A backfill either moved every row or it didn't. A parser either handles the format or it doesn't. You can define perfect on day one because you already know what good means.

Other problems don't work that way. A regulatory submission, a clinical validation, a compliance filing, a scientific writeup, a domain-specific model — these have a real bar, defined by people who do this professionally, and **we don't know it yet.** The loop goes in circles because every round is measuring against a definition of perfect that nobody has established.

This file is how you establish it. Read it whenever the honest answer to *"what does perfect look like here?"* is *"I don't actually know."*

---

## The Trap — "Ask A Domain Expert"

The reflex is to write *"this requires domain expertise — we should consult a regulatory specialist."* That sentence feels responsible. It is usually an escape hatch, and it stops the work.

**Experience is mostly just knowing what to do and how to do it — and in any established domain, that has been written down somewhere.** Fields with real stakes generate enormous quantities of written rules: statutes, standards, guidance documents, acceptance checklists, review criteria, rubrics, published decisions, rejection notices, practitioner war stories, certification syllabi, textbooks. The expert you want to consult learned it from those artifacts and from repetition.

So the default is: **go find the rules.** Reconstruct the expertise from what the domain has published about itself. Escalate to a human only when you can name the specific thing that exists nowhere in the written record — and even then, keep working with a labelled assumption rather than stopping.

This is not "pretend to be an expert." It's "the standards are public, go read them, and be honest about your confidence."

---

## The Artifact Ladder — Where The Rules Actually Live

Search in roughly this order. Higher rungs are more binding and more specific.

1. **Binding rules** — the regulation, statute, standard, or spec itself. Non-negotiable requirements. This is the floor: fail here and nothing else matters.
2. **Acceptance and screening checklists** — what a reviewer literally checks before accepting a submission at all. Enormously high signal, because it *is* the bar, written by the people applying it. If a domain publishes a refuse-to-accept or completeness checklist, that document is close to a definition of done.
3. **Official guidance and review criteria** — how the body interprets its own rules, what evidence it expects, what it considers sufficient.
4. **Accepted precedents** — real examples that passed. Summaries of approved submissions, published filings, reference implementations. These show the *actual* achieved bar, which is often lower and more specific than the aspirational one.
5. **Rejections and failures** — the single highest-signal source for what perfect means, because they name the gap explicitly. Rejection letters, deficiency notices, retraction notes, postmortems, "why our submission failed" writeups. **Perfect is largely the absence of the things that get rejected.**
6. **Practitioner accounts** — consultants, specialists, and teams describing what they actually do, what tripped them up, what they wish they'd known.
7. **Textbooks, certification syllabi, and training material** — the structured version of the expertise. A certification syllabus is a map of what the field considers necessary knowledge, which is a map of what it considers necessary work.
8. **Community norms** — forums, professional groups, conference talks. Weakest rung, but shows what practitioners argue about, which tells you where the genuine judgement calls are.

Use Valyu and the browser for all of it (see `RESEARCH.md`, and the citation-integrity rules apply — never invent a standard, a document number, a checklist item, or a precedent).

**Distinguish the mandatory from the customary.** Both matter, and confusing them is expensive in both directions: treating a convention as binding wastes effort, and treating a requirement as optional fails outright. Label each criterion as *required by rule*, *expected by convention*, or *quality differentiator*.

---

## Build The Expert Persona From Research, Not From Nothing

Once you have the artifacts, construct the persona and criticize through it — as described in `RESEARCH.md`, but here the persona must be **grounded in what you found**, not in a general impression of what such a person might think.

- **Name the role precisely.** Not "a healthcare expert" but "a reviewer applying this specific screening checklist" or "a consultant who prepares these submissions."
- **Give the persona its sources.** Its criticisms should trace back to a document you actually read. *"A reviewer would reject this because criterion 4 of the acceptance checklist requires X"* is a real critique. *"A reviewer would probably want more detail"* is noise.
- **Use several personas, because their bars differ.** The one who screens for completeness, the one who evaluates substance, the one who has to maintain this afterwards, and the competitor who wants to find its weakness. A submission can pass one and fail another.
- **Label the persona's confidence** like any other claim: Verified (traced to a document), Inferred (reasoned from several sources), or Speculation (this is what such a person might plausibly think). Speculation from a persona is still speculation, and it must not be load-bearing.

---

## Derive The Definition Of Perfect From Precedent

Now convert research into criteria. For each one, record: the criterion, **the source it came from**, whether it's required or customary, how we'd know it's met, and our confidence.

| Criterion | Source | Required / Customary / Differentiator | How we know it's met | Confidence |
|---|---|---|---|---|

Three passes to get this right:

1. **Floor** — what must be true or the thing is rejected outright. Comes from the binding rules and screening checklists.
2. **Achieved bar** — what real accepted examples actually did. This is what "good enough in practice" looks like, and it is frequently more modest than the aspirational reading of the rules. Anchoring here prevents the spiral where we chase a standard nobody actually meets.
3. **Differentiators** — what separates a submission that sails through from one that survives. Usually clarity, traceability, and pre-empting the reviewer's obvious questions rather than additional substance.

**Every criterion needs a source.** A criterion with no source is something we invented, and inventing criteria is exactly how a project ends up going in circles — you can never satisfy a bar that has no external referent, because nothing tells you when you've met it.

---

## Incomplete Data — Ask What Practitioners Actually Do

The most expensive failure mode in an unfamiliar domain is assuming that missing data is *our* problem. Often it's everyone's problem, and the field has a standard answer.

Ask, in this order:

1. **Does anyone have this data?** If the ideal input doesn't exist for anyone, the bar cannot require it. Establishing that is a major finding — it collapses a whole branch of worry.
2. **What do practitioners do when they don't have it?** Fields with chronic data gaps develop accepted workarounds: recognized proxies, bracketing and sensitivity analysis, conservative assumptions, declared limitations sections, bench or simulated evidence standing in for the real thing, comparison against a reference case. **Find the accepted workaround before inventing one.** An accepted workaround is worth more than a clever novel one, because it's already legible to whoever evaluates it.
3. **Is the gap fatal, or is it a declared limitation?** In many domains, an explicitly stated and justified limitation is acceptable — sometimes expected — while the same gap unstated is disqualifying. **The same missing data can be fine or fatal depending entirely on whether you named it.** That's often the cheapest quality win available.
4. **What's the minimum evidence that has actually been accepted?** Precedent tells you the real threshold, not the theoretical one.
5. **Can we get a defensible substitute?** A smaller sample, an adjacent dataset, a synthetic set with stated caveats, a narrower claim that the available data does support. **Narrowing the claim to match the evidence is a legitimate and often optimal move** — and it's frequently better than weakening the evidence standard to match an ambitious claim.

Then state plainly: here is the gap, here is what the field does about it, here is what we're doing, here is the residual risk.

---

## Does This Even Need To Be Perfect?

Not every part needs the top bar, and treating everything as critical is how a project stalls. Tier explicitly:

- **Must be perfect** — the thing gets rejected, or someone gets hurt, if this is wrong. Regulated claims, safety arguments, statutory requirements, correctness of the central result.
- **Must be solid** — needs to be right and defensible, but doesn't need to be exemplary.
- **Must be adequate** — needs to exist and not be wrong. Extra investment here returns nothing.
- **Explicitly out of scope** — named, with the reason.

For each tier, say what evidence level it demands. **Then spend accordingly** — see the effort-allocation rule in the iterate prompts. Uniform effort across unequal stakes is the most common way a project runs out of time with the important part unfinished.

---

## Validate The Measure Of Perfect Itself

This is the one that actually breaks the circling, and it's the question people never ask: **how do we know our definition of perfect is the right definition?**

A wrong bar is worse than no bar, because it produces confident scores that mean nothing, and you can iterate against it indefinitely while getting no closer to a good outcome.

Every round, check the definition itself:

- **Where did each criterion come from?** Anything without a source is suspect. Say so.
- **Would a practitioner recognize this as the real bar?** Or would they say we've measured something adjacent that's easier to measure? Measurable-but-adjacent is the classic failure: optimizing the proxy while the real criterion drifts.
- **Does it correlate with actual outcomes?** Do the accepted precedents score well under our definition, and the rejected ones badly? **If our metric can't separate known-good from known-bad examples, our metric is wrong.** This is the single strongest test available, and it's usually runnable — score a few real precedents against your own rubric and see what happens.
- **Is anything in it a leftover from a different context?** Criteria imported from a domain we know better, applied where they don't belong.
- **Is anything unmeasurable?** "Robust," "well-validated," and "thorough" aren't criteria until there's a check attached.
- **What would falsify it?** Name the observation that would tell us the definition is wrong. A definition of perfect that can't be wrong isn't a definition, it's a mood.
- **Has it stopped moving?** A definition that changed a lot this round means understanding is still forming and any score is provisional. A stable definition plus rising scores is real convergence. **Score climbing against a still-moving definition is the specific illusion to watch for.**

Then report **two** scores, because collapsing them hides the problem:

1. **Confidence in the definition of perfect** (out of 100) — how sure are we that this is the right bar, and on what evidence?
2. **Score against that definition** (out of 100) — how well does the current solution meet it?

Scoring 90 against a definition we're 40% confident in is not a 90. Saying both numbers out loud is what stops that from feeling like progress.

---

## Score The Understanding Out Of 100%

In an unfamiliar domain, understanding is the deliverable for a long time — so score it directly, with the reasoning:

- Do we know what the domain requires, sourced to real documents?
- Do we know what accepted examples look like?
- Do we know the common rejection reasons?
- Do we know how practitioners handle the data gaps we have?
- Do we know which parts must be perfect and which must merely be adequate?
- Do we know how we'd validate our own measure of perfect?

Low scores here are useful. They point at exactly which artifact to go find next, which becomes the handoff for the next round.
