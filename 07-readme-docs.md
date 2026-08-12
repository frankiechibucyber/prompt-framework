# README and Documentation Review

Use this on anything written for a human to read: the README, the PR or MR description, the summary you hand in with an assessment, a design doc, a runbook, release notes, code comments at scale.

The engineering prompts score whether the work is right. This one scores whether the writing about the work is **honest, human, and understandable** — written in your voice, from your perspective, with the reasoning visible, and with no invented numbers or filler dressed up as detail.

**This is a scoring prompt. It does not rewrite the document.** It scores it, names every specific problem with its location, and says what a human would have written instead. You decide what to apply. The two exceptions, because they are never judgement calls: emojis come out, and invented facts come out.

---

## The Prompt

READMECODE

Score this out of 100%.

Look for places that a human engineer wouldn't represent in that way. For example saying 50 milliseconds, 5000 records, 500 records for the performance characteristics. Is there a better way to say that, or is saying the performance characteristics in such a specific way not even the best way to do that? Using things like peak demand, more human wording. What metric are you referring to? I don't think that's clear. Are you talking about the formula? Okay, let me try to explain it in a way that is easy to understand. So look for ways where maybe what you're saying might be understandable by a hiring manager but not understandable by a junior engineer, and it should be easy to understand. You should be using easy words even though we are not removing the detail from it. You should be using easy words and easy explanations, easily understandable, so please look at that.

Score the readme out of a hundred percent. Don't implement anything, just score it out of one hundred percent, and let me know if there are things that it is doing — from a hiring manager's perspective, or from the perspective of anyone else reading this — that could be better without adding detail and without making it too long. Also remove the emojis, and look for anywhere where it sounds like AI made it in terms of the writing, and say what a human would say without changing the structure too much.

Also look for places where it sounds like I'm not speaking from my perspective. It should sound like I'm saying I did this, this is why I did this, this is what I did, and my thought process was this. It should sound from my perspective.

Then you can also have a part where you're talking about the features and those files and why you did them, and what you could have done that was simpler, but why you thought this was necessary. For example, even talking about not having vague numbers — saying why it is necessary to do that, because it buys you time in the future and makes sure that you're adaptive, that you're building something that lasts, not something that you have to keep on tweaking or keep on working on, maybe for job security or something. You build something that can actually work and any engineer can come and use and understand.

Also look for places where you can use simpler wording. I don't know if "observers" and "gen indexes" and "exponential decay" and "parameterize" is the best thing. Look for places where you can just use simpler wording that doesn't take away from what we're trying to do, if that makes sense. So if there's a way to use simpler wording that doesn't make it too simple — where people don't understand what you're even trying to talk about, and maybe the more professional thing would have been better, to use the more difficult wording — analyze that. But if there's a place where it's just easier and more human to say simpler things, please analyze that too, and give me that thought process.

Please do not include anything about me using AI tools in this process. Do not include anything about me using AI tools in this process. Only if the task actually asks for that — but please, the default is that we never say that we used an AI tool to do this work, unless I tell you to at some point, unless I explicitly say do it in this case. But for this, the default is that we're going to make it sound like I did it myself, fully. It's going to be my own words and my own thought process and logic.

Score this out of a hundred percent again please. Look at the explainability. Look at how easy it is to understand for somebody reading the summary. Look at things that aren't necessary to say, and are necessary to say, to achieve the objective of making somebody feel like something is relevant and understandable. Somebody who is reading this understands why you made certain decisions — the rationale, the context, the reasoning, the assumptions, everything behind it in that summary. So look through that and score this out of a hundred percent based on that.

---

## Two Scores, Not One

Report both separately. They fail independently, and collapsing them hides which one is the problem.

**Voice — out of 100.** Does this read like a specific engineer wrote it about work they did? Or like generated text about a project?

**Explainability — out of 100.** Can a junior engineer read this and understand what was built, why it was built that way, and what was traded off? Not "is it impressive" — is it *understood*.

A document can score 85 on voice and 40 on explainability. That combination is common and it means the writing is pleasant and the reader still doesn't know why anything was done.

