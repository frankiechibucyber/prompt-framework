# Rules

Rules this project wrote for itself, from its own mistakes.

When a round exposes a mistake, an incomplete way of thinking, or a gap that shouldn't have been there, the fix isn't just to patch that instance — it's to write a rule so the same class of gap doesn't recur. These rules apply to **every future ticket**, not just the one that produced them.

The Tala lessons in `03-iterate-plan.md` are the origin of this idea: a real failure, turned into a permanent check. This file is where that keeps happening.

---

## The One Thing That Makes A Rule Good Or Bad

**A good rule adds a question. A bad rule removes an option.**

That's the whole test. A rule that forbids an answer permanently narrows what this project can consider, based on one context where that answer happened to be wrong. A rule that adds a question makes us look somewhere we weren't looking, and leaves the conclusion open.

| Handicapping (never write these) | Enabling (write these) |
|---|---|
| "Never use Kubernetes." | "Before choosing infrastructure, ask how this system already deploys things." |
| "Always add Prometheus metrics." | "Ask who will need to know this is progressing, and what they'd need to see." |
| "Don't build custom parsers." | "Before writing a parser, check whether the format has a maintained library." |
| "Use Postgres for everything." | "Ask what access pattern this data actually has before choosing a store." |

The left column looks like experience and is actually scar tissue. It bans the thing that hurt us once, in every future context, including the ones where it's right.

Every rule must make thinking **more complete, more open, and more likely to reach the best answer.** If a rule would make us think *narrower*, it's wrong even when its conclusion happened to be right.

### The Three Tests

Before adding a rule, put it through all three:

1. **Does it add a question or remove an option?** Adding a question is good. Removing an option needs to be rewritten as a question.
2. **Would this rule have been wrong in some other reasonable context?** If yes, it's too specific — find the *question* underneath it that would have been right in both contexts.
3. **Does it make us think wider or narrower?** Wider is the only acceptable answer.

A rule that fails any of these isn't ready. Rewrite it as the question that would have caught the mistake.

---

## Miss Analysis — Explaining The Mistake And How The Prompt Should Have Caught It

When a mistake, bug, or gap is found, fixing it is half the job. The other half is explaining **why the process didn't catch it** and **what to do with the prompt so it can't happen again.** Without that, the framework stays exactly as blind as it was.

Write this whenever something real is caught:

```
### Miss Analysis — <short name>

**The mistake:** what was actually wrong, concretely — the file, the field, the number.

**Cost if it had shipped:** the real consequence, including how hard it would have
been to diagnose in the wild.

**How it was found:** the question, command, or search that surfaced it.

**Why the process missed it:** one of the three below.

**How to use the prompt so this never happens:** the exact question to ask or
instruction to add, phrased so that it would have caught *this specific case*.

**Rule written or sharpened:** R00N.
```

### The Three Reasons A Process Misses Something

Diagnose which one it was, because the fix is different for each:

1. **A check existed, fired, and was answered shallowly.** The question got asked and got a confident, wrong answer. The fix is not a new rule — it's requiring **evidence** for that answer. Most misses are this one, and adding a new rule here makes the pile worse without changing anything.
2. **A check existed but never fired.** Its `Fires when` is too narrow, or it's buried so deep in the prompt that it's skipped in practice. The fix is to widen the trigger or move the check somewhere it will actually be read.
3. **No check existed.** A genuinely new class of gap. The fix is a new rule.

### If A Human Had To Ask The Question, That's The Finding

The most important signal is **who found it.** If a person had to ask *"are we actually ready to build?"* or *"have you verified what other people did?"* and that question immediately turned up a blocker, then the process should have been asking it — not the human.

**Any question a human has to ask twice belongs in the prompt.** Write it down as a rule, in question form, and put it where it fires on its own.

That's the difference between a framework that improves and one that just accumulates text: the human's judgement gets absorbed into the process rather than being re-supplied every round.

## When To Write A Rule

Write one when a round reveals:

- **A mistake** — we got something wrong and it was avoidable.
- **Incomplete thinking** — the reasoning wasn't wrong, it just stopped too early or didn't consider a dimension.
- **A gap that shouldn't have existed** — something obvious in hindsight that nothing in the process prompted us to look at.
- **A repeated near-miss** — the third time you catch the same category of thing manually, the process should be catching it.

Do **not** write a rule for:

- A one-off detail specific to this ticket. That belongs in the ticket's understanding doc.
- Something the existing prompts already cover. Point at the existing rule instead — if it didn't fire, the problem is that it's buried, not that it's missing.
- A preference. Rules come from mistakes, not taste.

**Rule debt is real.** Twenty rules nobody reads is worse than five that fire. When adding, check whether an existing rule should be sharpened instead, and retire the ones that have stopped earning their place. A pile of rules handicaps by volume even when each one is individually enabling.

---

## The Format

```
### R00N — <short name>

**Rule:** the question to ask or check to run, in one line.

**Born from:** the specific mistake or gap. Concrete — a reader should be able to
judge whether the rule actually follows from it.

**Why this makes thinking better:** what it opens up that we weren't seeing.

**Fires when:** the situation where this applies, so it doesn't fire everywhere.

**Not this:** the handicapping version we deliberately avoided writing.

**Retire when:** the condition under which this stops being useful.
```

