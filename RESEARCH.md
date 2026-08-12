# Research and Fit

How to research a problem properly, how to criticize it through the eyes of the people who actually know, and how to land on a solution that is **perfect for this context** rather than impressive in the abstract.

Referenced by 03, 04, 05, and 06. This is the canonical version.

---

## The Research Tool — Valyu

Valyu is the deep-research API for this project.

### Exactly Where The Key Is

**File:** `/Users/amanaatawodi/Downloads/prompt-framework-main/.env`
**Variable:** `VALYU_API_KEY`
**Format:** one line, `VALYU_API_KEY=val_...`

That file is gitignored, so it never gets committed. If you are a new chat or a new session, that path is the only place you need to look — do not ask for the key, and do not wait to be given it.

### How To Load It Without Leaking It

Load it into the environment rather than printing it, so the value never lands in chat output or a transcript:

```bash
# from anywhere
set -a; . /Users/amanaatawodi/Downloads/prompt-framework-main/.env; set +a
# now $VALYU_API_KEY is set for this shell
```

Use it by reference only:

```bash
curl -s -X POST "https://api.valyu.ai/v1/deepsearch" \
  -H "x-api-key: $VALYU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"...","search_type":"all","max_num_results":6}'

# VERIFIED 2026-07-30: the header is `x-api-key`, NOT `Authorization: Bearer`.
# Bearer returns 401, which reads as "wrong endpoint" and cost three rounds of
# a loop before someone noticed 401 means "endpoint found, auth rejected".
# Both api.valyu.ai and api.valyu.network serve /v1/deepsearch. Docs:
# https://docs.valyu.ai/guides/deepresearch
```

From Python:

```python
import os
from dotenv import load_dotenv

load_dotenv("/Users/amanaatawodi/Downloads/prompt-framework-main/.env")
api_key = os.environ["VALYU_API_KEY"]   # never print this
```

To confirm it loaded without revealing it:

```bash
[ -n "$VALYU_API_KEY" ] && echo "VALYU_API_KEY loaded (${#VALYU_API_KEY} chars)"
```

### Rules

- **Never print, paste, echo, or write the key value** into a prompt, a document, a commit, a log, or chat output. Reference `$VALYU_API_KEY`; never the literal string.
- Never `cat` the `.env` file into the conversation. Source it instead.
- If the file is missing, say so and ask for it — don't guess at a key or proceed silently without research.
- If Valyu is unavailable or the key doesn't work, say so explicitly and fall back to browser search plus official docs. Do not silently skip research and present recall as findings.

Use it for the things a plain web search does badly: finding the specific engineering write-up where someone hit this exact failure mode, the paper behind a technique, the GitHub issue where a library's real limitation is documented, the talk where a team explained what they abandoned and why.

### What To Search For

Be deliberate about the queries. These are the six things worth searching, every time:

1. **Best practices for this specific engineering problem** — not the general topic. "How to handle X" is a weak query; "X at N scale with Y constraint" is a strong one.
2. **People who hit this exact problem** — the forum thread, GitHub issue, or blog post from someone in our situation describing what broke and what fixed it. This is the highest-value target and the hardest to find with a generic search.
3. **What the engineering problem actually is, underneath the ticket** — often the ticket describes a symptom and the real problem has a known name. Find the name. Once you have it, the whole literature opens up. Searching for the symptom finds nothing; searching for the named problem finds everything.
4. **What perfect looks like for this class of problem** — how do people who do this well define success? What do they measure? Their metrics are usually a better definition of perfect than anything we'd invent, and they feed straight into the Definition of Perfect.
5. **Engineering blogs from the biggest companies in the world** — how the strongest orgs solved it, at what scale, and with what tradeoffs.
6. **What was tried and abandoned** — postmortems, "lessons learned," "what we'd do differently," deprecation notices. The regret is worth more than the recommendation.

### Citation Integrity — Non-Negotiable

Research is where fabrication is most tempting and most damaging, because a plausible-looking citation is very hard to catch and gets trusted downstream.

- **Never invent a source.** No made-up blog posts, papers, talks, benchmarks, statistics, version numbers, or quotes. Not even as a placeholder.
- **Every citation must be a real, retrievable URL you actually retrieved.** If you can't produce the link, you don't have the source — say so.
- **Never attribute a claim to a company or author you didn't read.** "Netflix does X" requires the post where they say it.
- **Do not embellish what a source said.** If it describes a related case rather than ours, say that plainly. A partially relevant real source is worth far more than a perfectly relevant fake one.
- **Note the date.** A 2018 recommendation may be obsolete, and that's part of the finding.
- If research turned up nothing usable, **say that**. "I searched X, Y, Z and found nothing directly applicable" is a legitimate, useful result. Filling the gap with a confident-sounding synthesis of half-remembered posts is not.

Label findings with the same confidence scheme used everywhere else: **Verified** (I retrieved and read it), **Known**, **Inferred**, **Speculation**, **Unknown**.

