# Cursor Adapter

**Evidence:** Specified from official documentation, retrieved 2026-11-02 and spot-checked 2026-11-03. **Behavioral validation: Not tested.** Use `../CAPABILITIES.md` and `../15-agent-swarm.md`; detect editor, CLI, Agents Window, or cloud surface before dispatch.

## Native Discovery

- Inspect Task/subagent availability, built-in Explore and Browser agents, custom profiles, nesting/tool policy, foreground/background behavior, worktrees, cloud agents, and cancellation.
- Custom project/user agents may live under `.cursor/agents/`; compatible `.claude/agents/` and `.codex/agents/` locations also exist with documented precedence. Confirm what this version loaded.
- Discover `.cursor/rules/*.mdc`, User Rules, Team Rules, and root/nested AGENTS.md. Nested instructions combine, with more specific guidance taking precedence. Include effective constraints in every cold brief.
- Subagents have separate contexts and can run in parallel. Context separation does not isolate the checkout.

## Preflight

Record client/version/plan, available agent types, actual concurrency, **default checkout sharing**, isolation mechanism, branch/base revision, parent/child tools, rules, hook sources and trust, local versus cloud MCP, browser tools, background lifetime, and merge/cancellation owner.

For local subagents, assume the documented shared-checkout default until a distinct environment is observed. Establish a measured safe concurrency and exclusive external-resource limits.

## Execution, Isolation, And Fallback

Preferred: native foreground/background subagents for research; isolated parallel for writers.

- **Never run concurrent local writers in the shared default checkout.** Request per-subagent isolation and verify a separate Git worktree/branch or cloud VM/clone for every writer.
- Worker changes remain on worker branches until coordinator review and serial merge. Worktrees isolate source writes, not shared ports, test databases, deployments, secrets, or generated output.
- Whole-agent worktrees through the Agents Window are an alternative boundary. Review results before bringing them into the main workspace.
- Without verified delegation or isolation, run one agent in one checkout serially. Separate clean sessions count only if a human or authorized automation actually runs them and returns results.

## Security, Hooks, And Memory

- Local hooks can be command- or prompt-based. Cloud agents run supported repository command hooks from `.cursor/hooks.json` and eligible team/enterprise hooks; user-level hooks are unavailable in cloud VMs.
- Hooks do not run during early read-only exploratory cloud turns. Some event types and prompt-based hooks are unavailable in cloud; inspect actual coverage.
- Other non-zero hook failures are fail-open by default. Set and test `failClosed` for security-critical hooks. Invalid permission-hook responses can block even without it; do not generalize beyond the documented event.
- `.cursorignore` is not a complete security boundary because terminal/MCP paths may not honor it. Retain least-privilege permissions and secret controls.
- Resumable subagent context and durable rules do not establish universal cross-session semantic memory. Coordinator owns shared project knowledge and registry writes.

## Scheduling, Background, Browser, And MCP

- Local subagents inherit parent tools, including MCP. Cloud subagents use team-configured cloud MCP, not the local session's servers. Do not expect local credentials/servers in a VM.
- Browser is a built-in subagent using MCP tools. Cloud agents can provide desktop/browser control on configured surfaces; this is not identical capability on every local surface.
- Background subagents and isolated cloud VMs are native candidates. Record task ID, environment, cancellation, and recovery; do not equate background with machine-independent persistence.
- Native recurring scheduling was not established in this research. Use an approved external scheduler or another detected surface; do not claim Cursor schedules from hooks or background agents alone.

## PR Review

Bugbot provides native PR review with repository and learned rules when available. Cloud subagents can iterate on PRs through their configured workflow. These supplement rather than replace coordinator integration, regression checks, and human acceptance. No PR, commit, or push is created without required approval.

## Handoff

Return the standard result package plus subagent/task ID, local/cloud surface, effective rules/tools/MCP, base revision, worktree/branch/VM, background state, and cleanup/cancellation evidence. Parent/coordinator merges serially and records adopted, changed, or rejected work.

## Limitations

Feature availability, models, nesting, hooks, MCP, browser control, cloud environments, and PR behavior vary by surface, plan, and team policy. Recurring scheduling remains unverified. Unknown means unavailable for planning. Same-context review is self-review.

## Smoke Tests — Default Not tested

| Check | Procedure | Status |
|---|---|---|
| Shared-checkout guard | Confirm default child cwd; refuse two writers unless distinct isolation is observed | Not tested |
| Isolated writers | In a disposable repo, verify separate worktree/branch or VM for each writer and coordinator-only merge | Not tested |
| Read-only delegation | Run Explore/custom read-only research and confirm separate context and no writes | Not tested |
| Cloud/local configuration | Verify effective rules, hooks, and MCP on the exact surface; check early cloud hook limitation where relevant | Not tested |
| Failure/cancellation | Exercise safe hook failure and task cancellation; record actual blocking, stopped writes, and checkpoint | Not tested |
| Integration/review | Merge serially, run regression checks, and if authorized compare native review findings with evidence | Not tested |
| Browser/background | Probe only required installed tools and task lifetime without unapproved external actions | Not tested |

## Official Sources

- https://cursor.com/docs/subagents
- https://cursor.com/docs/configuration/worktrees
- https://cursor.com/docs/hooks
- https://cursor.com/docs/cloud-agent
- https://cursor.com/docs/rules
- https://cursor.com/docs/bugbot
- https://cursor.com/docs/enterprise/security-hardening
