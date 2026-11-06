# Capabilities — Discovery, Matrix, And Adapter Selection

Use this reference with `15-agent-swarm.md`, `11-programmatic-access.md`, and the applicable file in `adapters/`. It supplies harness-specific candidates, not permission to use them.

**Evidence status:** Specified from official product documentation retrieved 2026-11-02 and spot-checked 2026-11-03. **Runtime validation: Not tested.** No capability below is Runtime-verified in the current installation. Versions, plans, organization policy, client surface, and trust state can change availability.

## 1. Non-Negotiable Contract

1. Detect the active surface; never infer a live feature from product identity or this matrix.
2. Separate context, filesystem, and security isolation. A fresh context does not isolate files; a worktree does not isolate secrets, processes, ports, databases, deployments, or external services.
3. Keep one active writer per artifact. The coordinator owns the registry, integration, and shared memory. Designated planner/builder and critic roles own understanding and scoring respectively; coordination never collapses that role separation.
4. Stop or release writers and integrate serially in dependency order. Run whole-system verification; never claim concurrent integration is safe.
5. Use real workers only. Prompts and personas are not independent agents. Unknown or unavailable delegation means single-agent fallback.
6. Native task lists, branches, mission state, and review tools supplement rather than replace `<TICKET>-understanding.md` and `<TICKET>-scoring.md`.
7. Treat hooks as guardrails. Check event coverage, trust, failure behavior, and execution surface; retain permissions, sandboxing, and required human approval.
8. Probe lifecycle as well as launch. Background work need not survive restart or machine sleep; schedules need not transfer between sessions.
9. Unknown is unavailable for planning. Do not fake delegation, locks, background execution, persistent memory, independent review, or shared live state.

## 2. Native Discovery

Open only the adapter matching the actual product and surface:

| Product | Adapter | Preferred candidate when verified |
|---|---|---|
| Claude Code | `adapters/claude-code.md` | Native read-only delegation; worktree-isolated writers |
| Cursor | `adapters/cursor.md` | Native read-only delegation; explicit worktree/cloud isolation for every writer |
| OpenAI Codex | `adapters/codex.md` | Read-heavy subagents; managed worktree/cloud writers |
| GitHub Copilot | `adapters/github-copilot.md` | `/fleet` on app/CLI or cloud branch/PR tasks; otherwise selected harness serially |
| Kimi Code | `adapters/kimi.md` | Focused subagents or experimental Tower missions |
| Astra | `adapters/astra.md` | Generic single-agent until identity and native capabilities are established |

## 3. Runtime Preflight

Record actual mechanism, output, limits, surface/version, and timestamp. Use **Runtime-verified** only after observation; otherwise retain **Specified**, **Unavailable**, or **Unknown**.

```text
surface / version / plan / organization policy:
read / edit / run / artifact visibility:
delegation tool and available agent types:
fresh-context evidence and nesting limit:
actual parallelism and safe concurrency:
default checkout sharing:
worktree / branch / VM isolation and merge owner:
instructions actually loaded by parent and child:
hooks loaded, trusted, event coverage, and failure behavior:
persistent memory scope and write owner:
MCP / plugins / connectors actually available:
browser / computer-use tool actually available:
background execution and session / machine lifetime:
scheduled tasks, expiry, cancellation, and disable control:
native review / PR integration:
cancellation / timeout / checkpoint / recovery:
measurable time / turn / token / cost budget:
```

Probe only what the DAG needs. Use harmless read-only checks before any authorized write probe. Never create an external schedule, PR, message, deployment, or cloud task merely to test it without the required approval.

## 4. Documentation Capability Matrix

**Native** means documented on at least one named surface, not universally available. **Conditional** requires a surface, configuration, plan, trust, or lifecycle check. **Unknown** is not evidence of absence.