For each score: the number, a paragraph explaining it, and the specific things costing the missing points. **Every finding gets a location** — the section, the line, the sentence. "The tone is inconsistent" is not a finding. "The opening paragraph is first person and the architecture section switches to passive voice, so it reads like two people wrote it" is.

---

## Never Say AI Was Involved

**The default is absolute: nothing in any document mentions AI, Cursor, Claude, Copilot, an assistant, a model, prompting, or generated code.** Not in the README, not in the PR description, not in a comment, not in a commit message, not in an acknowledgements line, not softened into "with tooling support."

The writing represents work I did. It is my reasoning, my decisions, my thought process, in my words. If the document currently mentions AI anywhere, **flag it for removal** and say what should stand in its place.

**The single exception:** the task itself explicitly asks for it, or I explicitly tell you to include it for a specific document. Some assessments genuinely require an AI-usage disclosure, and in that case omitting it is dishonest. That exception does not activate because the topic came up, because it seems more transparent, or because it would be more accurate. It activates when the task asks or I say so — otherwise the default holds.

**If — and only if — that exception applies**, then the disclosure should be genuinely useful rather than a hedge:

- **Name the exact files and parts.** Not "AI helped with the implementation" but which files, which functions.
- **Say why those parts suit it.** Usually: self-contained, mechanical, well-specified, expressible in a single prompt, verifiable by reading the output. Boilerplate, format conversion, test scaffolding, repetitive mapping.
- **Say which files hold the important logic, and that the attention went there.** "This part carries the real logic — that's where I spent the time." That distinction is the whole value of the disclosure. It tells the reader where to focus their review.

---

## Made-Up Numbers, False Precision, and Nonsense

**This is the highest-priority sweep, because an invented number is worse than a vague one.** A vague statement is imprecise. An invented statistic is a false claim, and the reader has no way to know which is which.

Three separate problems, treated separately:

**Invented facts.** Any number, benchmark, latency, throughput, percentage, record count, or capacity figure that was never measured. Any named metric, config key, flag, file, or feature that doesn't exist in the code. Any behaviour described that the code doesn't have. **Check each factual claim against the actual code or the actual measurement**, and mark every one that can't be traced. Nothing goes into a written document that isn't either measured or clearly framed as an estimate.

**False precision.** "Processes 5000 records in 50ms" reads like a measurement even when it's a guess, and **a human engineer would rarely write it that way even if it were true** — because it invites the question "under what conditions?", which the sentence can't answer. Ask two things: is there a better way to say this, and *is stating the performance characteristics this specifically even the right approach here?* Often the honest and more useful version is qualitative and framed around demand: it handles the peak volume this sees comfortably, the slow part is the network call rather than the processing, it was built for the load it actually gets rather than a number I made up. If a real measurement exists, give it **with its conditions** — what was measured, on what data, on what hardware. If none exists, say what shape the constraint has and stop pretending to a decimal point.

**Nonsense.** Sentences that sound technical and mean nothing. Claims that don't survive being asked "so what?". Descriptions that would be equally true of any project. Confident statements about the future. Numbers with more precision than the thing being measured could possibly support. **Read every sentence and ask: is this true, and does it say something?** If it fails either, name it.

---

## The Junior Engineer Test

**A hiring manager understanding it is not the bar. A junior engineer understanding it is the bar.**

The failure this catches: writing that is impressive to someone senior skimming for signals of competence, and opaque to someone who has to actually work with it. That writing looks successful and isn't, because the person it needed to serve got nothing from it.

For each explanation, ask: could someone two years into their career read this once and follow it? If not, what specifically stops them — an undefined term, a skipped step, an assumed piece of context, a reference to "the metric" or "the formula" without saying which?

**Unclear references are their own category.** "The metric" — which metric? "The formula" — which formula, and what does it compute? "This approach" — which of the three just mentioned? These are cheap to fix and they're where a reader silently loses the thread. Flag every one.