`Not this` and `Retire when` are the two fields that keep the file honest. The first forces the enabling-versus-restricting choice to be explicit. The second admits that a rule born from one era of a project can outlive its usefulness.

---

## The Rules

### R001 — Ask how the system already does this

**Rule:** Before designing a path for data, deploys, or execution, ask: *how does this already flow in this system?* Then justify any new path against the existing one.

**Born from:** A backfill was built as a direct Cassandra → Python → Snowflake path while the canonical `CDC → MSK → Spark → Iceberg → Snowflake` pipeline already existed and had been verified live. The pipeline was confirmed to exist and then ignored. Cost: a parallel path to maintain, no reuse of existing observability, on-call unfamiliar with it. Scored 50/100 on architecture fit against 98 for the version that routed through the pipeline.

**Why this makes thinking better:** It surfaces reuse that's invisible when you frame the task as "get data from A to B." The answer might still be a new path — but now that's a decision with a rationale rather than an oversight.

**Fires when:** any component moves data, deploys something, or schedules work.

**Not this:** *"Always route through the existing pipeline."* Sometimes the existing pipeline is wrong for the job, and a rule that mandates it would force a bad fit.

**Retire when:** never, probably. This one generalizes.

### R002 — Ask what changes next quarter

**Rule:** For every hardcoded value, ask: *when the objective changes next quarter, does the team flip a knob or rewrite the script?*

**Born from:** Six SMS table names hardcoded into a backfill script, where the obviously-next request is "add four more tables" — which would have required a code change rather than a config change. The generalizable version cost roughly an hour more to build.

**Why this makes thinking better:** It replaces "what does this need to do?" with "what will this be asked to do next?" — which is usually visible if you look, and is where the real cost of a design shows up.

**Fires when:** any value, list, threshold, destination, or rule is written into code.

**Not this:** *"Make everything configurable."* Config for its own sake is its own kind of mess — unused knobs are surface area, and every one has to be documented and tested. The rule is to *ask*, then decide with the cost test: configurable if it's <20% extra effort, or if the extension is >50% likely.

**Retire when:** never. This is the core Tala lesson.

### R003 — Ask whether a command could settle this

**Rule:** Before arguing about a factual claim, ask: *can I turn this into a fact right now with a command, a query, or ten lines of throwaway code?* If yes, run it instead of reasoning about it.

**Born from:** Rate limits designed for a Cassandra backfill without ever running `nodetool tablestats` to learn the actual table sizes, when the cluster was accessible the whole time. The data shape that should have driven the design was one command away.

**Why this makes thinking better:** It converts confident prose into measured fact, and it's usually faster than the argument it replaces. It also tends to surface the thing nobody thought to ask about.

**Fires when:** any claim about data shape, library behaviour, system state, versions, or performance.

**Not this:** *"Verify everything before deciding."* Some things genuinely can't be checked yet, and demanding proof for all of them stalls the work. The rule is to notice what's cheaply checkable and check *that*.

**Retire when:** never.

### R004 — Ask who consumes this and when

**Rule:** Before adding anything to a plan, ask: *which part of the system reads this, at what moment, to do what?* If you can't name the consumer and the moment, you haven't established that it's needed.

**Born from:** Repeatedly proposing components that sounded like good practice — metrics, abstractions, extra artifacts — without being able to say who would use them. The suggestions survived review because "it's good practice" is hard to argue with, and several were pure scope.

**Why this makes thinking better:** It converts "is this good?" into "is this used?", which is answerable. It also improves the things that *do* survive, because knowing the consumer usually changes the shape of the output — an artifact designed without a known reader is generally the wrong shape.

**Fires when:** proposing any new component, artifact, output, metric, or abstraction.

**Not this:** *"Only build what's explicitly requested."* That bans the genuinely smart addition nobody asked for, which is often where the value is. The rule is to *know how it will be used*, not to wait to be told.

**Retire when:** never.

### R005 — Ask whether the measure of success is itself correct

**Rule:** Before scoring against a bar, ask: *where did this bar come from, and can it separate known-good from known-bad?* Score real accepted and rejected examples against your own rubric and see whether it can tell them apart.

**Born from:** Rounds spent iterating a score upward against criteria the project had invented for itself, in a domain where the actual bar was published and never consulted. The score improved while nothing about the real outcome did.

**Why this makes thinking better:** It makes the evaluation criteria a first-class object that can be wrong. Without it, a bad rubric produces confident numbers indefinitely — and a score climbing against a still-moving definition feels exactly like progress.

**Fires when:** any scoring, especially in an unfamiliar domain, and any time a criterion has no source recorded against it.

**Not this:** *"Always use the industry-standard rubric."* Sometimes there isn't one, and sometimes the standard rubric measures the wrong thing for our context. The rule is to *interrogate the bar*, not to outsource it.

**Retire when:** never.

### R006 — Ask whether this dimension applies before evaluating it

**Rule:** Before assessing a dimension, ask: *is this in play for this problem, and did we already establish that with high confidence?* If it's settled as N/A, note it in one line and move on — but check whether anything we learned should reopen it.

**Born from:** Rounds spent re-asking whether an analytics job needed Kubernetes, and whether a one-off script needed Prometheus, when both had been settled with high confidence in an earlier round. Each re-derivation reached the same conclusion, consumed the round, and produced no new information.

