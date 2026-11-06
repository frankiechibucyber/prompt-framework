# GitHub Copilot Adapter

**Evidence:** Specified from official documentation, retrieved 2026-11-02 and spot-checked 2026-11-03. **Behavioral validation: Not tested.** Use `../CAPABILITIES.md` and `../15-agent-swarm.md`; identify Copilot app, CLI, IDE, GitHub Actions, or cloud sandbox before dispatch.

## Native Discovery

- Distinguish a **custom agent profile**, a reusable specialist definition, from a **subagent**, delegated execution in a separate context. Selecting a profile does not prove parallel delegation.
- Inspect `/fleet`, available built-in/custom agents, selected IDE harness, cloud environment, MCP/connectors, hooks, memory, review, and cancellation.
- Copilot CLI built-ins include explore, task, general-purpose, code-review, research, rubber-duck, and security-review on current docs. Custom profiles can be personal, repository, organization, or enterprise scoped depending on surface.
- Repository/org/enterprise instructions and profiles vary by client. In CLI, repository instructions are included for the session agent but not custom subagents by default; verify any opt-in behavior.

## Preflight

Record client/version/plan/policy, custom versus delegated agent, actual `/fleet` support, fresh-context and concurrency evidence, local writer isolation, cloud environment, branch/PR limits, effective instructions, MCP/hooks/memory, browser/connectors, and background/cancellation lifecycle.

Do not generalize app/CLI behavior to every IDE. Give every delegated worker the complete cold brief and required repository constraints. Measure shared-resource limits independently of agent count.

## Execution, Isolation, And Fallback

Preferred: `/fleet` on a detected app/CLI surface; cloud tasks for background branch/PR work; otherwise serial on the selected harness.

- `/fleet` lets the main agent decompose and orchestrate suitable subtasks in parallel. Verify that real child agents ran; a plan or persona list is not a fleet result.
- Cloud tasks run in background and can create branches and PRs. Actions-based sessions are repository-scoped; cloud sandbox sessions can span repositories.
- Both Actions-based and cloud-sandbox tasks work on one branch at a time and open at most one PR per task. Decompose work accordingly; coordinator still integrates serially across tasks.
- Local writer isolation depends on the selected harness. Do not assume a worktree merely because a custom profile exists.
- Without verified delegation/isolation, use one agent serially. Manual multi-session is valid only when separate real sessions actually run and return result packages.

## Security, Hooks, And Memory

- Hooks and customization are surface-dependent. Do not import Claude, Cursor, Codex, or Kimi hook configuration or failure semantics. Inspect active events, trust, and error behavior before relying on them.
- Apply repository/organization policy, content exclusions, least-privilege MCP, and required approvals. Cloud/PR output remains untrusted until reviewed and tested.
- Copilot Memory is documented separately from session context and can retain repository/preference understanding across sessions. Availability and exact scope are plan/surface-dependent; do not treat it as a worker communication channel.
- Coordinator owns registry, shared-memory, and ticket-document writes. Do not have workers concurrently curate shared instructions or memory.

## Scheduling, Background, Browser, And MCP

- MCP servers, connectors, and agent skills vary across app, CLI, IDE, Actions, and cloud sandbox. Personal MCP/customization may not carry into Actions-based sessions; verify effective tools and credentials.
- Browser/computer control is surface-dependent; no universal native browser-control claim. Use only an actually detected authorized tool.
- Cloud agent executes in background. CLI remote control can monitor a session still running on the original local machine, which must remain online; this is not cloud durability.
- Repository Automations support scheduled/event tasks on eligible private/internal repositories. They are separate from `/fleet` and local recurrence. Record eligibility, event/schedule, cancellation, and approval before use; otherwise use an approved external scheduler/manual handoff.

## PR Review

Native Copilot code review can use repository instructions, agent skills, and relevant MCP context; automatic review/re-review is configurable. Cloud tasks have a branch/PR flow. Review supplements integration/regression checks and human acceptance. External PR actions, commits, and pushes require the framework's approval gates.

## Handoff

Return the standard result package plus client/harness, custom profile versus subagent, fleet/task/session ID, environment, effective instructions/MCP, base revision, branch/PR, background state, and cancellation/cleanup evidence. Coordinator merges serially and records all dispositions.

## Limitations

Feature parity across IDEs is not assumed. Cloud repository scope, one-branch/one-PR limits, local isolation, memory, hooks, connectors, scheduling, and browser behavior require exact-surface verification. Unknown remains unavailable; same-context review is self-review.

## Smoke Tests — Default Not tested

| Check | Procedure | Status |
|---|---|---|
| Profile versus delegation | Select a harmless profile, then separately verify whether a real subagent/fleet facility exists | Not tested |
| Parallel read-only work | On app/CLI, run a small `/fleet` research task and inspect real child contexts/results | Not tested |
| Writer isolation | Verify actual local or cloud workspace/branch boundaries before any parallel write | Not tested |
| Instruction/tool inheritance | Check repository instructions and MCP on session versus custom child and selected cloud environment | Not tested |
| Background/cancellation | Cancel a safe task and record machine/session dependency, stopped writes, and checkpoint | Not tested |
| PR/integration | In an authorized disposable workflow, verify branch/PR limits, review evidence, and serial integration tests | Not tested |
| Automation | Inspect eligibility/configuration only; do not fire an external schedule without approval | Not tested |

## Official Sources

- https://docs.github.com/en/copilot/concepts/customizations/custom-agents
- https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/delegating-and-parallelizing-work-with-agents
- https://docs.github.com/copilot/how-tos/use-copilot-agents/use-copilot-cli
- https://docs.github.com/copilot/concepts/agents/cloud-agent/about-cloud-agent
- https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/use-cloud-agent-on-github
- https://docs.github.com/copilot/using-github-copilot/code-review/using-copilot-code-review
- https://code.visualstudio.com/docs/agents/run/subagents
