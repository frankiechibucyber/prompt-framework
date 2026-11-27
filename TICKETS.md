# TICKETS — Commitments, Proactive Work, Runtime State, And Continuity

Template for one company/workspace. It records state; it does not create chats, agents, Jira issues, schedulers, locks, or integrations. Use `TICKETS` chat blocks when file-backed state is unavailable.

Keep exactly two working documents per ticket. `EXPERIENCE.md` holds company learning; this registry holds work state and handoffs.

## 1. Registry Posture

| Field | Value |
|---|---|
| Company / engineer / team | `[name]` |
| Orchestrator chat/session | `[title + tool + native reference if supplied]` |
| Board state | `[Runtime-verified connected / manual snapshot / unavailable]` |
| Board source and observed at | `[connection/snapshot pointer + timestamp]` |
| Last reconciliation | `[timestamp]` |
| WSJF scale | `[defined scale]` |

Assigned work and proactive candidates stay separate. Explicit board/manager priority outranks proactive WSJF. Never infer freshness, lateness, performance, or estimates without evidence.

## 2. Assigned Work

| Ticket | Observable outcome | Owner/priority source | Due/cadence | Runtime state | Estimate + basis | Dependencies/blockers | Board observed | Session | Next action |
|---|---|---|---|---|---|---|---|---|---|
| DFNS-INFRA | One-path (Security) take-home: full audit + layered remediation, every fix verified by re-runnable command, complete SOLUTION.md, `git bundle create solution.bundle --all` | Candidate (take-home brief in zip) | Brief says 3–4 h; actual ~4 h across sessions | REVIEW (99/100 after independent hostile review 82→all findings closed + replay-proven; names removed per user; 21/21 green; bundle 29 commits, clone-verified) | ~4 h actual | User-owned: send the bundle | n/a (email/bundle) | Akuna workspace chat | Send `~/Akuna/infra-interview-m/solution.bundle` |
| WIX-SRE | One email reply covering Wix's 4 asks (tech+diagram, 3 dev recs, rollout, AI use), fully defensible in a 2–3 h deep-dive | Jessica Major email, 2026-11-25 13:55 ET | Stated "EOD Thu Nov 19" — past at receipt; confirm real date | REVIEW (rev 12 final: 100/100 given A4; Naija prose style per user; zero hyphens; two independent audits survived; bank Q1–Q29 + build plan) | Done | A4 deadline confirm (user, with Jessica) | n/a (email) | this chat | User sends; then 09 harvest |

Preserve connected board vocabulary where relevant. Otherwise use DISCOVER, UNDERSTAND, PLAN, IMPLEMENT, REVIEW, VERIFY, DOCUMENT, HARVEST, DONE, BLOCKED, PAUSED, CANCELLED.

### At-Risk Commitments

| Ticket | Risk/evidence | Impact | Mitigation/decision | Priority owner informed? (never claim sending) | Next checkpoint |
|---|---|---|---|---|---|

## 3. Proactive Candidates

`WSJF = (Value + Time criticality + Risk reduction/opportunity) / Job size`.

| Rank | Candidate/evidence | Value | Time-crit | Risk/Opp | CoD | Job size/basis | WSJF | Confidence | Approval/why now |
|---|---|---|---|---|---|---|---|---|---|

Re-score only when evidence, urgency, dependencies, or estimates change. Include quick safe wins and do-nothing. A score is a recommendation, not assignment or permission.

When invoked, present ranked assigned and proactive suggestions. Create a scheduler/watch/notification only when requested, authorized, and supported by a Runtime-verified native adapter; otherwise provide a manual cadence. No automatic external alerts.

## 4. Chat/Session Registry

Register every primary ticket session or parallel worker. Naming convention: **`<TICKET-ID> — <short outcome>`**. If the tool cannot rename chats, the engineer does it manually and records the actual title.

| Session | Ticket | Chat/agent title | Tool/workspace | Native reference | Purpose/ownership | Allowed scopes | Started/active | State | Handoff verified |
|---|---|---|---|---|---|---|---|---|---|
| DFNS-INFRA — Security path take-home | DFNS-INFRA | (this chat, Akuna workspace) | Cursor / `/Users/amanaatawodi/Akuna` | n/a | Primary implementation session | `infra-interview-m/` repo, framework ticket docs | 2026-11-27 03:30 ET | Active | DFNS-INFRA-understanding.md R1 |

Rules:

1. One primary implementation session per ticket unless deliberate parallel ownership exists.
2. Workers get cold briefs and non-overlapping artifacts. One writer per artifact.
3. The orchestrator does not assume access to another chat's private context.
4. Checkpoint on pause, compaction, tool switch, budget exhaustion, or handoff.
5. Resume from registry, both ticket docs, relevant experience, and actual repository state.
6. Close only after `09` harvest and ownership reconciliation.

## 5. Runtime Budgets And Recovery

Record for each active node where relevant:

| Ticket/node | Turn limit/used | Time deadline/timeout | Measurable cost used/limit | Retry/stall count | Cancellation path | Checkpoint/recovery |
|---|---|---|---|---|---|---|

Do not invent unmeasurable token or spend values. Two no-evidence rounds trigger a method/frame change; one further stall pauses/blocks. On cancellation or timeout, stop side effects, verify writers/processes stopped, preserve partial artifacts, and record exact recovery. Budget exhaustion is PAUSED/BLOCKED, not DONE.

## 6. Cold-Start Handoff

Copy into the ticket understanding document and update in place:

```text
HANDOFF — <TICKET> — <timestamp>
Session / revision / runtime state:
Objective and Definition of Perfect:
Assigned or proactive + authority:
Settled decisions + evidence + reopen triggers:
Built and verified + exact evidence:
Open work and requirement status:
Blockers + safe continuation:
Active owners/leases:
Turn/time/cost budget and stall count:
Source state + board observation:
Do not redo:
Exact next action:
Cold-start reads:
1. TICKETS registry and this handoff
2. <TICKET>-understanding.md and latest <TICKET>-scoring.md
3. Relevant EXPERIENCE entries
4. Actual repo/docs/PR/runtime sources
```

A cold session is ready only when it can state objective, phase, revision, settled decisions, evidence, owners, budgets, blockers, and next action without the old chat.

## 7. Ticket Closure Checklist

After shipped, partial, blocked, or abandoned work:

- `[ ]` Stop writers and reconcile artifact ownership.
- `[ ]` Run `09-harvest-experience.md` once.
- `[ ]` Record outcome, learning, sources, and retirement triggers.
- `[ ]` Reconcile challenges, standards, feedback, proactive candidates, and board state.
- `[ ]` Close/pause session and preserve exact recovery for unfinished work.
- `[ ]` Stop or retain scheduled/watch behavior only as explicitly authorized and verified.
- `[ ]` Leave commit/push/external updates as drafts unless separately approved and Runtime-verified.

## 8. Orchestrator Output

```text
Assigned commitments at risk:
Next assigned action and priority basis:
Ranked proactive candidates + confidence/approval:
Blockers + safe continuation:
Feedback follow-ups:
Active sessions / stale handoffs / ownership conflicts:
Board freshness:
Budget/stall state:
Memory updates completed/pending:
```
