# Claude Code Adapter

**Evidence:** Specified from official documentation, retrieved 2026-11-02 and spot-checked 2026-11-03. **Behavioral validation: Not tested.** Use `../CAPABILITIES.md` and `../15-agent-swarm.md`; detect the active terminal, IDE, desktop, SDK, or cloud surface before dispatch.

## Native Discovery

- Inspect the actual Agent/delegation tool, available built-ins, custom agents, background/team surfaces, permissions, and cancellation controls.
- Built-ins include Explore, Plan, general-purpose, and helpers. Custom Markdown/YAML agents live in `.claude/agents/` and `~/.claude/agents/`; session, managed, and plugin scopes have their own precedence.
- Most built-in/custom subagents load CLAUDE.md; Explore and Plan start without it. Custom `omitClaudeMd` changes this. Current versions also support AGENTS.md; resolve the active project-instruction mode rather than assuming precedence.
- Subagents have separate contexts and configurable tools, permissions, skills, MCP, hooks, background behavior, and memory. They are not automatically independent sessions or durable shared memory.

## Preflight

Record the exact Agent call and agent type, fresh-context evidence, concurrency, default checkout, `isolation` support, base revision, tool restrictions, loaded instructions, hooks, MCP/browser tools, and task/cancellation surface. Probe background/schedule lifetime only when the DAG needs it.

**Artifact-proliferation preflight:** before the first Write/Edit or any file-producing command, state `<TICKET>-understanding.md`, `<TICKET>-scoring.md`, and initial canonical deliverable paths. Permit legitimate PRD/TRD/ADR/UI-map/plan/runbook and other artifacts when requested or justified, but register each Artifact ID/path before creation. Deny writes outside the registry and duplicate/versioned names such as `-v2`, `final`, `final-final`, round-numbered, reviewer-specific, or regenerated copies. Critiques reference canonical artifact sections; improvements edit those same paths. After `UNDERSTANDING_COMPLETE`, each BUILD increment changes or verifies a registered deliverable or closes a verification finding. Inspect the final diff for unregistered files and duplicates. Prompt rules are non-deterministic; use a verified PreToolUse hook for hard path/duplicate enforcement, not a ban on legitimate artifact types.

Give research/review agents explicit read-only tool allowlists. Supply the complete cold worker brief even when instruction inheritance is expected. Do not use nested or background delegation merely because a definition lists it; establish what the running client exposes. These prompt rules are non-deterministic: if zero exceptions are required, enforce allowed write paths with a verified PreToolUse hook or deny rules and completion with a Stop hook; do not claim the prompt alone guarantees behavior.

## Execution, Isolation, And Fallback

Preferred: native parallel for independent read-only research/review; isolated parallel for writers.

- Set `isolation: worktree` for each writer or use another verified isolated session. Record base revision, branch/worktree, result, and cleanup state.
- A worktree reduces checkout collisions; it does not serialize databases, deployments, ports, generated shared output, or credentials.
- Workers never write the shared registry, ticket documents, or shared memory. The coordinator integrates branches serially after all writers stop or release ownership.
- If delegation, isolation, concurrency, or cancellation is unknown, omit/deny Agent and execute the DAG serially in one session. A real separate session counts only when actually run and its result returned.

## Security, Hooks, And Memory

- Hooks support command, HTTP, MCP-tool, prompt, and agent handlers across session, tool, subagent, compaction, and worktree events. Settings/managed/plugin hooks also run inside subagents.
- Cloud sessions do not read local `~/.claude/settings.json` automatically. Inspect what the cloud runner actually receives.
- Current command/HTTP hooks support `onFailure: "continue"|"block"` on supported versions. Test the exact handler/event; do not claim all hooks always fail open or closed. Use permissions for hard boundaries.
- Auto memory and subagent `memory: user|project|local` are distinct scopes. The auto-memory index loads the first 200 lines or 25 KB, whichever first.
- Auto memory is repository-scoped, machine-local, shared across worktrees, and not shared across machines/cloud environments. Serialize shared project-memory curation through the coordinator; files are not a live communication channel.

## Scheduling, Background, Browser, And MCP

- MCP supports stdio, HTTP, deprecated SSE fallback, and WebSocket, with scoped configuration. Give each worker only required servers/tools.
- Browser automation can come through MCP; Chrome or computer-use availability is a separate surface/tool probe. Never infer browser control from MCP support alone.
- Background subagents, independent background sessions, and coordinated sessions are different mechanisms. Record whether work survives session close, restart, or machine sleep before relying on it.
- Scheduling is conditional. Identify the exact native scheduling surface and its session/cloud lifetime, expiry, and cancellation behavior. Otherwise use an approved external scheduler or manual handoff; do not invent recurrence.

## PR Review

Use a restricted fresh-context reviewer for correctness, contracts, tests, and security. Native PR/review behavior is surface-dependent; detect it rather than assuming a particular PR integration. Reviewer agreement is not evidence. The coordinator still owns serial integration, acceptance checks, and human-approved commit/push/PR actions.

## Handoff

Return the standard result package plus agent type/ID, client surface, effective tools, loaded instruction mode, base revision, worktree/branch, background state, and cleanup/cancellation evidence. Preserve partial output on timeout. Coordinator updates registry, ticket documents, and shared memory serially.

## Limitations

Documentation is not runtime proof. Exact agent inheritance, permission interactions, hook failure semantics, background durability, scheduling, browser control, and PR integration vary by version and surface. Unknown entries remain unavailable. Same-context review is self-review.

## Smoke Tests — Default Not tested

These are procedures, not completed results. Record **Not tested** until executed; then record Passed/Failed/Blocked with evidence.

| Check | Procedure | Status |
|---|---|---|
| Read-only delegation | Dispatch a harmless exploration; confirm separate context, no writes, and returned evidence | Not tested |
| Writer isolation | In a disposable repo, run two isolated writers; confirm distinct worktrees/branches and no checkout collision | Not tested |
| Instruction behavior | Verify parent/child CLAUDE.md or AGENTS.md loading, including Explore/Plan or `omitClaudeMd` as applicable | Not tested |
| Hook failure | Exercise a non-production test handler for both decision and failure behavior on the active version | Not tested |
| Cancellation/recovery | Cancel a safe worker; confirm stopped writes, preserved result/checkpoint, and cleanup state | Not tested |
| Integration | Serially merge isolated changes and run cross-component/negative-path verification | Not tested |
| Lifecycle/integrations | If needed and authorized, verify actual MCP/browser tool and background/schedule lifetime without external side effects | Not tested |

## Official Sources

- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/mcp
