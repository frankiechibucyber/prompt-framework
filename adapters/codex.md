# OpenAI Codex Adapter

**Evidence:** Specified from official documentation, retrieved 2026-11-02 and spot-checked 2026-11-03. **Behavioral validation: Not tested.** Use `../CAPABILITIES.md` and `../15-agent-swarm.md`; detect ChatGPT app, Codex CLI, IDE, local, or cloud surface before dispatch.

## Native Discovery

- Inspect multi-agent tools, subagent threads, `agents.enabled`, concurrency cap, built-ins, custom agents, worktrees, sandbox/approvals, and cancellation.
- Built-ins are `default`, `worker`, and `explorer`. Custom standalone TOML files under `.codex/agents/` or `~/.codex/agents/` require `name`, `description`, and `developer_instructions`.
- Custom agents can change model settings/instructions and disable supported capabilities or skills. They inherit parent permissions, provider, MCP servers, and sandbox; their files cannot override those boundaries.
- Resolve global/project `AGENTS.override.md` and `AGENTS.md` per directory from root to cwd. Later/closer guidance overrides earlier guidance; combined project guidance has a default 32 KiB limit.

## Preflight

Record client/version, agent types, actual thread cap, parent sandbox and permission mode, effective AGENTS chain, managed worktree/cloud environment, hook trust/failure behavior, memories flag, MCP/browser tools, and background/cancellation lifecycle.

Set sandbox and approval controls on the **parent** before delegation. Instructions saying “read-only” do not create a read-only sandbox. Include all applicable instructions and contracts in the cold brief.

## Execution, Isolation, And Fallback

Preferred: native parallel for read-heavy exploration, tests, and review; managed worktrees or isolated cloud workspaces for writers.

- Give each writer a verified separate workspace and record base revision, branch/worktree, environment, and merge owner. Avoid concurrent writers in one checkout.
- `.worktreeinclude` can copy explicitly listed ignored files. Treat it as a data/provenance boundary: copy only necessary non-secret files and never broaden secret copying because an example lists `.env`.
- Worktrees do not protect shared databases, deployments, generated output, ports, or credentials. Coordinator integrates serially after writers stop.
- If native delegation or writer isolation is unknown, one parent agent executes ready nodes serially under its existing sandbox/permissions.

## Security, Hooks, And Memory

- Hooks can be configured in `hooks.json` or inline `[hooks]`; command and MCP-tool handlers are supported, while prompt/agent handlers are parsed but skipped.
- Project and changed non-managed hooks require review/trust against the exact definition. Inspect trusted state rather than assuming configuration means execution.
- MCP hook errors, missing servers, and unavailable tools do not block operations. Some managed PreToolUse callback errors/timeouts/malformed responses also fail without blocking. Hosted/specialized tools may not use the same hook path; hooks are guardrails, not complete enforcement.
- Cloud orchestration supports only specific managed MCP hooks, not ordinary local command/plugin hooks. Check the active orchestration/execution split.
- `features.memories` exists and is off by default in the referenced configuration. Enable only through authorized configuration and inspect scope; coordinator serializes shared knowledge writes.

## Scheduling, Background, Browser, And MCP

- Custom agents inherit MCP from the parent; configure required servers there and scope tools to the task.
- Browser/computer access is conditional on configured tools/MCP and supported surfaces. Do not infer it from a custom agent definition.
- Cloud tasks run in isolated workspaces and can continue while the local computer sleeps. Local background execution has separate surface/lifetime semantics; record them.
- Scheduling/automations are conditional product-surface features. Do not assume local CLI recurrence, persistence, or expiry without direct discovery. Use an approved external scheduler/manual handoff when unavailable.

## PR Review

Native code-review surfaces can use the nearest applicable `## Code Review Rules` in AGENTS.md. Alternatively delegate a fresh restricted reviewer. Availability depends on client/workflow. Review does not replace integration tests or human-approved commit/push/PR actions.

## Handoff

Return the standard result package plus agent/thread ID, parent sandbox/permission mode, effective AGENTS chain, base revision, worktree/cloud environment, trusted hooks, background state, and cancellation/cleanup evidence. Coordinator owns serial integration and ticket/shared-memory updates.

## Limitations

Custom instructions do not tighten the parent security boundary. Hook failure and cloud support are limited. Memories, scheduling, browser control, native review, and background lifetime require exact-surface verification. Unknown remains unavailable; same-context review is self-review.

## Smoke Tests — Default Not tested

| Check | Procedure | Status |
|---|---|---|
| Permission inheritance | Confirm child sandbox/approval mode matches parent and cannot be loosened by its TOML file | Not tested |
| Read-only delegation | Run a harmless explorer/reviewer task and verify context and evidence without writes | Not tested |
| Workspace isolation | In a disposable repo, verify distinct managed worktrees and no secret inclusion through `.worktreeinclude` | Not tested |
| Instruction/hook discovery | Inspect effective AGENTS chain and trusted hook list; exercise safe failure behavior | Not tested |
| Cancellation/recovery | Stop a safe thread; confirm stopped writes, checkpoint, and cleanup | Not tested |
| Integration | Merge serially and run cross-contract/regression/negative-path checks | Not tested |
| Lifecycle/integrations | If required and authorized, verify actual MCP/browser tools and cloud/schedule lifetime | Not tested |

## Official Sources

- https://developers.openai.com/codex/agent-configuration/subagents
- https://developers.openai.com/codex/hooks
- https://developers.openai.com/codex/agent-configuration/agents-md
- https://developers.openai.com/codex/environments/git-worktrees
- https://developers.openai.com/codex/config-file/config-reference
- https://developers.openai.com/codex/customization/overview
- https://help.openai.com/en/articles/20001545-using-codex-cloud