**Why this makes thinking better:** It reallocates attention from confirming known answers to attacking open questions. Breadth spent on irrelevant dimensions is depth stolen from relevant ones — and the round that skips four settled dimensions is the round with time to go deep on the one that matters.

**Fires when:** starting any assessment round, especially with a broad checklist-style prompt.

**Not this:** *"Don't evaluate infrastructure on analytics projects."* That bans a dimension by project type, and the day an analytics job needs to run in the cluster the rule is actively wrong. The rule is to check the *scope profile and its revisit triggers*, not to hardcode which dimensions matter for which kind of work.

**Retire when:** never.

### R007 — Read both ends of every contract

**Rule:** For every field that crosses a component boundary, ask: *what does the writer actually put in it, and what does the reader or validator actually assume about it?* Read both sides in the code — don't trust the field name.

**Born from:** A client set `position = serializeReaderAnchor(anchor)` — the whole anchor object as JSON — while the schema on the other side capped `position` at 2000 chars, sized on the reasoning "real CFIs are well under 200 chars; 2000 is generous headroom." That reasoning was correct *about a CFI*, and `position` wasn't a CFI. Two components, each internally consistent, never reconciled. It would have failed only on the books with the richest anchors: a silent, book-dependent failure that's miserable to diagnose live.

**Why this makes thinking better:** Each component reviewed alone looks correct, so no amount of per-component care finds this. The question forces a pairwise reconciliation that nothing else in a normal review does. **The field name is the trap** — it describes intent, not content, and everyone downstream reasons about the name.

**Fires when:** any field, message, or payload crosses a boundary between components, especially where one side validates and the other populates — **and (sharpened 2026-07-26) any document, map, or comment that asserts where a field's value comes from.** A documentation row is a contract claim wearing prose. T28's data map said `readable_now` came from an oracle file; a correction round traced one call path to one sidecar and rewrote it to "euc1/euc2 membership test"; the field actually has three producers (`search.js:13718-13723`) including 201.4M Scribd records set `readable_now = true` unconditionally at `scribdPolicy.js:85`. This rule was available and did not fire, because the row looked like a storage-location question rather than a contract question. The question to ask before writing such a row is not *"which file does this come from?"* but ***"how many places assign this field, and have I read all of them?"*** — which is one `grep` of the field name across the serving path.

**Not this:** *"Always validate at boundaries"* or *"never store JSON in a text column."* Both ban a technique. The failure wasn't the technique, it was that two sides were never read together — a validated boundary with mismatched assumptions on either side fails exactly the same way.

**Retire when:** never.

### R008 — Size limits against the worst case, not the typical case

**Rule:** For any cap, limit, timeout, or buffer, ask: *what is the maximum this can legitimately be?* Construct the maximal case from the producer's own constraints and check it against the limit — don't reason from the typical case.

**Born from:** The same bug. A realistic anchor was 1676 chars and passed with 16% headroom, so the limit looked fine in every ordinary case. The maximal anchor, reconstructed from the producer's own per-field caps, was 4604 chars — 2604 over the limit. "Generous headroom" was measured against the common case, and the failure lived entirely in the tail.

**Sharpened 2026-07-26 — derive the UNIT, not just the quantity.** The fix for the above replaced the guessed 2000 with `sum(producer field caps) + headroom`, which was a real derivation and still wrong, because it counted **characters** while the wire carries their **encoding**. Measured against the real producer: a maximal anchor is 4637 chars of plain text but **8997** once the text fields are quote- or backslash-heavy, because `JSON.stringify` doubles each one — and **23237** with non-whitespace control characters, which expand to a six-character `\u` escape each and genuinely arrive, since the field is fed by OCR'd PDF text extraction. The derivation was right about the quantity and wrong about the unit, so it failed in the tail exactly like the guess it replaced. **So: after computing the maximal input, ask what transformation sits between it and the limit — encoding, escaping, compression, base64, serialization — and derive through that too.**

**Why this makes thinking better:** It converts a limit from a guess into a derivation. Constructing the maximal case is usually a few minutes of reading the producer's field caps, and it either confirms the limit or finds a real bug — never nothing. The unit question then catches the case where the derivation itself was measured in the wrong currency.

**Fires when:** any numeric bound is set: field lengths, batch sizes, timeouts, buffers, page sizes, retry counts. Especially when the value crosses a serialization boundary between where it's capped and where it's checked.

**Not this:** *"Always use generous limits"* or *"never cap anything"* or *"always multiply by 2 for JSON."* Unbounded is its own failure, inflating every limit hides the fact that nobody computed the real bound, and a fixed fudge factor is just a nicer-looking guess. The rule is to *derive* it, in the units the limit is actually enforced in.

**Retire when:** never.

### R009 — Ask what enforces the coupling you just claimed

**Rule:** When you write that two things stay in sync — "update X and this moves with it", "these must match", "mirrors the constant in Y" — ask: *what actually fails if they drift?* If the answer is "a reader notices the comment," the coupling does not exist yet.

