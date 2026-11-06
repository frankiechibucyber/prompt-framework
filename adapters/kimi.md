# Kimi Code Adapter

**Evidence:** Specified from official documentation, retrieved 2026-11-02 and spot-checked 2026-11-03. **Behavioral validation: Not tested.** Use `../CAPABILITIES.md` and `../15-agent-swarm.md`; detect the actual Kimi Code CLI/session, ordinary subagents, experimental Tower, plugins, and task surfaces.

## Native Discovery

- Inspect `coder`, `explore`, `plan`, custom agents, Agent/AgentSwarm tools, Tower enablement, background tasks, permissions, and cancellation.
- Custom Markdown agents support tool and subagent allowlists. Built-in subagents cannot recursively dispatch; custom deeper chains require an explicit `subagents` allowlist.
- Global instructions may live at `$KIMI_CODE_HOME/AGENTS.md` (default `~/.kimi-code/AGENTS.md`), generic `~/.agents/AGENTS.md`, and project `.kimi-code/AGENTS.md` or `AGENTS.md`.
- Project agent overrides can replace built-in system prompts and retain broad tools. Review `.kimi-code/agents/` and `.agents/agents/` in unfamiliar repositories like executable configuration before trusting them.

## Preflight

Record CLI/version, ordinary versus Tower mode, agent allowlists, actual concurrency, checkout/worktree boundaries, base branch, permissions, loaded instructions/plugins/MCP, hooks, scheduled tasks, and cancellation/recovery.

For Tower, inspect clean Git state and intended base before activation. Check for secrets/large untracked files because initialization may snapshot or commit existing content. Set a small explicit resource/concurrency limit; workers/reviewers use Never Ask permissions and do not request individual approvals.

## Execution, Isolation, And Fallback

Preferred: ordinary subagents for focused research/review; Tower for coordinated independent implementation missions.

- Tower gives every mission a branch/worktree, read-only reviewer, and merge checks. Only one Tower coordinator may operate per project.
- Let Tower handle its own merges/rebases; do not run competing Git integration or edit `.tower/comms/`. Framework coordinator remains responsible for final cross-mission verification and ticket state.
- Ordinary subagents have separate contexts, not automatic writer worktrees. Verify separate isolation before parallel implementation.
- Worktrees are not security sandboxes or shared-resource locks. Constrain external systems separately.
- Without verified delegation or isolation, disable Tower/swarm expectations and execute serially with explicit file handoffs.

## Security, Hooks, And Memory

- Tower workers/reviewers run automatically with Never Ask permissions. Establish external approvals, least privilege, and resource limits before launch; mission scope and merge checks are process constraints, not security boundaries.
- Hooks return exit 0 to allow and exit 2 to block; other nonzero exits, errors, crashes, and timeouts fail open. Official docs say hooks must not be the sole security barrier; use permission approvals/manual confirmation for high-risk operations.
- Subagent state is persisted under session `agents/`; background status appears under `tasks/`. This is runtime/debug state, not proof of durable cross-session semantic memory or live shared memory.
- Session/wire/task records may contain prompts, outputs, repository paths, and credential traces. Never publish them unredacted. Coordinator owns registry and durable shared-memory writes.

## Scheduling, Background, Browser, And MCP

- Plugins can contribute skills, agents, system-prompt instructions, MCP servers, hooks, and commands. Computer Use and WebBridge are official plugin-provided integrations, available only when installed and detected.
- User `~/.kimi-code/mcp.json` and project `.kimi-code/mcp.json` combine, with project entries overriding same-name user entries. Untrusted project servers appear in the trust prompt.
- Adding/removing MCP configuration does not simply retrofit an already-open session. Detect effective tools in a new or correctly reloaded runtime.
- Background subagents/tasks are native. Tower workers/reviewers stop when Kimi Code exits or the session closes and must be respawned; on-disk state remains.
- Scheduled tasks are session-bound, reload with the same session, are not inherited by new sessions, and recurring tasks expire after seven days. `KIMI_DISABLE_CRON=1` is the global kill switch. Record session ID, expiry, and disable control before relying on one.

## PR Review

Tower assigns read-only independent reviewers and requires review/merge checks before merging eligible missions. Preserve that separation; do not call same-context self-review independent. No universal standalone PR-review feature is inferred from Tower. External PR/commit/push actions still require approval and whole-system verification.

## Handoff And Lifecycle

Return the standard result package plus mode, agent/mission/task ID, permissions, loaded instructions/plugins/MCP, base revision, branch/worktree, review/merge state, and cancellation/cleanup evidence.

Preserve Tower lifecycle exactly:

- `/tower off` exits mode without stopping workers or cleaning files.
- `/tower teardown` removes only eligible worktrees; branches and `.tower/comms/` audit records remain, and Tower stays on.
- Exiting/closing stops workers/reviewers but leaves `.tower/`, branches, and worktrees; a later coordinator must respawn workers.

Coordinator updates framework registry/ticket/shared memory serially after writers stop.

## Limitations

Tower is experimental and resource-intensive. Its Never Ask workers require pre-established safety limits. Durable semantic memory and universal standalone PR review are unverified. Session-bound schedules do not transfer. MCP/plugins/browser control are conditional. Unknown remains unavailable.

## Smoke Tests — Default Not tested

| Check | Procedure | Status |
|---|---|---|
| Ordinary delegation | Run harmless explore/plan/custom research; verify context, tool allowlist, and no writes | Not tested |
| Tower isolation/review | In a disposable repo, run independent missions; verify branch/worktree, read-only review, and gated serial merge | Not tested |
| Lifecycle | Test off, teardown, and restart semantics; confirm workers stopped/respawned and state preserved as documented | Not tested |
| Hook failure | Exercise safe exit 2 and failing/timeout handlers; confirm block versus fail-open | Not tested |
| MCP/plugins | Verify effective project/user MCP and only installed browser/computer plugins after required reload/trust | Not tested |
| Schedule | If authorized, create a harmless session-bound task; verify resume/expiry/disable behavior without external side effects | Not tested |
| Cancellation/integration | Stop workers, preserve checkpoints, and run final cross-mission/regression checks | Not tested |

## Official Sources

- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/agents.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/plugins
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/hooks.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/guides/tower.html
- https://github.com/moonshotai/kimi-code/blob/main/docs/en/guides/use-cases.md
- https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/mcp.md
- https://www.kimi.com/code/docs/en/kimi-code/whats-new.html
