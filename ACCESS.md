# ACCESS — Approved Connections, Scope, And Evidence

Template for one company/workspace. Replace bracketed fields only with verified or engineer-supplied information. Delete no unresolved rows silently. This file stores **references and status, never secret values**.

No row below grants access or proves a live integration. Follow `11-programmatic-access.md` before use.

---

## 1. Scope and verification posture

| Field | Value |
|---|---|
| Company / workspace | `[name]` |
| Engineer / role / team | `[name / role / team]` |
| Access purpose | `[onboarding scope or active ticket]` |
| Approved environments | `[local / development / staging / production, as authorised]` |
| Default permission | `Read-only; writes require separate authority` |
| Last reviewed | `[YYYY-MM-DD HH:MM timezone]` |
| Reviewed by | `[engineer / agent session]` |

### Policy boundaries

| Policy / constraint | Source pointer / revision | What it permits or prohibits | Last checked |
|---|---|---|---|
| AI and approved tools | `[path or URL]` | `[summary]` | `[date]` |
| Data classification / export | `[path or URL]` | `[summary]` | `[date]` |
| Recording / transcription | `[path or URL]` | `[summary]` | `[date]` |
| Production change / approval | `[path or URL]` | `[summary]` | `[date]` |
| Retention / deletion | `[path or URL]` | `[summary]` | `[date]` |

If a policy is unknown, write `unknown — do not perform the affected action until resolved`; do not write “allowed.”

## 2. Connection inventory

Duplicate one row per required resource scope. A verified account-level row does not prove access to all resources.

**Status values:** `documented` · `configured` · `verified read` · `write authorised` · `blocked` · `unavailable` · `out of scope`.

| ID | System / exact resource | Purpose / ticket | Official route | Identity / profile reference | Scopes / role | Status | Verified read + evidence pointer | Observed at | Owner / next action |
|---|---|---|---|---|---|---|---|---|---|
| A-001 | `[Git host / org / repo]` | `[why needed]` | `[CLI / API / MCP / browser / export]` | `[non-secret profile name]` | `[minimum role]` | `[status]` | `[harmless check; log/path]` | `[timestamp]` | `[gap owner/action]` |
| A-002 | `[Jira / project / board]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-003 | `[Slack / channel / thread]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-004 | `[Calendar / meeting source]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-005 | `[CI/CD / project / pipeline]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-006 | `[Cloud / account / namespace]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-007 | `[Observability / service view]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |
| A-008 | `[Data platform / schema]` | `[why needed]` | `[route]` | `[reference]` | `[scope]` | `[status]` | `[evidence]` | `[timestamp]` | `[owner/action]` |

Remove example rows only when replacing them with real scoped entries; never replace unknown status with success.

## 3. Secret references

Record only the approved location and non-secret identifier. Do not paste tokens, cookies, passwords, private keys, secret ARNs with sensitive embedded values, signed URLs, or connection strings.

| Reference ID | Used by connection | Approved store / helper | Non-secret key or profile name | Owner | Rotation / expiry, if supplied |
|---|---|---|---|---|---|
| S-001 | `[A-###]` | `[secret manager / credential helper / env var name]` | `[reference only]` | `[team/person]` | `[date or unknown]` |

## 4. Read verification log

Keep bounded evidence of what was actually checked. Redact sensitive output before storing a pointer.

| Timestamp | Connection | Redacted operation | Exact resource scope | Result | Evidence pointer | Limitations |
|---|---|---|---|---|---|---|
| `[timestamp]` | `[A-###]` | `[identity / metadata / schema / bounded get]` | `[scope]` | `[success/failure]` | `[path/log]` | `[what this did not prove]` |

## 5. Write authority register

Read access does not belong here. If no writes are authorised, retain the heading with `No write authority recorded.`

| Connection | Exact action / target | Environment | Authority / approver | Valid until | Dry-run / rollback | Engineer approval required | Status |
|---|---|---|---|---|---|---|---|
| `[A-###]` | `[specific write]` | `[env]` | `[source]` | `[timestamp]` | `[method]` | `[yes/no]` | `[status]` |

## 6. Access gaps and safe continuation

| Gap / connection | Blocker class | Decision or work affected | Safe work continuing | Request / owner | Local POC boundary, if any | Next review |
|---|---|---|---|---|---|---|
| `[gap]` | `[investigate / prototype / ask-and-continue / stop]` | `[impact]` | `[independent work]` | `[owner/action]` | `[synthetic/local only; not proven]` | `[date/trigger]` |

### Access request draft

```text
Purpose / ticket: [ticket and purpose]
Minimum resource and scope: [exact resource]
Read or exact write operation: [operation]
Official route requested: [API / CLI / MCP / browser / export]
Duration needed: [duration]
Policy or approval reference: [pointer]
Verified already: [read checks completed]
Still blocked: [specific gap]
Safe work continuing meanwhile: [work]
```

## 7. Manual Jira / board fallback

Use only when a live approved board connection is not verified. A manual snapshot is not live state.

| Field | Value |
|---|---|
| Source type | `Manual snapshot supplied by engineer` |
| Board / project | `[name/key]` |
| Snapshot taken at | `[timestamp and timezone]` |
| Filters / assignees included | `[scope]` |
| Known omissions | `[comments, links, other assignees, etc.]` |
| Export / evidence pointer | `[path, if any]` |
| Next reconciliation | `[date/trigger]` |

Mirror only the needed issue fields into `TICKETS.md`, label them `manual snapshot`, and preserve the issue key. Never claim the board was read or reconciled live.

## 8. Offboarding / revocation checklist

- `[ ]` Remove local tokens through the approved credential helper; do not merely delete this register.
- `[ ]` Revoke temporary grants and delete local exports according to retention policy.
- `[ ]` Stop browser/API/MCP use for the company scope.
- `[ ]` Preserve only approved handover records; remove secrets and sensitive cached output.
- `[ ]` Record revocation evidence and remaining company-owned data locations.

Last revocation check: `[timestamp or not performed]`