**Born from:** The fix for R007/R008 replaced a guessed limit with one derived from the producer's per-field caps, and recorded the caps in the consumer as `ANCHOR_FIELD_CAPS` under the comment *"the cap is now DERIVED from those field caps rather than chosen, so the two files cannot drift apart again. Update readerAnchors.js and this moves with it."* The numbers were hand-copied across a package boundary. Nothing moved with anything: changing `cleanText(progress.cfi, 2000)` to `4000` in the producer left the consumer's `2000` untouched and silent. The comment described an invariant the code did not have — which is the same failure as R007 (two ends never reconciled) wearing the costume of its own fix. A test that imports the real producer and diffs the caps now fails with `cfi: producer caps at 4000, ANCHOR_FIELD_CAPS says 2000`, and was confirmed to fail by actually mutating the producer.

**Why this makes thinking better:** A comment asserting an invariant *feels* like establishing one, and it's the most comfortable place to stop — the reasoning is written down, so the work seems done. The question forces the distinction between documenting an intention and enforcing a constraint, and it usually turns out the enforcement is cheap: importing the other side and asserting, rather than describing. It also catches the specific trap of a fix inheriting the shape of the bug it fixed.

**Fires when:** any comment, doc, or constant asserts that two files, packages, services, schemas, or constants agree — and especially when the claim appears in the fix for a drift bug.

**Not this:** *"Never duplicate a constant"* or *"always share code across package boundaries."* Duplication is sometimes right — a shared package for two numbers can cost more than it saves, and some boundaries should not be crossed by an import at all. The rule is to make the drift **detectable**, whichever way you get there; a test that reads both sides is usually enough and needs no shared dependency.

**Retire when:** never.

### R010 — Ask what the number is a count OF

**Rule:** For every figure in a reference artifact, ask: *what population does this count, measured by what command?* Put the command next to the number. A number whose derivation is not stated cannot be checked, and will eventually be read as a different quantity than the one that was measured.

**Born from:** T28's data/metadata map recorded `all_books_md5.txt (~42.9M)` in a row labelled "catalogue-side masters". 42.9M was not the size of that file — it was `owned_union ∩ catalogue`, the readable intersection. The file holds 57,631,531 records. Both numbers were correct measurements; one was filed under the other's label, and stayed there through a dedicated correction round because the correction checked which *file* the row named and never asked what the *number* counted. Anyone computing book coverage from that row gets 100.4%; the truth is 74.7%. Separately, the same map's MariaDB figures were InnoDB `information_schema.table_rows` estimates — a count of an estimator's sample, measured at −4.24% / −5.40% / −3.03% against real `COUNT(*)` on three tables, and fluctuating by 10 rows between two runs minutes apart — presented in the same visual form as exact counts. The gate written to keep the map honest re-read the same estimator and reported "reproduces exactly," which proved the estimator was stable and nothing about whether the numbers were right.

**Why this makes thinking better:** it separates "is this number right?" from "is this number the thing the label says?" — two different failures that look identical on the page. Verifying a source's identity feels like verifying its content and is not. Attaching the derivation makes the distinction unavoidable, costs one column, and turns an unstated estimate into a declared limitation.

**Fires when:** writing or reviewing any figure in a doc, dashboard, map, or report that another decision will be made from — especially a figure used as a denominator, and especially where a nearby number was measured over a different population.

**Not this:** *"Never use estimates"* or *"always run COUNT(*)"*. Estimates are often the right call — `COUNT(*)` on a 153M-row table is minutes and usually not worth it. The failure was not the estimate; it was the estimate being visually indistinguishable from a count.

**Retire when:** never.

### R011 — Ask what removing the constraint actually buys, before calling it a defect

**Rule:** When a cap, filter, limit, or truncation is identified as clipping real data, ask: *what does the clipped slice actually cost?* Measure the with-and-without on the slice where the constraint bites hardest, before recording it as a defect. "It discards 15% of the input" describes the mechanism, not the harm.

**Born from:** `r2_ft_def_vec_v2` embeds FDA classification definitions under a 3,600-char cap that truncates 1,098 of 7,075 definitions (15.52%, longest 32,519 chars). This was logged as the "third instance of the truncation defect family", carried as an open blocker across three rounds, and a 32,000-char challenger `r2_ft_def_vec_v3` was fully embedded to fix it. A paired A/B — same 11,289 cases, same case-side vectors, same checkpoint, only the definition table varied — showed the challenger **loses**: 48.251% vs 48.906% top-1, and 58.343% vs 59.927% on the 821 cases whose true code is one of the truncated definitions, i.e. it loses by *more* on its own best slice. The tail of a long FDA definition is enumeration and boilerplate that pulls the vector toward a generic centroid. The cap was earning 0.655 points and nobody had checked; three rounds of "known technical debt" were guarding an improvement.

**Why this makes thinking better:** a constraint that visibly discards data produces a strong, cheap-feeling inference — data was lost, therefore quality was lost — and that inference is comfortable enough that the measurement never gets scheduled. It also travels: once written down as a "defect family", every new instance inherits the verdict without evidence. The question separates *what the constraint does* from *what it costs*, which is the same distinction R010 draws for numbers and R007 draws for contracts. It usually costs one A/B, and the answer is genuinely uncertain in advance — that uncertainty is the tell that it needed measuring.