| Capability | Claude Code | Cursor | OpenAI Codex | GitHub Copilot | Kimi Code | Astra |
|---|---|---|---|---|---|---|
| Specialist delegation | Built-in/custom subagents, separate contexts and configurable tools; background agents and coordinated sessions are distinct | Explore, Browser, custom and bounded nested subagents in editor, CLI, cloud | `default`, `worker`, `explorer`, custom TOML agents on current local releases | Custom profiles and delegated subagents; `/fleet` in app/CLI | `coder`, `explore`, `plan`, custom Markdown agents and bounded delegation allowlists | Unknown; identify vendor/product first |
| Parallel execution | Native when the active Agent/background/team surface exposes it | Foreground/background subagents; measure a safe limit | Native workflows with configurable thread cap | Where `/fleet` or selected harness supports it; not uniform across IDEs | Native subagents and experimental Tower | Unknown |
| Checkout isolation | `isolation: worktree`; coordinator integrates | **Shared parent checkout by default**; request worktree/branch or cloud VM per writer | Managed local worktrees and isolated cloud workspaces | Cloud branch, one branch and one PR per task; local isolation depends on harness | Tower branch/worktree and gated merge; ordinary subagents need separate writer isolation | Unknown; never assume |
| Instructions | CLAUDE.md and current AGENTS.md support; most agents inherit CLAUDE.md, Explore/Plan do not; `omitClaudeMd` configurable | `.cursor/rules/*.mdc`, User/Team Rules, root/nested AGENTS.md; nearer guidance can take precedence | Global/project override and regular AGENTS files, root-to-cwd; closer/later guidance wins | Repository/org/enterprise instructions and profiles; CLI custom subagents do not inherit repository instructions by default | Global/project AGENTS.md and custom system prompts; review project overrides like executable configuration | Unknown; inspect loaded context |
| Hooks | Command, HTTP, MCP, prompt, agent; current command/HTTP `onFailure`; cloud does not automatically read local user settings | Local command/prompt; cloud repository command and eligible managed hooks; `failClosed`; no hooks in early read-only cloud turns | Command/MCP; prompt/agent skipped; exact-definition trust; several MCP/managed failures non-blocking | Surface-dependent; do not import another harness's semantics | Command; exit 2 blocks, other errors/timeouts fail open | Unknown |
| Persistent memory | Auto memory and per-agent `user|project|local`; index first 200 lines or 25 KB; scope/machine boundaries | Resumable context and durable rules; no universal semantic memory assumed | `features.memories`, off by default in referenced config | Copilot Memory distinct from session context; plan/surface dependent | Persisted session/subagent state is not proof of semantic memory | Unknown |
| MCP / integrations | stdio, HTTP, legacy SSE, WebSocket; scoped agent MCP and plugins | Local children inherit parent MCP; cloud children use team cloud MCP | Parent-controlled MCP; custom files cannot replace provider/MCP | MCP/connectors/skills vary across app, CLI, IDE, Actions, cloud | MCP/plugins for skills, agents, instructions, hooks, commands, servers; project trust applies | Unknown |
| Browser / computer use | Conditional through detected MCP/product surface | Browser subagent and configured cloud desktop/browser control; no universal local parity | Conditional through configured tools/MCP/surface | Surface-dependent; no universal native control claim | Computer Use and WebBridge plugins when installed and detected | Unknown |
| Background / cloud | Native on supported surfaces; distinguish subagents, sessions, cloud lifetime | Background subagents and isolated cloud VMs | Cloud tasks continue while local computer sleeps; local lifetime surface-dependent | Background cloud branch/PR flow; CLI remote control needs original machine online | Background tasks; Tower workers stop on session close and must be respawned | Unknown |
| Scheduling | Conditional; detect exact scheduling surface and lifetime | Not established in research; do not assume native recurrence | Conditional; do not assume local recurrence/persistence | Repository Automations on eligible private/internal repositories; separate from `/fleet` | Session-bound, restored only with same session; recurring expires after seven days; `KIMI_DISABLE_CRON=1` | Unknown |
| Review / PR | Restricted review agents; native PR behavior surface-dependent | Bugbot PR review and cloud PR iteration | Code-review surfaces use applicable AGENTS review rules | Native PR review, optional automatic re-review, cloud branch/PR flow | Tower read-only reviewers and merge gates; no universal standalone PR feature inferred | Unknown |
| Safe fallback | Serial single agent | Serial single agent in one checkout | Serial parent under existing sandbox/permissions | Serial active harness; real manual sessions only when run and returned | Serial agent outside Tower/swarm | Generic serial adapter |

## 5. Execution Selection

```text
if exact surface or required capability is unknown:
    single-agent fallback
else if work is cohesive, sequential, or coordination cost exceeds useful work:
    single-agent fallback
else if independent read-only nodes and real delegation are verified:
    native parallel within measured concurrency and resource limits
else if independent writers and per-writer isolation are verified:
    isolated parallel with exclusive artifacts and coordinator serial integration
else if separate real sessions can actually run and return results:
    manual multi-session with coordinator serial integration
else:
    single-agent fallback
```

Every mode preserves exclusive ownership, coordinator-only registry/memory writes, acceptance evidence, honest review independence, and a final owned-file-scope audit.

## 6. Common Handoff

Use the worker brief and result package in `15-agent-swarm.md`. In addition, record adapter, client/version, native agent/task ID, worktree/branch/environment, instruction and hook state, artifact lease, and lifecycle/cancellation evidence.

Before integration, confirm all writers stopped or released ownership. Read both ends of changed contracts, merge serially, rerun generated output through one owner, and perform integration/regression/negative-path checks. Record adopted, changed, or rejected worker output and why. Never silently discard it.

## 7. Validation And Limitations

**Default for every adapter smoke test: Not tested.** A documentation check or deterministic validator pass does not execute native behavior.

- Claude scheduling/PR surfaces, Codex scheduling/browser surfaces, Copilot memory/hook details, and Cursor recurring scheduling remain conditional.
- Kimi durable semantic memory and a universal standalone PR-review feature are not inferred from session persistence or Tower.
- Astra identity is unresolved. Search results involving Astra DB, unrelated Astra projects, and speculative model articles are not product evidence.
- Each adapter lists its primary official sources and product-specific limitations. Recheck current documentation on a named staleness, version, surface, or contradictory-runtime trigger.
