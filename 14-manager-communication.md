# Manager Communication — Concise Drafts, Human Approval

Use for manager/Slack updates, informed questions, blockers, decisions, meetings, 1:1 feedback, PR summaries, commit messages, and pushes. Every outward-facing item is a draft until the engineer approves the exact action.

**Never send, post, schedule, react, invite, transition, commit, or push automatically.** Do not say an action occurred before Runtime-verified evidence exists.

## Inputs And Need

Use the original goal, current ticket state, live status, actual audience/channel, team conventions, disclosure/confidentiality policy, and desired outcome. Verify timestamps, links, metrics, and estimates before drafting. Do not manufacture an update when nothing material changed.

First exhaust reasonable self-service investigation: ticket, repo, history, runbooks, config, logs, board, and safe experiments. Ask only for human-owned context, authority, or scope.

Write internally:

- **Purpose:** what should the recipient know or do?
- **Evidence:** what is Specified, Runtime-verified, Inferred, or Unknown?
- **Ask:** decision, help, information, or no action?
- **Recommendation:** what should happen next and why?

## Style Profile

Default to direct, calm, concise professional language: normally two to six sentences for routine updates. Preserve decision, evidence, impact, and next step; brief does not mean cryptic.

An explicit user-provided style profile overrides the default style where safe. If the user supplies **brief professional Nigerian English**, apply that requested register naturally and respectfully. Do not infer nationality or imitate a culture from incomplete evidence, use stereotypes, or label the register broken English.

Honor explicit user punctuation preferences as preferences; otherwise use natural punctuation appropriate to the channel. There is no arbitrary global ban on hyphens, commas, or other punctuation. Never let style hide uncertainty, required disclosure, or substance.

## Draft By Situation

| Situation | Include | Avoid |
|---|---|---|
| Progress | State, verified outcome, next step, useful ETA, blocker | Tool diary, repeated background |
| Review | Change, link, verification, focused review request | Unsupported “done” |
| Direction change | New evidence, old/new understanding, plan impact | Defending the old choice |
| Blocker | Outcome blocked, age, checks, workaround, precise help, impact | Blame or vague urgency |
| Decision | Recommendation first, decisive tradeoff, real alternatives, flip condition | Unranked option menu |
| Meeting | Objective, needed attendees, short agenda, pre-read, decision | Meeting for discoverable information |
| 1:1 | Quality, quantity/scope, integration, examples, commitments | Activity-count comparisons |

Routine pattern:

```text
[Ticket] is at [current state]. [Verified result] is complete; I’m now [next step]. [ETA if useful]. [Blocker/decision or “No blockers”].
```

Blocker pattern:

```text
I’m blocked on [outcome] because [verified cause]. It has been open since [time]. I checked [evidence] and am continuing [independent work], but [part] needs [person/decision]. I recommend [option]; without it, [impact].
```

For a multi-day blocker include age and new information; do not resend an unchanged note daily.

## Commits And Pushes

For every proposed commit:

1. Inspect the complete diff and current repository conventions.
2. Validate that message scope matches actual changes and verification.
3. Draft a concise message in the requested/team style, without AI-sounding narrative or false authorship.
4. Show the engineer the message, files, and relevant test evidence.
5. Obtain explicit engineer approval for that commit.

For every push, separately show branch, remote, commits, and remaining risk, then obtain explicit approval for that push. Approval for a commit is not approval for a push; approval for one action is not blanket future authority.

## Meetings And Feedback

Draft a meeting only when it advances a real decision, conflict, or handoff. Include objective, attendees and why, agenda, preparation, and open questions. Recording/transcription requires policy and consent through `12`; an invite is never sent automatically.

For 1:1s ask separately:

- How is the technical quality and review burden of my recent work?
- Is the quantity/scope and prioritisation appropriate for my role?
- How is my communication, reliability, review, and team contribution?
- What is one behavior to continue and one to change, with examples?

Record commitments without defensiveness and without turning general reassurance into “no concerns.”

## Output

Return only useful material:

1. Whether communication is warranted now.
2. Recipient/channel/purpose.
3. One ready-to-review draft.
4. Options/recommendation when a decision is needed.
5. **Confirm before action:** names, dates, links, estimates, policy-sensitive content, diff/branch/remote, or consent.
6. Optional shorter version only when substance survives.

No routine communication file is created. Durable stakeholder preferences enter `EXPERIENCE.md` through the proper memory path with source and retirement trigger.

## Completion Check

The draft is current, concise, evidence-based, informed by investigation, and styled from explicit preferences rather than stereotypes. Every external send, post, invite, notification, commit, and push awaits the engineer's explicit approval.