**Fires when:** any limit, cap, truncation, sampling rule, filter, or exclusion is described as losing data — and especially when a replacement has already been built on the strength of that description, or when the item has survived more than one round as known debt.

**Not this:** *"Don't fix truncation"* or *"caps are fine, leave them alone."* Sometimes the cap is catastrophic and the fix is urgent — the same repo's 700-char case vectors genuinely cost 4.03 points, measured the same way. The rule is to make the cost **measured** rather than **assumed**, in whichever direction the measurement lands.

**Retire when:** never.

### R012 — Ask how long it will take, and what would make it faster, before starting it

**Rule:** Before kicking off anything that won't finish in seconds, ask two questions and answer both out loud: *how long will this take, and when does it finish in ET?* and *what are all the ways this could be made faster, and which is the smartest one here?* Time a small sample to get the estimate rather than guessing at it, and name the faster strategies you rejected along with why.

**Born from:** a standing instruction, after long-running work was repeatedly started with neither an estimate nor a look at the alternatives. Both failures are quiet. Without an ETA the person waiting cannot tell a four-minute job from a four-hour one, cannot decide whether to wait or go do something else, and cannot tell "slow" apart from "hung" — so the process gets killed and restarted on suspicion, or babysat for an hour that could have been spent elsewhere. Without the speed assessment, the obvious implementation gets run when a strategy that was already available — batching instead of row-by-row, partitioning across workers, pushing the filter down to the database, sampling first to validate, or an existing precomputed source — would have finished in a fraction of the time. The cost compounds, because a slow path usually gets run more than once.

**Why this makes thinking better:** it forces a measurement before a commitment, at the one moment when measuring is cheapest. Timing 1% of the work takes seconds and converts a guess into an estimate, and the act of estimating tends to surface the speed question by itself — realising a job will take six hours is what makes anyone look for the version that takes twenty minutes. It also makes the choice legible: naming the rejected strategies is what tells a reader the fast path was chosen deliberately rather than landed on by accident.

**Fires when:** anything long is about to run — a build, an install, a test suite, a migration, a backfill, a bulk API loop, a large query, a training run, a data download, a batch job, or a long agent task. Also fires mid-run, whenever reality diverges from the estimate.

**Not this:** *"Always parallelize"* or *"always optimize before running"* or *"never run anything slow."* Optimizing a job that runs once and takes four minutes is pure waste, and parallelism buys nothing when the bottleneck is a rate limit and can cause real harm when the bottleneck is a shared database. The rule is to *ask*, and the answer is often "the simple version is fine, it finishes at 4:15pm ET."

**Retire when:** never.

### R013 — Ask whether this step is the best version of itself, or just the first one that worked

**Rule:** At each separable step — not once for the whole solution — ask: *what are the real ways to do this specific thing, and is what I have the best of them, or the first one that occurred to me?* Score the candidates, pick one, say why. *"Already the best, and here's what I checked against"* is a complete answer; never having asked is not.

**Born from:** a standing instruction, after solutions that were deliberate at the architecture level and accidental everywhere below it. The comparison gets run once — three architectures scored, one defended, written up in a table that makes the work look rigorously decided — and then every routine, lookup, join, aggregation, query shape and intermediate data structure underneath it is whatever came out first. One considered choice sitting on twenty unconsidered ones. It is difficult to see from the outside, because the document shows a comparison and the reader has no reason to check its granularity; and it is expensive, because the aggregate of twenty mediocre steps is a mediocre solution regardless of how good the shape is.

**Why this makes thinking better:** it moves the comparison from a one-time architectural ritual to a habit applied at the resolution where most of the work actually lives. It costs little at each step — usually one sentence naming what was rejected — and it changes the default from *first workable implementation* to *best available implementation*. It also makes "we're already at the best" into a real, closing answer rather than an assumption, which stops later rounds rewriting settled code on suspicion.

**Fires when:** any separable piece of work is about to be written or reviewed, and especially when a comparison already exists at a higher level — because that's exactly what makes the question feel already answered.

**Not this:** *"Always compare every line"* or *"never use the first approach"*. A scored table for a two-line helper is waste, and the first approach is frequently correct — the point is to have asked, at a cost proportional to what the step carries. Reserve the real comparison effort for the steps doing the actual work.

**Retire when:** never.

---

## Miss Analyses

### Miss Analysis — an examiner that could not fail, unnoticed for months

**The mistake.** R4's evaluation surface `r4_se_conclusion_eval` holds 79,424 rows in which `gt_conclusion = 'SE'` for **100%** of them. It is a single-class label: a system that answers "SE" unconditionally scores 1.00 against it. The companion `holdout_r4_se_matrix` is named as a comparison matrix and has `n_fields_same` / `n_fields_similar` / `n_fields_different` **NULL in 100%** of its 79,424 rows; 64,202 of its `comparison_table` values are narrative text plus FDA boilerplate rather than field comparisons, and of the 15,222 that are genuinely tabular, only 41 of 121,109 elements carry any verdict key at all. Neither artifact can grade anything, and both had been treated as R4's examiner.

**Cost if it had shipped.** Any R4 accuracy figure computed against either surface would have been meaningless in a way that looks entirely normal on a dashboard — a high score, a real row count, a plausible name. Downstream, R6's narrative quality and the whole SE-conclusion layer would have been tuned against it.

