# Programmatic Access — Least Privilege And Proof

Use before context acquisition or whenever a repository, board, browser, cloud account, meeting source, or operational system is needed. This file defines intent and procedure; it does not claim an integration exists.

Harness-specific connection instructions belong in `CAPABILITIES.md` and `adapters/` when available. A documented adapter is **Specified**, not Runtime-verified access.

## Boundaries

1. Request only the resources, scopes, and duration needed for the task.
2. Prefer official CLI/API, then approved MCP/browser session, then lawful manual export.
3. Never bypass SSO/MFA, device policy, authorization, sandbox, or approval.
4. Keep secrets in approved stores and reference names only. Never expose tokens, cookies, signed URLs, private keys, or connection strings.
5. Begin read-only. Read access never implies write authority.
6. Do not exfiltrate company code, data, transcripts, logs, or documents to unapproved services.
7. Company AI, data, export, recording, retention, and acceptable-use policies bind. Unknown policy is a gap, not permission.
8. A logged-in browser is not authority to read everything or approve prompts on the engineer's behalf.

## Access Inventory

Record each exact resource scope in `ACCESS.md` or a chat fallback:

| Status | Meaning |
|---|---|
| Documented | An official route is known. |
| Configured | A non-secret profile/client appears configured. |
| Runtime-verified read | A harmless read succeeded for this exact resource, with evidence/time. |
| Write authorized | Exact action, target, approver, validity, and rollback are recorded. |
| Blocked/unavailable | Missing entitlement, configuration, policy, network, capability, or source. |
| Out of scope | Not needed for the current purpose. |

Account-level identity does not prove every repo, channel, project, namespace, or row is accessible.

## Procedure

### 1. Derive minimum demand

From role and active tickets list needed categories and first harmless reads:

| Category | First read |
|---|---|
| Code/review | Identity, repo metadata, exact file/PR |
| Board | Permitted project, assigned issue, workflow metadata |
| Team chat | Permitted channel metadata, named thread |
| Meetings | Event metadata or supplied approved notes/transcript |
| CI/CD | Relevant pipeline and run metadata |
| Cloud/platform | Caller identity, account/context, read-only describe |
| Observability | Bounded service query/dashboard |
| Data | Catalog/schema before rows; aggregate/synthetic before sensitive data |
| Knowledge | Exact document and revision |

Do not connect a category merely because it exists.

### 2. Check policy and route

Identify AI/tool policy, data classification, approved clients, export constraints, and access-request path. Prefer the narrowest official route. Read actual docs/help/schema before using flags or endpoints.

### 3. Verify with a read ladder

Stop at first failure:

1. Client/version/help and non-secret configuration shape.
2. Current identity and permitted account/context.
3. Exact resource metadata.
4. Smallest bounded relevant read.
5. Schema before data; aggregate or synthetic data before sensitive rows.

Record redacted operation, exact scope, result class, timestamp, evidence pointer, and limitations.

### 4. Separate writes

Before any write establish exact target/action, environment, authority, approver, reversibility, dry-run, blast radius, timeout, and rollback. External messages, PRs, commits/pushes, ticket transitions, recordings, invites, notifications, and production changes require the engineer's approval for that action.

### 5. Handle failure honestly

Classify the failure and do not retry in a tight loop, broaden scope, or switch to a bypass. Choose investigate, safe POC, ask-and-continue, or stop. Continue unaffected work.

## Browser And Desktop

Confirm the correct company account and permitted resource. Limit navigation to named tickets, threads, channels, repositories, calendars, or dashboards. Do not open unrelated private messages, personal accounts, HR data, or confidential channels. Read complete relevant threads and later corrections rather than search snippets.

Never click send, join, record, share, delete, approve, commit, push, or change settings without the required authority and explicit engineer approval.

## Board Fallback

When no live approved board read exists:

```text
Board source: manual snapshot supplied by engineer
Project / filters / assignees:
Snapshot timestamp and timezone:
Known omissions:
Next reconciliation:
```

Mirror only needed fields into `TICKETS.md`, preserve issue keys, and label them manual snapshot. Never call the snapshot live.

## Access Request Draft

```text
Purpose / ticket:
Minimum exact resource and scope:
Read or exact write operation:
Official route and duration:
Policy/approval reference:
Verified already:
Still blocked:
Safe work continuing:
```

Do not request “full access to everything.” Present the draft for engineer review; never send automatically.

## This File Teaches Itself — Record The Route That Worked

`ACCESS.md` is self-reflexive. When something **blocks** you, record the blocker with the exact error and what you tried. When something **unblocks** you — the right URL behind the Okta tile, the VPN profile that makes kubectl resolve, the browser profile that holds the session, the token scope that finally read the board — record the working route immediately, with the date:

```text
| Resource | Working route (steps, not secrets) | Verified | Failed routes (why they failed) | Reverify when |
```

The failed routes matter as much as the working one: the next chat should never re-walk a dead end. Every future session reads this file **before** attempting a connection and reuses the recorded route instead of rediscovering it. If a recorded route stops working, don't delete it — mark it broken, record the new one, and keep the history. This file is how "we spent two hours getting Grafana access" becomes a two-minute step for every ticket after the first.

## Done For Current Scope

Every needed source has a purpose and accurate resource-level state; policy and secrets boundaries are respected; writes are separately authorized or absent; board freshness is honest; every gap has safe continuation. Update only `ACCESS.md` or its chat fallback, not another credential register.