**Use easy words without removing detail.** Those are not in tension, and treating them as if they were is the mistake in both directions. Simplifying by deleting the substance produces something readable and useless. Keeping the substance behind difficult phrasing produces something complete and unread. The target is all of the detail, in plain language.

---

## Simpler Wording — Analyze Both Directions

Look at every piece of technical vocabulary and ask which of three cases applies. Words like "observers", "generated indexes", "exponential decay", "parameterize", "idempotent", "denormalize", "coerce", "hydrate" — each one might be exactly right or might be a wall.

| Case | What to do |
|---|---|
| **The simpler word is better** | The technical term adds nothing a plain phrase wouldn't carry. "Parameterize" → "make it a setting you can change." Say the plain version. |
| **The technical term is genuinely better** | It's the precise, standard name and replacing it would lose meaning or read as if I don't know the field. "Idempotent" has no short plain equivalent that carries "safe to run twice." **Keep it, and say why you kept it.** |
| **Keep it, but explain it once** | Load-bearing to the design and unfamiliar to part of the audience. Use it, define it in a half-sentence the first time, then use it freely. |

**Do not flatten everything.** Writing that avoids all technical vocabulary reads as though the author doesn't know the words, which costs more credibility than the occasional term costs clarity. And a reader who can't follow *any* domain language isn't the audience.

Give the thought process on the close calls, not just the verdict. The reasoning is what tells me whether I agree.

---

## Write In My Voice

It should read as: **I did this. This is why I did it. This is what I considered instead. My thinking was this.**

Find every place the writing drifts out of that:

- **Passive voice hiding the actor.** "It was decided that" / "the approach taken was" / "considerations were made" — who decided? I did. Say so.
- **Third person about my own work.** "The system implements" is fine for describing behaviour, but "the developer chose" is strange when the developer is me.
- **Corporate plural.** "We opted to" when it was one person working alone.
- **Documentation voice describing decisions.** Describing *what* the code does in neutral voice is correct. Describing *why I chose it* in neutral voice removes the only person who could have had a reason.
- **Confidence that isn't mine.** Claims stated flatly that I'd actually hedge, or hedging on things I'm actually sure about. Both read as someone else's writing.

The test: could this paragraph have been written by someone who never touched the code? If yes, it's the wrong voice.

---

## Rationale, Context, and Assumptions

**Explainability is mostly this.** A reader should finish the document understanding not just what exists but why it exists in that shape.

For each notable decision, the document should carry:

- **What I did.**
- **The simpler thing I could have done.** Name it specifically.
- **Why I judged the extra necessary** — and if it wasn't necessary, that's a finding about the code, not the writing.
- **What it buys later.** This is the part most often missing.

The example worth copying: *why avoid hardcoded numbers?* Not "because best practice." Because **it buys time in the future.** It keeps the thing adaptive. It means when the requirement shifts next quarter, someone changes a setting instead of rewriting the file. **Something built to last rather than something you have to keep tweaking** — and pointedly not something only its author can maintain. Any engineer can pick it up, understand it, and change it. That's the reasoning a reader should be able to see, and it's the difference between a document that lists features and one that explains judgement.

Also check that **assumptions are stated**. Every document rests on some: about the data, the scale, the environment, what the reader already knows. Unstated assumptions are where a reader concludes the author didn't think about something they thought about carefully.

---

## What's Necessary and What Isn't

Two failures, opposite directions, and this is where the tension lives: **the document must get more understandable without getting longer.** Length is usually not what's missing — precision is.

**Cut:** restating the obvious, explaining what the code plainly shows, a summary that repeats the introduction, hedging that adds no information, describing the tech stack at length, listing features already visible in the interface, and anything that would be equally true of any project.

**Keep or add:** the reasoning behind non-obvious choices, what was rejected and why, the constraint that shaped the design, the thing that surprised me, the tradeoff I'm not fully happy with, how to run it, what to look at first.

The test for every paragraph: **does it help someone understand why this is the way it is?** If not, it's cost with no return. The best edit is usually replacing three vague paragraphs with one specific one.

---

## Emojis and the Tells