**How it was found.** One query: `SELECT gt_conclusion, count(*) ... GROUP BY 1`. The class distribution, asked for directly, rather than the row count.

**Why the process missed it — category (2), a check that existed but never fired.** `R005 — Ask whether the measure of success is itself correct` covers this exactly: *"can it separate known-good from known-bad?"* It would have caught this on the first look at the table. It did not fire because the artifact carried the words `holdout` and `eval` in its name and a large row count, and both read as evidence that the measurement question had already been settled by whoever built it. The trigger needs sharpening: **R005 should fire hardest on an artifact that is *named* as ground truth**, because that naming is what suppresses the question.

**How to use the prompt so this never happens.** Before computing any score, run the label distribution of the ground truth and state it: *how many classes, and what is the size of the smallest one?* A single-class or near-degenerate examiner is disqualifying regardless of row count. Then require the rubric to demonstrate separation on matched good/bad inputs — in this case the fix was `r4_rta_selftest_fixture`, matched GOOD/BAD pairs per check flowing through the same logic as production, gated by `U_r4_rta_separates`, so the examiner can never again be trusted without having proved it can fail.

### Miss Analysis — "verified sound" on a check that tested the wrong property

**The mistake.** A round concluded that counting records as `file_size / 33` was "verified sound;
adopt", on the evidence that `size % 33 == 0` and the first line was 33 bytes, across four files.
`all_journals_md5_sorted.txt` satisfies both and still over-counts by **248**, because 162 of its
lines carry 2–6 pipe-joined md5s (`00258cf7…|9994548b…`) rather than one. The length histogram —
93,180,663 lines of 32 chars, then 102 of 65, 39 of 98, 18 of 131, 1 of 164, 2 of 197 — closes the
arithmetic exactly: 93,180,663 + 410 md5s = 93,181,073 = `size/33`, while `wc -l` = 93,180,825.

**Cost if it had shipped.** The journals denominator would have been permanently 248 high —
immaterial to the ratio, but the *method* would have been blessed and reused on files where the
contamination is larger. Worse: `comm` is line-based, so those 410 md5s can never match the
availability index and are invisible to every coverage number, with nothing to surface it.

**How it was found.** The collector emitted `records` (`size/33`) next to a `wc -l` that had been run
earlier for an unrelated reason, and the two disagreed. Not by design — by two measurements of
notionally the same quantity landing side by side.

**Why the process missed it.** **Reason 1 — a check existed, fired, and was answered shallowly.**
R003 did fire and a command was run. But `size % 33 == 0` tests **divisibility**, not
**uniformity**, and divisibility was accepted as evidence for uniformity. The falsifying command was
one line away and went unrun *because the first check passed*.

**How to use the prompt so this never happens.** After a check passes, ask: ***"what would this check
pass on that it shouldn't?"*** Here the answer is immediate — any file whose irregular lines happen
to sum to a multiple of 33 — and it names the second measurement needed.

**Rule written or sharpened:** none. This is **R010** ("what is the number a count OF?") applied to a
*unit* rather than a *label* — `size/33` counts md5s, `wc -l` counts lines, and they are different
questions. R010 already covers it; a second rule would be debt. The durable fix went into the
artifact rather than the rulebook: the divergence between the two counts is now an asserted check.

---

## Adding A Rule

1. Name the mistake or gap concretely — what happened, and what it cost.
2. Write the rule as a **question to ask** or a **check to run**, never a prohibition.
3. Run the three tests. If it fails one, find the question underneath it.
4. Write the `Not this` field — the handicapping version you avoided. If you can't articulate one, you may have written the handicapping version.
5. Set `Fires when` narrowly enough that it doesn't shout on every ticket.
6. Set `Retire when` honestly.
7. Check whether an existing rule should be sharpened instead of a new one added.

Then mention it in the round output so it's visible, not just filed.

### R014 — Ask what physical order the sampler walked
**The question:** Before trusting any sample, ask: did the sampler draw uniformly over the population, or contiguously over storage order? Look for the tell — repeated identical values, shared prefixes, same-series neighbors.
**Born from:** CATEGORIZATION R1 (2026-08-01). A DuckDB `USING SAMPLE` text-layer probe returned a contiguous md5 block: 8 "different" books with byte-identical extracted-text sizes (one series). The rate was nearly reported as population truth.
**Not this:** "Never use USING SAMPLE" — bans a tool; the question catches the failure in every sampler (SQL TABLESAMPLE, head -n, first-page API results) including ones the ban wouldn't cover.

### R015 — Ask whether someone outside this system already answered this about this record
**The question:** Before designing a model, a heuristic, or a pipeline to *infer* a fact, ask whether an external authority already asserts that fact for this specific record — and whether we can join to it. Registries, catalogues, standards bodies, government filings, upstream providers, and dumps already on our own disk all count.
**Born from:** CATEGORIZATION R2 (2026-08-01). We planned a GPU-scale classification sweep (~$800–1,600) to infer subjects for books that professional cataloguers had already classified by hand — with 50.1M of those subject records sitting parsed and unused on our own disk, reachable through a 65.5M-row identifier map. The measured reach was 17.6× the current coverage at zero cost. The research also showed the largest digital library in the world does exactly this and does not classify at all.
**Not this:** "Always prefer authority data over models." That handicaps every problem where no authority exists — 41% of this very corpus has no catalogue record and *must* be classified. The question is right in both situations; the prohibition is right in only one.

