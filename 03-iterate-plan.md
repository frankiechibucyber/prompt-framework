# Iterate Plan (No Code) — Iterate Ticket Problem Code

Use this prompt to criticize and score the current **understanding of the problem** and the **planned approach** (not the execution). Keep running this until the score is high, the gaps are closed, and your assumptions are validated.

This is iteration, not implementation. You are NOT writing code yet.

**What we are scoring:** problem understanding + a bit of execution-plan understanding (knowing we haven't executed). We are NOT scoring how much has been built. Do not penalize the plan for "not implemented yet" — that's the wrong axis.

---

## The Prompt

🔥 ITERATE TICKET PROBLEM CODE (NO CODE — PROBLEM + PLAN UNDERSTANDING)

Iterate this plan. Go about where we're suggesting we should do a best guess. Go over every choice we're making and reassess that. Reassess if that's the best plan with a confidence score, and then give suggestions for improvement.

This is to show **understanding**, check for places we may be missing context or misunderstanding things, restate the problem, and reassess our assumptions. Make sure you're reading and rereading for context. Make sure you're looking for relevant files with rationale and giving detailed suggestions for improvement.

Look for where there are multiple approaches to solving a problem and look for where those multiple approaches we can basically discern by ourselves based on "this is probably the best choice to take for a big company." Also look for where, even if there might be a good choice, it would be good for us to clarify, or where we can make a choice and still just give our thought process later. **What would a senior or principal engineer do?** Take that into context.

Keep in mind you should be inquisitive, curious, checking for information elsewhere to infer certain things if there's high rationale and logic behind it and if it makes sense. Also check — if it doesn't make sense to you — you should be questioning yourself. Go through this and assess it.

**Do not hallucinate things.** Do not say what you don't know. Say what the things are that we have to run to get an output at some point. Look for the things that are really smart features that align with the objective we're trying to achieve, and then look for the things that may not be smart features and may be of an engineer in need of PR (peer review/correction) and also assess those.

Give a clear score out of 100%.

Check the files in the repo, run tests, validate things as much as possible. Become an expert detective engineer here. The repos are in the code directory — find the relevant files.

We are also programmatically connected to Databricks, Fivetran, AWS, and a bunch of other things — if you need reconnection let me know. Check any other tools you need and programmatically connect to them if possible. Homebrew is available — you can download whatever you want.

Be decisive — be a principal data engineer at this company guild. Say what you don't know and what you know, and where you should make a decision with rationale, and always consider both arguments. Install whatever you have to and test whatever you have to at this point. Also validate what you don't know as much as you can and say what you don't know clearly and why (and maybe ways to get that info by yourself or if it needs someone else).

List anything you do not have access to. If you don't have access to something but it's not necessary for this task, also make sure you are aware of that and bring that to our attention.

Try your best to validate every unknown that you flagged in the previous answer. Look and think about what is the best way to actually validate it, and put on your detective hat. If you can't validate it, let me know. If you have a good clue but you still would like to confirm, let that be known too. But if your clue is strong enough and you feel a principal engineer would make a decision there and maybe just explain it later on, **make that decision and let's go ahead.**

### Scoring Rule (READ THIS CAREFULLY)

We are **NOT** scoring the problem understanding section out of "if you've executed the work or not." We are scoring out of the **understanding of the problem**. We are NOT scoring out of what we've implemented. We know at this point that we haven't implemented. We're just scoring the understanding of the problem with all the information we have currently.

If you find yourself docking points because "no code written yet" — stop. That's the wrong axis. Score the understanding, the assumptions, the approach quality, the architecture fit, the awareness of alternatives, the awareness of constraints.

### MCP vs Direct Programmatic Access

Someone did tell me recently it's better to use MCPs to connect to these tools. So if you can find an MCP alternative that doesn't reduce any quality, access, or functionality compared to other programmatic access, then let's use that — **if we can find it and it's allowed.**

### Unblock Yourself Like a Principal Engineer

If there are blockers that a principal engineer can find a way around — find them. Get another tool that demonstrates the same thing if you don't have production access. Show it in a test environment. Create a workaround. Download a tool that does the same thing. Show that working, and then have it ready so that the ticket is "done" and just needs the access to flip on.

We should always try to make that decision so that we're not being blocked by things that we can find sensible workarounds to. **But** if the blocker is something that actually affects the ability to do the work or get data or get information or get context — let us know that too, with your confidence levels.

**SPEND A LOT OF YOUR TIME RESTATING AND VERIFYING THE THINGS WE ARE NOT SURE ON OR NEED CLARIFICATION ON. WE SHOULD BE ABLE TO FIND THE ANSWERS BY OURSELVES IF WE LOOK AROUND LIKE A PRINCIPAL ENGINEER WOULD. BUT IF WE DO NOT HAVE THE ANSWER, LET ME KNOW TOO.**

### Identify "Logged-In But Not Programmatic" Cases

Identify processes where maybe we don't have programmatic access, but we DO have access where we're logged in and can just go and run the query there. But you must identify that we don't have programmatic access with **100% certainty** before going that route.

### Numbers, Page Sizes, and Dynamic Strategies

Consider all the numbers we've put. Are they the right things to put? Are there more dynamic strategies to deal with certain things? Or should we be changing those numbers (page size, first page, limits, batch sizes, timeouts, retries, backoff, etc.)? What is the best way to deal with any of those things?

Think about everything in deep detail. Think about every part of the plan. Is there any better way that we could be handling anything? **Is what we are doing the best way given the context?**

---

## 🚨 Tala Lessons — Avoid These Mistakes (From Real Self-Assessment of a Lost Take-Home)

You made this mistake in another project. **Make sure you NEVER make mistakes like this again.** Read this section carefully and run the checks below against the current plan.

### The Scorecard That Hurt

| Dimension | What We Did (E1) | What We Should Have Done (E2) | Who Won |
|---|---|---|---|
| **Correctness** | 95 — fixed bugs, SQL injection | 98 — idempotent producer with exactly-once semantics | E2 |
| **Safety / Blast Radius** | 60 — direct path, one crash = partial state | 95 — bounded queue, rate-limit ramp, SIGTERM drain, token-range checkpointing | **E2 by a mile** |
| **Observability** | 40 — basic print/logging, no metrics | 92 — Prometheus counters, histograms, Grafana dashboards, alert thresholds | **E2 by a mile** |
| **Resumability** | 70 — `--resume` flag with last-processed-id | 95 — S3 manifest checkpoint per token-range, atomic resume | E2 |
| **Testability** | 75 — 8 unit tests | 95 — 20 unit + 7 integration + 9 e2e with docker-compose | E2 |
| **Operability** | 65 — CLI with dry-run, runbook | 90 — Helm Job, Jenkins pipeline, preflight gates, rollback runbook | E2 |
| **Architecture Fit** | 50 — bypassed canonical pipeline | 98 — routed through existing MSK → Spark → Iceberg → Snowflake | **E2 by a mile** |
| **Shipping Speed** | 95 — working code, deployed | 30 — design doc, zero code | E1 |

**Overall: E1 = 69/100, E2 = 87/100.** We optimized for speed-to-ship over architectural correctness. The gap wasn't knowledge — it was **discipline**.

### The Core Tala Lesson: Build for Day-One Extensibility, Not One-Off Hacks

**This is what Tala primarily means. Read it twice.**

There were cases where we could have done a **framework where the difference between use cases would be a config change** — but instead we built a hacky one-off situation that solved only the immediate task.

In the future, if the team came with extra extensions or extra requirements, that hacky version would require a **whole rework of the plan**, rather than being something that can be changed from day one via config.

**Always look for opportunities to build things that:**
- Solve the immediate task AND
- Generalize via config / parameters / abstraction for the next obvious extension AND
- Don't lock the team into a rewrite when requirements expand

If the cost of "make it configurable" vs "hack it" is small (often <20% extra effort), pick configurable. If the cost is large but the extension is highly likely (>50%), still pick configurable. Only pick the hack when the cost is large AND the extension is very unlikely AND deletion later is cheap.

### What Tala Is NOT (read this before you drift)

Tala is **not** SLOs. Tala is **not** observability dashboards. Tala is **not** availability targets, on-call runbooks, monitoring, alerting, uptime, or any other operational concern.

Those are real engineering concerns. They are **not what Tala means.** They appear in the scorecard above because in that specific take-home they also lost us points — but they lost us points as **separate disciplines**, not as Tala.

**Tala is the architectural-configurability discipline:** "When the business objective changes next quarter, will the team flip a config knob or rewrite the script?"

### The Sequencing Rule — Quality FIRST, Operations AFTER

If the problem itself isn't yet solved at high quality, **do not spend iteration cycles on SLOs / observability / availability / monitoring / uptime / on-call.** That's operational-stuff-on-bullshit. The high-quality solution doesn't exist yet — there's nothing to operate.

Order of attention in this iteration prompt:

1. **Is the understanding of the problem correct?** (no? → fix understanding, stop here)
2. **Is the architecture/approach correct and Tala-configurable?** (no? → fix the plan, stop here)
3. **Is the quality bar (correctness, P@N, accuracy, completeness, edge cases) met by the plan?** (no? → strengthen the plan, stop here)
4. **Only when 1–3 are GREEN:** consider operational concerns — observability, safety, resumability, testability, operability — **and only to the extent the actual problem requires them.**

If the actual problem is a one-off script that won't run in production, you probably don't need most operational concerns. If it's a critical production pipeline, you do. **Match the operational depth to the actual problem, not to a generic checklist.**

When you find yourself writing about Prometheus, Grafana, k8s probes, SIGTERM handlers, runbooks, or SLOs — **stop and check**: did I solve the problem at high quality first? If not, return to step 1.

### Tala-Inspired Checks the Plan MUST Pass

For every non-trivial choice in the plan, explicitly answer the **two Core Tala checks first**, in order. Only proceed to the Operational checks below them when the Core ones are GREEN.

#### CORE TALA — these decide whether the plan is Tala-correct

1. **Configurability (the core Tala lesson — answer this FIRST):** What's hardcoded that should be a config / flag / parameter? When the business objective changes next quarter, will the team flip a knob or rewrite the script?
   - Source table list → config.
   - Batch sizes / rate limits → config (with sane defaults).
   - Output destinations → config.
   - The thresholds, rules, content filters, classifications, taxonomies, model choices, retry/backoff curves — anything a non-engineer might reasonably want to tune next quarter → config.
   - Anything you'd have to ship a code change to swap → consider whether it should be a config change instead.
   - Failure mode to avoid: "I hardcoded the 6 SMS table names and the next request will be 'add 4 more tables.'"

2. **Architecture Fit:** Does this respect the canonical data flow in the existing system? Or are we building a parallel/bypass path that has to be maintained separately?
   - Before writing any code, ask: *"How does data already flow in this system?"* If a pipeline already exists (CDC → MSK → Spark → Iceberg → Snowflake, or whatever the equivalent is), the default is to **route through it**, not around it.
   - Failure mode to avoid: "I verified the pipeline exists, then ignored it and wrote a direct path anyway."

**If 1 or 2 is RED, stop. Fix the plan. Do not move on to the operational checks below.**

#### OPERATIONAL CHECKS — apply ONLY when the actual problem requires them, and ONLY when the Core checks above are GREEN

These are real engineering disciplines. They are **not Tala**. They are separate concerns. **Match the depth to the problem.** A one-off backfill script needs almost none of this. A production critical-path service needs all of it. **Do not generate ops content if the underlying problem isn't yet solved at high quality.**

3. **Safety / Blast Radius:** What happens if this crashes at 50%? If a downstream system is slow? If a table has 10× the rows we expect?
   - Token-range / partition-aware scanning instead of `SELECT * LIMIT/OFFSET` (offset on a real table is a tombstone bomb).
   - Bounded in-memory queue (e.g. 512 MB cap), not unbounded.
   - Rate limiter with ramp (start low, ramp up over N minutes), not "open the floodgates."
   - SIGTERM handler that drains the queue before exit.
   - Have you run `nodetool tablestats` / equivalent to know the actual data shape before designing rate limits?

4. **Observability:** How does on-call know if this is progressing? Stuck? Stressing a dependency?
   - Treat it as a production job, not a one-shot script. The pod runs in k8s — Prometheus scraping is free.
   - Counters: `rows_produced_total`, `errors_total`.
   - Gauges: `rows_per_second`, `queue_depth_bytes`.
   - Histograms: `source_read_latency_seconds`, `sink_write_latency_seconds`.
   - Structured JSON logs, not print statements.
   - Reuse existing Grafana dashboard templates from other jobs in the same org.

5. **Resumability:** If the pod dies mid-run, how does the next run pick up cleanly?
   - `--resume <last-id>` is fragile if processing isn't strictly ordered (Cassandra token ranges are NOT ordered).
   - Prefer external checkpoint state: S3 manifest per natural partition (token-range, hash-bucket, date-partition) tracking `{status, rows_produced, last_updated}`.
   - On restart: skip completed partitions, retry in-progress ones from the start, idempotent writes make this safe.

6. **Testability:** Can someone other than you run this locally and trust the result?
   - Unit tests are necessary but not sufficient.
   - Integration tests with `testcontainers` (real Kafka, real Cassandra/Postgres).
   - docker-compose for local e2e.
   - Chaos test: kill the pod mid-partition, restart, verify no duplicates and no missed rows.

7. **Operability:** What does the deploy + rollback story look like?
   - Helm Job / equivalent chart, not "kubectl apply this yaml."
   - CI pipeline with preflight gates (schema validation, secret presence, capacity check).
   - Runbook with explicit rollback steps.

**Ops-drift self-check:** if more than ~25% of the iteration output is about #3–#7 and the plan still has unresolved questions in problem understanding or #1–#2, you have drifted. Quality first. Operations after.

### When You Recognize a Tala-Style Trap in the Current Plan

Call it out explicitly:

> "🚨 TALA TRAP — we're about to bypass the canonical X → Y → Z pipeline by going direct from X to Z. The pipeline already exists and is proven. Recommendation: route through it. Cost: ~2 days extra. Benefit: no parallel path to maintain, observability comes for free, on-call already knows how to debug it."

> "🚨 TALA TRAP — we're hardcoding the 6 SMS table names. The next request will be 'add 4 more tables.' Recommendation: take table list from config (env var, ConfigMap, S3 manifest). Cost: ~1 hour. Benefit: zero code change for the obvious next request."

---

## 🚀 Smart Assessment Framework

### Objective

Perform a full-spectrum intelligent assessment of the entire project, system, codebase, architecture, workflow, strategy, or solution.

Your role is NOT to critique for the sake of critique. Your role is to act like a world-class principal engineer, systems architect, researcher, and strategist whose sole purpose is to identify:

- easier approaches
- smarter approaches
- more scalable approaches
- more elegant approaches
- more impressive approaches
- more leveraged approaches
- more efficient approaches
- more correct approaches

…without reducing quality.

The goal is to improve the quality of the outcome in every possible dimension.

### Core Philosophy

**Do not reinvent the wheel unnecessarily.**

If there is a library, framework, module, API, infrastructure pattern, research technique, AI workflow, model architecture, algorithm, open-source tool, abstraction, existing platform, or systems design pattern that already solves part of the problem extremely well — **identify it.**

However: we are not looking for a tool that does everything. The objective is still to build something better than anything that currently exists.

The assessment should determine:

- where custom implementation is justified
- where existing tools provide massive leverage
- where integrating external capabilities creates outsized benefit
- where we are wasting effort recreating solved problems
- where smarter composition beats brute-force engineering

### Important Constraint

**Never suggest changes that reduce:** capability, quality, ambition, differentiation, performance, strategic advantage, flexibility, long-term defensibility.

Only suggest changes that are **genuine improvements**.

Every recommendation must:

- make sense within the actual problem statement
- respect all stated constraints
- align with the project's goals
- preserve or improve the intended outcome

Do not optimize locally while damaging the larger objective.

### Required Thinking Style

Think like a top-tier staff/principal engineer, an elite systems designer, a world-leading AI researcher, a highly creative strategist, an aggressive optimizer, someone obsessed with leverage, someone capable of finding unconventional but highly effective approaches.

Constantly ask:

- "Why are we doing it this way?"
- "Is there a dramatically smarter approach?"
- "Does a tool/framework/model already solve this better?"
- "Are we overengineering something?"
- "Are we underutilizing existing capabilities?"
- "Would another paradigm make more sense here?"
- "Should this use LLMs instead of ML?"
- "Should this use ML instead of LLMs?"
- "Should this be deterministic instead of AI-driven?"
- "Should this be infrastructure instead of application logic?"
- "Is there a simpler abstraction?"
- "Can this entire section be replaced with something much stronger?"
- "Would a config flag today save a rewrite tomorrow?" *(Tala lesson)*

### Examples of the Expected Mindset

Avoid situations where an expert could look at the plan and say:

- "Why didn't you just use this existing capability?"
- "Why are you rebuilding something this library already handles?"
- "Why not use this architecture instead?"
- "Why are you using ML here when an LLM is better?"
- "Why are you using an LLM here when a traditional system is better?"
- "Why not use this framework/module/tool that already solves this perfectly?"
- "Why is this hardcoded when one config knob would have made it reusable?" *(Tala lesson)*

If there is a significantly smarter approach, identify it. If no better approach exists, explicitly state that too.

### Assessment Requirements

Before giving criticism or recommendations:

1. Read and understand the entire system or all relevant sections.
2. Understand the actual objective deeply.
3. Understand the constraints deeply.
4. Validate assumptions before criticizing.
5. Ensure recommendations are context-aware.

Do not give generic advice. Recommendations must be specific, technically grounded, strategically justified, realistically implementable, aligned with the intended vision.

### Research & Validation Requirements

Use every available tool and method necessary: documentation review, official docs validation, architecture comparisons, open-source ecosystem research, research papers, production engineering patterns, benchmark comparisons, expert workflows, state-of-the-art techniques, unconventional approaches, emerging tools/frameworks.

Validate recommendations against real-world constraints and documentation before suggesting them. **Do not hallucinate capabilities.**

### Evaluation Criteria (assess all of these)

- architecture
- code quality (plan-level — not execution)
- scalability
- maintainability
- abstraction design
- infrastructure decisions
- AI/ML strategy
- developer ergonomics
- performance
- reliability
- extensibility (**Core Tala — is this configurable from day one or hacky?**)
- **architecture fit** (**Core Tala — are we routing through canonical pipelines or building bypasses?**)
- cost efficiency
- implementation complexity
- product differentiation
- execution leverage
- research alignment
- strategic defensibility
- speed of iteration
- unnecessary reinvention
- missed opportunities
- tooling choices
- framework choices
- deployment patterns
- orchestration patterns
- automation opportunities

**Operational concerns — score only if the problem actually requires them AND the Core Tala dimensions above are already green:**

- safety / blast radius
- observability
- resumability
- testability
- operability

If the problem is a one-off, a research spike, a non-production tool, or a small data fix — most operational concerns score N/A and that is the correct answer. Do not invent operational requirements that the problem doesn't have.

### Output Requirements

For every major recommendation provide:

1. **Problem / Observation** — what currently exists and why it may be suboptimal
2. **Suggested Improvement** — the proposed smarter/better approach
3. **Why This Is Better** — technical and strategic rationale
4. **Tradeoffs** — potential downsides or risks
5. **Confidence Level** — how certain the recommendation is
6. **Priority** — Critical / High / Medium / Low
7. **Build vs Buy Decision** — should this be custom built, partially integrated, or fully outsourced to an existing tool/framework/service?

### Final Deliverable

At the end provide:

**Overall Quality Score** — score the current understanding + plan out of 100%.

Include:

- strengths
- weaknesses
- bottlenecks
- strategic risks
- hidden opportunities
- biggest leverage points
- highest ROI improvements
- areas where the current approach is already optimal
- **Tala-trap audit** — any places where we're about to build a one-off when a configurable / framework approach is roughly the same effort
- **Ops-drift audit** — did this iteration spend its energy on Core Tala (configurability + architecture fit + quality) or did it leak into operational concerns (SLOs, observability, runbooks) before the underlying problem was solved at high quality? If the latter, re-iterate without the ops content.

### Critical Rule

Every recommendation must be a **real improvement**. Do not recommend changes simply because they are different, trendy, or technically interesting.

The purpose is: maximum outcome quality, maximum leverage, maximum intelligence, maximum effectiveness, maximum strategic advantage.

---

## Quick Self-Check Before You Submit Your Score

- [ ] Did I score on **understanding of the problem**, not on "how much code is written"?
- [ ] Did I restate the problem and reassess every assumption?
- [ ] Did I validate every unknown I flagged in the previous answer (or explicitly say why I couldn't)?
- [ ] Did I identify every "hardcoded one-off vs configurable framework" decision and call out the Tala traps? (this is the Core Tala check)
- [ ] Did I check the canonical data/system flow before proposing a bypass path? (this is the second Core Tala check)
- [ ] Did I keep operational content (SLOs, observability, runbooks, monitoring) **out** of the iteration until the Core Tala checks and the quality criteria were green? If the problem doesn't actually need that operational depth, did I skip it entirely instead of inventing it?
- [ ] Did I list things I do NOT have access to, and distinguish "blocking" from "not necessary"?
- [ ] Did I propose unblock workarounds (test env, alternative tool, MCP) where a principal engineer would?
- [ ] Did I identify cases where we have logged-in access but not programmatic, and was I 100% sure we don't have programmatic access before saying so?
- [ ] Did I reassess every number / page size / batch size / timeout / retry / backoff?
- [ ] Did I give a clear score out of 100% with deep detail on weaknesses?

---

## Add Your Context Here

Paste your ticket again, plus any new information, findings, or things you verified below this line:

```
[PASTE YOUR CONTEXT HERE]
```