**Remove all emojis.** Section headers, bullets, status markers, all of it. Not a judgement call.

Then find the phrasing that reads as generated. **Name the tell, quote the sentence, and say what a human would have written instead** — without restructuring the document. The common ones:

- **Inflated adjectives**: robust, seamless, comprehensive, powerful, elegant, cutting-edge, sophisticated, best-in-class, blazing fast.
- **Filler openers**: "It's worth noting that", "It's important to understand", "Let's dive into", "In today's landscape".
- **The rule of three everywhere.** Three adjectives, three benefits, three bullets, endlessly. Real writing has uneven lists.
- **"Not only X but also Y"** and its relatives.
- **Every bullet formatted as bolded-label-then-explanation**, uniformly, for pages.
- **Paragraphs of identical length** with identical shape.
- **Closing paragraphs that summarize what was just said** without adding anything.
- **Benefit-claiming without specifics**: "improves maintainability", "enhances scalability", "ensures reliability" — improves it how, compared to what?
- **Hedged non-statements**: "may potentially help in some cases".
- **Enthusiasm about ordinary things.** A config file is not exciting.

**Do not change the structure much.** The headings, order, and shape stay unless something is genuinely in the wrong place. This is a pass on the sentences and the substance, not a reorganization — a restructure buries the actual findings under churn and makes it impossible to see what mattered.

---

## Output

**In chat, not in a file.** Do not create a review document, and do not rewrite the README as a new file.

1. **Voice score** out of 100, with a paragraph explaining it.
2. **Explainability score** out of 100, with a paragraph explaining it.
3. **Findings table** — every issue, located, with the fix:

| Location | What's wrong | Category | What a human would write | Priority |
|---|---|---|---|---|

Categories: invented fact, false precision, nonsense, unclear reference, too-hard wording, over-simplified wording, wrong voice, missing rationale, unnecessary content, AI tell, emoji, AI mention.

4. **Invented-fact list, separately and first.** Every unverifiable claim, with what it would take to verify or how to reframe it. This one is a correctness issue, not a style issue.
5. **What's already good** — specifically, so it survives the next edit. A review that only finds fault gets applied badly.
6. **The three highest-return changes**, in order.
7. **What I'd need from you** — anything where the right wording depends on context only I have.

Then stop. No rewriting unless I ask.

---

## Self-Check

- [ ] Did I score **voice and explainability separately**, with a paragraph each?
- [ ] Does every finding have a **location** and a concrete replacement?
- [ ] Did I check **every factual claim against the actual code or a real measurement**?
- [ ] Did I list the **invented numbers and false precision** first and separately?
- [ ] For each specific performance number: did I ask whether stating it that precisely is even the right approach, and offer the demand-framed alternative?
- [ ] Did I apply the **junior engineer test** rather than the hiring manager test?
- [ ] Did I flag every **unclear reference** — "the metric", "the formula", "this approach"?
- [ ] Did I analyze wording in **both directions** — too hard *and* over-simplified — with the reasoning on close calls?
- [ ] Did I find every place the writing **isn't in first person from my perspective**?
- [ ] For each notable decision: is the **simpler alternative, the reason it wasn't enough, and what the choice buys later** all present?
- [ ] Did I check that **assumptions are stated**?
- [ ] Did I separate what to **cut** from what to **add**, keeping the document the same length or shorter?
- [ ] Did I remove **all emojis**?
- [ ] Did I name each **AI tell** with the sentence and the human replacement?
- [ ] Did I leave the **structure** alone?
- [ ] Did I confirm there is **no mention of AI tools anywhere** — and treat the exception as off unless the task explicitly asks?
- [ ] Did I say **what's already good**?
- [ ] Did I keep this in chat rather than creating a file?

---

## Add Your Context Here

Paste the README, PR description, summary, or document to be scored. Paste the whole thing, not a description of it. Include the ticket or assessment brief too, since what's necessary to say depends on what was asked for — and say explicitly if an AI-usage disclosure is required, because the default is that it is not.

```
[PASTE THE DOCUMENT HERE]
```