### R016 — Ask what confirmed the cause, before planning around it
**The question:** When you name a root cause, ask: did I *observe* this cause, or infer it from the symptom? If inferred, what is the one command that would confirm it — and has it run? A cause that enters the plan unconfirmed sends the next round to fix the wrong thing.
**Born from:** CATEGORIZATION R3 (2026-08-01). Round 2 concluded that rclone and the backend addressed different E2 accounts, and carried "credential mismatch" forward as a finding. Comparing the key prefixes took one command and showed they were byte-identical. The real cause was a lying extension field — a failure mode already written down in this project's own notes. A round of credential plumbing was nearly spent on a cause that never existed.
**Not this:** "Never state a cause without proof" — that suppresses useful hypotheses, which are how you find the confirming command in the first place. Hypothesise freely; the question is whether the hypothesis got *labelled* as unconfirmed and *tested* before anything was planned on top of it.

### R017 — Before claiming a percentage about content, run the count
**The question:** Before stating "~X% of entries meet criterion Y," ask: have I actually counted, or am I estimating from impression? If estimating, what is the one-line command that settles it?
**Born from:** EXPLOITS R2 (2026-08-02). The understanding doc claimed "~50% of entries meet the full 6-section depth standard." A `grep -c` on the live file returned 16% for execution detail and 25% for defense sections — 3x lower than claimed. Downstream effort estimates for the deepening pass were based on the wrong baseline.
**Fires when:** Any document, report, or plan states a percentage about its own content without a citation to a measurement.
**Retire when:** All percentage claims in understanding docs are routinely accompanied by the command that produced them.
**Not this:** "Always measure everything before writing" — that handicaps early-stage exploration where rough estimates are appropriate. The rule is: *label* estimates as estimates, and replace them with measurements before they become load-bearing for effort planning.

### R018 — Ask what a capability claim actually promises to an audience that can judge it
**The question:** Before stating a capability to an audience that can evaluate it — a domain expert, a skeptical buyer, a reviewer — ask: what does this claim promise, what evidence actually supports it, and could someone in the room falsify it? Calibrate the claim to what you can defend, not to what sounds impressive.
**Born from:** EK take-home R2 (2026-08-10). The plan carried the aspiration of "expert-equivalent confidence" for an AI compliance-search tool, pitched to a Chief Compliance Officer — the one audience most primed to distrust it, and correctly, since the research this session showed even best-in-class legal AI (Harvey, CoCounsel, Lexis+, Westlaw) still hallucinates. An overclaim to an expert audience doesn't just fail to impress; it destroys credibility for the rest of the pitch. The fix was to reframe to *expert-augmenting + defensible* (faster, cited, and abstains when unsure) — a claim the evidence supports and the CCO would recognize as honest.
**Why this makes thinking better:** it separates "what would sound strong" from "what I can defend in front of someone who knows," which is the exact gap that turns a confident pitch into a liability. It also tends to produce a *better* claim, because the defensible version (augmentation + abstention) is the one a knowledgeable audience actually wants to hear.
**Fires when:** any capability, accuracy, or performance claim is made to an audience that includes domain experts, skeptical decision-makers, or reviewers — pitches, proposals, README performance claims, demo scripts.
**Not this:** "Never claim AI matches human experts" or "always undersell." Sometimes the strong claim is true and defensible, and underselling loses a deal you should have won. The rule is to *check what the evidence supports and whether it's falsifiable in the room* — not to cap ambition.
**Retire when:** never.

### R019 — Ask for the authoritative source behind an extracted task
**The question:** When the task you're given looks like an *extract* — a pasted prompt, a ticket, a forwarded snippet, a summarized ask — ask: what was the original, full communication this came from, and does it exist somewhere I can read? Extracts routinely drop constraints (deadlines, audience, grading criteria, setting, follow-on stages) that the source stated plainly. Request the source, or name the specific missing facts and where to get them, before inferring them across multiple rounds.
**Born from:** EK take-home R3 (2026-08-10). We spent R1–R2 inferring the presentation length, the exact audience, the slide cap, the grading dimensions, the in-person setting, and the existence of a second scenario-interview round — carrying them as "unknowns." The recruiter email that stated all of them unambiguously existed the entire time; only the extracted *prompt* had been shared. Once the email appeared, six unknowns closed at once and confidence in the bar jumped. Rounds of inference substituted for one request.
**Why this makes thinking better:** it distinguishes "genuinely unknowable" from "written down in a document I haven't asked for," which is the difference between a real research gap and a self-inflicted one. It front-loads the cheapest possible gap-closer — reading the source — instead of paying for it in repeated inference.
**Fires when:** the working material is a snippet, paste, ticket, or summary of a larger human communication (email thread, spec, brief, meeting) that the stakeholder plausibly still has.
**Not this:** "Always demand full documentation before starting." That stalls work that can proceed on reasonable assumptions, and sometimes the source genuinely is all there is. The rule adds a *question* — is there a fuller source, and is it worth asking for? — not a precondition that blocks progress.
**Retire when:** never.