State your queries and what each returned. A search that found nothing is itself information — it means either the problem is genuinely unusual, or you're searching for the symptom instead of the named problem. Try the other framing before concluding it's novel.

### Finding "Best" Is A Floor, Not A Ceiling

This is the part that matters most. Discovering that the industry does X **does not** mean X is the answer and the thinking stops. "Best practice" describes what worked for someone else's context.

Every research finding lands in one of five places. Say which one, explicitly:

| Outcome | When | What to write |
|---|---|---|
| **Adopt as-is** | Their answer is genuinely right for our context. | Say so plainly. Not everything needs a novel take, and reinventing here would be waste. |
| **Adopt and extend** | Right foundation, but our context needs more than theirs did. | Name the addition and why our context demands it. |
| **Take the clue** | Their solution isn't right for us, but it reveals the real shape of the problem — and we can build something better. | Say what the clue was and what it let us see. This is where the best work comes from. |
| **Deliberately reject** | They solved a different problem, usually one 1000× our scale. | Say why it doesn't apply. Recognizing this is a finding, not a gap. |
| **Nothing exists** | Genuinely unusual problem. | List the searches that came up empty, so the claim is checkable. |

**We are allowed to be better than the best thing we found.** If the state of the art has a gap, name the gap and design past it — but *design* it, with rationale, rather than assuming novelty is automatically better. The bar to beat is the best existing answer; the goal is to beat it where beating it actually matters for this problem, and to happily adopt it where it doesn't.

---

## Expert Persona Review

Don't critique in a generic voice. **Take the persona of the actual expert for this domain** and criticize from inside their expertise, because that's the criticism that finds real problems.

For the problem at hand, name the personas that matter. Typically:

- **The domain specialist** — the person who has built exactly this ten times. What do they immediately see wrong? What do they know that isn't in any doc?
- **The person who gets paged at 3am** — what about this will wake them, and will they be able to fix it from what's in front of them?
- **The reviewer or hiring manager** — they see a hundred of these. What makes this one look thoughtful, and what makes it look naive?
- **The engineer who inherits this in a year** — can they change it, or will they rewrite it?
- **The person who pays for it** — is the cost proportionate to the value?
- **The skeptic who thinks this shouldn't be built at all** — steelman them. Sometimes they're right.

For each significant part of the plan:

1. State which persona is looking at it.
2. Write their criticism **in their voice**, as bluntly as they'd actually say it.
3. Then answer it — either fix the plan, or explain why the criticism doesn't apply here.

An unanswered expert criticism is a scoring deduction. A criticism you couldn't have generated without adopting the persona is the whole point of doing this.

---

## What The Best Companies In The World Do

Research how the strongest engineering organizations solve this specific problem before inventing anything.

Look for:

- Engineering blog posts from companies that operate this at scale.
- Conference talks and postmortems — postmortems are the highest-signal source available.
- The open-source tools they built for it, and the issues filed against them.
- Papers, if the problem is algorithmic or ML-shaped.
- What they **tried and abandoned**, and what they say they'd do differently. The regret is worth more than the recommendation.

Then do the step people skip: **decide whether their answer applies to us.**

A company operating at a thousand times our scale often has a solution that is actively wrong for our context — the complexity they took on was justified by a problem we don't have. Copying it is how you end up with a distributed system where a script would do. Say that plainly when it's the case; recognizing it is a finding, not a gap.

So: report what the best players do, then state whether we should adopt it, adapt it, or deliberately not do it — with the reason tied to our actual scale and constraints.

---

## The Perfect-Fit Test

There are two ways to fail, and they are opposite:

**Failure A — "what the hell are you building?"** Overengineered, misfit, solving a problem nobody has. Frameworks where a function would do. Infrastructure for load that will never arrive. Cleverness that impresses nobody who knows the domain.

**Failure B — underbuilt.** Misses part of the actual ask, ignores obvious failure modes, cuts the things that made it trustworthy.

**The target is neither: "that is a perfect solution for this problem."** Perfect *for this context* — this scale, this timeline, this reviewer, this maintainer, these constraints. Not perfect in the abstract.

Every round, answer these four explicitly:

| | Question | Test |
|---|---|---|
| **MUST build** | Without this, the problem isn't solved. | Remove it — does the objective fail? |
| **SHOULD build** | Materially improves the outcome in *this* context. | Can I tie it to the objective in one sentence? |
| **COULD build, but shouldn't** | Right in another context, wrong in ours. | Name it and say what context would justify it. |
| **Would be embarrassing to include** | Someone who knows this domain would ask why it exists. | Name it and cut it. |

The **"what the hell" check:** for every component, could an expert look at it and reasonably ask why it's there? If you can't justify it in one sentence tied to the restated objective, cut it.

The **"wow" check:** what specifically makes this feel obviously right for this problem? If nothing does, the plan is adequate rather than good, and it's worth another round.

**Ground everything in the restated objective.** This is why every step restates what we're trying to achieve before critiquing anything — "necessary" and "unnecessary" are meaningless without the context they're measured against. Scope discipline comes from the objective, not from taste.
