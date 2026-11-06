# Newcomer Solution Walkthrough — Cold-Reader Explanation And Evidence Audit

Use the **Newcomer Solution Walkthrough** when a newcomer, reviewer, interviewer, or maintainer must understand the whole result without the original chat. It is both an explanation and an audit. Scale it down for a small change.

Default output is chat in manageable parts. Create a durable document only when explicitly requested.

## Inputs And Coverage

Gather what exists rather than asking the user to restate it:

- Original brief, acceptance criteria, rubric, and non-goals.
- Both ticket documents and current handoff.
- Exact source revision, diff, untracked deliverables, fixtures, configuration, tests, scripts, CI, generated artifacts, and run evidence.
- Relevant experience, meeting/PR corrections, retrieved documentation, and intended audience.

Label claims **Specified**, **Runtime-verified**, **Inferred**, or **Unknown**. List unavailable inputs and coverage limits. Do not rerun settled engineering rounds merely because this walkthrough mentions evidence.

## Procedure

### 1. Orient the newcomer

State project, exact revision/artifact, audience, source-only versus executed review, scope, and exclusions. Explain:

1. What was broken, missing, or requested.
2. Who needs it and what observable success means.
3. Explicit constraints versus assumptions.
4. What was deliberately not solved.
5. The chosen solution in one plain-language paragraph.

Define necessary domain terms on first use. The goal must be understandable before class or service names appear.

### 2. Inventory every artifact

Derive the inventory from the filesystem, version control, build configuration, and brief—not memory.

| Path/artifact | Supplied/created/modified/generated/external | Purpose and interface | Producer → consumer | Why separate | Verification/not read |
|---|---|---|---|---|---|

Include source, tests, fixtures, config templates, lockfiles, migrations, scripts, CI, docs, generated output, packaged deliverables, and local-only files. Explain what breaks if each meaningful item is removed. Directory-level grouping is allowed only when members share producer/purpose and enumeration/exclusions are explicit. Never expose secrets.

Flag unexplained files rather than inventing a rationale.

### 3. Explain behavior and boundaries

Describe components, normal input-to-output flow, failure/retry/recovery, data/API contracts, persisted state, identity/units, trust boundaries, sources of truth, and safe run/test/change paths. Use a small text diagram only where every arrow is real; label proposed arrows or omit them.

Walk one concrete example using permitted real or synthetic values.

For every meaningful boundary give its actual justification: ownership, contract, side-effect isolation, demonstrated reuse, difficult-core testability, generated-versus-handwritten separation, or required deliverable. Challenge forwarding-only and single-consumer splits. State whether each is justified, marginal, or over-engineered.

### 4. Account for choices and practices

| Tool/feature/practice | Exact use | Why chosen | Real alternative | Evidence | Limitation |
|---|---|---|---|---|---|

Include languages/versions, frameworks, libraries, CLIs, data systems, tests, validation, and orchestration only if actually used. Do not retroactively invent alternatives; label post-hoc comparison.

For important standards distinguish explicit requirement, retrieved external standard, observed project convention, inference, preference/tradeoff, and Unknown. “Industry best practice” is not evidence.

### 5. Trace requirements

Split compound original criteria into independently testable rows:

| ID | Exact requirement/criterion | Implementation behavior/location | Verification | Covered/Partial/Missing/Not verifiable | Limit |
|---|---|---|---|---|---|

A filename is not proof. Label genuinely necessary implicit workflow support separately. Invert the matrix: identify delivered features with no requirement and classify justified support or possible over-engineering. Preserve supplied weights and focal points.

### 6. Separate real behavior from doubles

| Behavior | Real dependency exercised? | Double/fixture used | What result proves | What remains unproven |
|---|---|---|---|---|

Cover mocks, fakes, emulators, local substitutes, recorded responses, and sample data. State whether they ship and whether the real integration ran. A POC or passing mock is not production parity.

### 7. Report execution and the honest remainder

| Command/action | Revision/environment | Observed result | Proves | Does not prove | Evidence |
|---|---|---|---|---|---|

Include failed runs. Separate **Verified now**, **Previously observed**, **Unverified**, and **Not runnable here**. Exit code zero alone is not correctness.

Surface omissions, unread inputs, bugs, stubs, disabled checks, unfinished paths, technical debt, rejected/unexplored alternatives, tradeoffs, privacy/security/licensing/cost/portability concerns, and conditions that would make the design wrong later.

## Delivery And Continuation

Deliver in this order, adjusting only for audience:

1. Orientation.
2. Architecture and workflow.
3. File/artifact inventory.
4. Decisions, tools, separation, and tradeoffs.
5. Requirements and evidence.
6. Honest remainder and next checks.

After every incomplete part:

```text
CONTINUATION STATE
Project / revision / audience:
Next part:
Sources read / unread:
Requirements covered / uncovered:
Open evidence checks:
Claims not yet made:
Artifacts still to inspect:
Exact next action:
```

Resume at the exact action; do not restart. This chat state is not a reason for another file.

## Completion

The walkthrough passes only when a cold reader can explain the problem and solution, every in-scope artifact and requirement is accounted for, component boundaries and tools have rationale, doubles are distinguished from real integrations, important claims have evidence, failures and omissions are visible, and run/verify instructions are usable. Route defects to 03/04 or 06/05 rather than hiding them in prose. A fresh-context walkthrough can provide independent review; the author's second reading is self-review.