### R020 — Ask a datum's classification and whether it may leave the perimeter, before it reaches a model, store, or third party
**The question:** For any data that will be embedded, indexed, sent to an LLM, or held in a vector/search store — what is its sensitivity classification, and is it permitted to leave our perimeter at that classification? If the answer isn't known, that's a design input to find, not a default to assume. Then ask the follow-ons the classification implies: does it need redaction before a third-party model sees it; does the *store* (not just the model) need to stay in-perimeter (embeddings are invertible); does the placement (SaaS / VPC / air-gapped) follow the sensitivity tier; and is the access check reading the *effective* permission at query time, not a looser copy made at ingest?
**Born from:** EK take-home R4 (2026-08-10). The plan had the perimeter basics (entitlement filter + VPC) but under-specified the governance layer that is the documented standard for regulated-data RAG: PII/MNPI redaction before the model (research showed 68% of naive RAG setups leaked sensitive data by sending unredacted chunks), a sensitivity→placement routing abstraction, ABAC + information barriers, vector-store residency (vec2text inversion), and verifiable erasure. The user had to point at "can't send everything everywhere" for the gap to surface. For a regulated firm, leaking privileged/MNPI material to an outside model is a reportable event, not a bug — so this is problem-quality, not an operational add-on.
**Why this makes thinking better:** it forces the data-egress question at design time, when it's a config/architecture choice, instead of after a leak, when it's an incident. It also converts a vague "we'll handle security" into concrete, checkable gates (redaction, routing, ABAC, in-perimeter vectors, erasure) that a skeptical CISO or regulator can be walked through.
**Fires when:** any system embeds, indexes, retrieves, or sends data to a model/store/API — especially with regulated, privileged, PII, or multi-tenant data, or when "on-prem vs cloud" is on the table.
**Not this:** "Always run everything on-prem" or "always redact everything." That over-builds for public/low-sensitivity data and throws away the best models for no gain. The rule adds the *classification question* so placement and safeguards match the tier — not a blanket lock-down that treats a public FAQ like a privileged M&A memo.
**Retire when:** never.

### R021 — When the deliverable is an artifact, apply the "runs on the reviewer's laptop" check to the artifact, not its generator
**The question:** Is what we ship a *program* the reviewer runs, or an *artifact* (a file, document, deck, dataset, report) they open? If it's an artifact, the portability check is about the artifact — does it open correctly on their machine, are fonts/assets embedded, is it a standard format — not about the script that produced it. Absolute paths, ephemeral venvs, and machine-specific config in the *generator* are low-stakes internal-reproducibility nits, not grading risks, when the generator is never handed over.
**Born from:** EK take-home R5 (2026-08-10, execution-plan phase). A generic "reviewer's laptop" checklist flagged two hardcoded absolute paths and a `/tmp` venv in `build_deck.py` as reproducibility deductions. But the deliverable is the `.pptx` (opened in PowerPoint, fonts embedded, self-contained) — the reviewer never runs `build_deck.py`. Scoring the generator's portability as if it were the deliverable would have docked points for a non-risk and distracted from the real open item (a content fold).
**Why this makes thinking better:** it forces the "what actually gets handed over?" question before applying a portability rubric, so effort lands on the thing the reviewer touches. It prevents both misses — over-penalizing a throwaway generator, and under-checking an artifact that *isn't* self-contained (a deck with linked-not-embedded fonts, a notebook that needs absent data).
**Fires when:** the deliverable is a produced artifact (document, slide deck, PDF, dataset, model file, report) rather than a service or CLI the reviewer executes.
**Not this:** "Generator code portability never matters." Sometimes the generator *is* part of the deliverable (a reproducible-build requirement, a pipeline they'll re-run), and then it matters fully. The rule adds the *"which is the deliverable?"* question — it doesn't license sloppy generators everywhere.
**Retire when:** never.

### R022 — Before calling a backgrounded command hung, check the environment's cold-start latency
**The question:** When a command produces no output and gets backgrounded at the timeout, is the *process* stuck, or is the *shell/environment* just slow to start? Check the observed cold-start cost (a trivial `echo`/`ls` round-trip) before killing, retrying, or theorizing a hang. A slow startup inflates every command's wall-clock without anything being wrong.
**Born from:** EK take-home R5 (2026-08-10). A simple `ls`+`grep`+venv-import compound command backgrounded at 30s with zero output and looked hung. It wasn't — the shell cold-start alone was ~14s (a bare `kill; ls` took 14.8s; the same commands ran in ~5s once warm). Nearly wasted effort debugging a "hang" that was just startup latency; the fix was to raise `block_until_ms` and split the command, not to kill the process.
**Why this makes thinking better:** it separates "the work is stuck" from "the harness is slow," which are diagnosed and fixed completely differently — the first needs a smaller/parallel approach or a real timeout, the second just needs a longer wait and warm-shell reuse. Mis-diagnosing the second as the first burns rounds.
**Fires when:** a command yields no output and is backgrounded/slow, especially the first command in a session or after idle, or in sandboxed/remote/container shells with heavy startup.
**Not this:** "Always wait longer before killing." Some commands genuinely hang and should be killed fast. The rule adds the *cheap latency probe* so you know which case you're in — not a blanket "be patient."
**Retire when:** never.
