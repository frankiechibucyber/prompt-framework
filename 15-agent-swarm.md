# Agent Swarm — Real Coordination Or Honest Serial Fallback

Use only when independent research, implementation, review, or tickets benefit from parallelism. The framework's critic/planner separation and ticket gates still apply. Multiple personas agreeing are not a swarm or independent evidence.

Portable coordination intent lives here. Actual delegation, worktree, lock, timeout, cancellation, and budget mechanics belong in `CAPABILITIES.md` and `adapters/`; verify the current surface before dispatch.

## Capability Detection

Probe only what the plan needs and record **Runtime-verified**, **Specified**, **Unavailable**, or **Unknown**:

- Read/edit/run and artifact visibility.
- Delegation and fresh-context isolation.
- Actual concurrency and safe shared-resource limits.
- Workspace isolation and integration route.
- Cancellation, timeout, checkpoints, and recovery.
- Persistent files/tracker access.
- Measurable turn/time/token/cost budgets.

Unknown is not available. Files shared between agents are artifacts, not proof of shared memory. Product names do not establish feature parity.

Choose one mode:

1. **Native parallel:** real workers and controlled concurrency.
2. **Isolated parallel:** separate worktrees/environments plus coordinator integration.
3. **Manual multi-session:** real separate sessions with briefs/results transported by human or authorized automation.
4. **Single-agent fallback:** execute the DAG serially with explicit handoffs.

A fresh context or different reviewer may count as independent when its isolation is established. Same-context role switching is **self-review**. Never fake a worker, parallel result, lock, background task, or second opinion.

## Registry And DAG

Use `TICKETS.md` when available, or the parent ticket's understanding document/chat block. The coordinator is the only registry writer. Each child ticket keeps its two documents.

Each node records:

| Field | Required content |
|---|---|
| ID/objective | Observable outcome |
| Runtime state | Pending/ready/leased/running/review/integrating/blocked/paused/done/cancelled |
| Dependencies | Real producer/consumer edges |
| Inputs/contracts | Exact revisions, schemas, interface versions |
| Owner/leases | One active owner and exclusive artifacts |
| Budget | Turns/time/measurable cost/retries/concurrency |
| Verification | Expected commands/sources and done evidence |
| Result/gaps | Artifact pointers, evidence, residual uncertainty |
| Checkpoint/handoff | Exact next action, updated timestamp |

Build a directed acyclic graph. Every node maps to requirements, has enough settled understanding, and has a consumer. Shared external resources have limits. Integration and final review are explicit nodes. If contracts are guessed, research first rather than dispatching implementation.

## Worker Brief

Every worker receives a cold, self-contained brief:

```text
Node / role / objective / observable done:
Original requirements and current phase:
Exact framework route: 03/04, 06/05, 08, 07, review, or integration:
Inputs: paths, revisions, excerpts, schemas:
Settled decisions and reopen triggers:
Owned open questions and out-of-scope:
Exclusive writable artifacts / read-only artifacts:
Dependencies and contracts:
Tools, permissions, shared-resource limits:
Verification and result format:
Turn/time/cost/retry budgets:
Checkpoint, cancellation, timeout, and stop conditions:
Security, data, disclosure, and approval constraints:
```

Never say “use the conversation above.” Workers do not inherit coordinator context.

## Ownership

- One active writer per artifact.
- Understanding changes go through the designated 04/05/BUILD owner.
- Scoring is append-only by the designated 03/06/SCORE owner.
- Registry and shared memory are coordinator-written serially.
- Separate worktrees do not make a shared database, deployment, migration, or generated output safe.
- A lease is real only if enforced by harness or coordinator discipline; otherwise call it exclusive assignment.
- Lease expiry does not permit reassignment until the old writer is stopped and partial output inspected.

Unexpected writes stop the node for coordinator review.

## Dispatch Loop

1. Re-read registry, ticket state, and current handoffs.
2. Compute ready nodes from dependencies and resource capacity.
3. Rank by explicit priority, unblock value, risk reduction, and cost.
4. Dispatch no more than verified safe concurrency allows.
5. Collect result/checkpoint packages.
6. Validate evidence before marking done.
7. Release stopped owners, update dependents, and continue.
8. Integrate serially and run cross-contract/regression verification.

Result package:

```text
Node / worker / revision:
Work performed and artifacts:
Commands/sources and observed results:
Requirements Covered / Partial / Missing:
Contract changes and deviations:
Failures, stubs, unverified claims:
Budget used where measurable:
Durable lesson candidates:
Recommended route: 03/04 / 06/05 / integrate / review / stop:
Checkpoint and exact next action:
```

The coordinator performs substantive integration, not summary relay. Never silently discard worker output; record adopted, changed, or rejected work and why.

## Budgets, Stalls, Cancellation

Stop a node on verified completion, human-only/approval boundary, budget exhaustion, ownership/permission violation, changed contract, repeated no-evidence attempts, or safety cancellation. Two no-evidence rounds trigger a method/frame change; one further stall pauses or blocks the node. Separately, the second failure of the same hypothesis/approach stops that worker's approach for proven-method research and a strategy change; do not dispatch repeated variations of the same guess across workers.

On cancellation/timeout: stop new side effects, use the verified cancellation surface, ensure writers stopped, preserve artifacts/errors/checkpoint, and record recovery. Do not blindly retry non-idempotent work. Budget exhaustion is PAUSED/BLOCKED, never At ceiling.

The swarm finishes only when all required nodes are integrated and verified, or stops partial/blocked with no independent ready work remaining. Harvest experience once per closed ticket through `09`, after workers stop. External updates, commits, and pushes remain human-reviewed drafts requiring approval.
