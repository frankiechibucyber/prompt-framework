# Review: corrected engineering prompt framework (Kimi task 2026-11-02/08-49-09)

Framework: `/Users/amanaatawodi/Documents/kimi/tasks/2026-11-02/08-49-09-ba754ae9/prompt-framework`. Reviewed 2026-11-09 by an independent reviewer agent, with the key results re-run by me. **No framework file was modified**; every run used scratch copies.

## Bottom line
- **Spec presence: strong.** All eight rules are written clearly in WORKFLOW.md and two-phase/SCORE.md, and the zip matches the folder (45 files, no drift).
- **Enforcement: weak.** Every check verifies that a phrase exists, not that files agree or that an agent complies.
- **Behaviour: no evidence.** No scenario was run, and the adapter smoke tests are all "Not tested".
- **The honest claim is "specified, not demonstrated".** A 100% claim is not defensible.

## What was run (confirmed)
| Check | Result |
|---|---|
| `validate_framework.py` | PASS: 35 required files, 6 adapters, C1–C19 |
| `unittest discover scripts/tests` | 69 tests OK (20 validator, 32 check_ticket, 17 run_evals). None cover the registry, finding IDs, deduplication, delta review or resumed review |
| `run_evals.py` | PASS: 33 scenarios, 66/66 preconditions, `llm_behavior_executed=false` |
| `python -I` | `run_evals.py` and `check_ticket.py` crash: `ModuleNotFoundError: validate_framework` (`-I` drops the script's folder from `sys.path`) |
| Adversarial probe ticket | `check_ticket.py` **passes** a ticket containing all of these: PRD-v2, PRD-final-final and PRD-reviewer-R-copy; F-001 and F-002 for one defect, each deducting 10; an empty "No change" round; and "fresh independent final audit (reviewer R resumed)" |
| Mutation probe (reviewer-run) | The validator, 66 preconditions and 69 tests all stay green after contradictory rules are written into WORKFLOW, BUILD and SCORE |

## The 8 failure modes
| # | Failure mode | Where the rule is | Enforced by a check? | Verdict |
|---|---|---|---|---|
| 1 | Duplicate PRD/TRD/ADR/runbook and reviewer copies | WORKFLOW.md:37, registry :27–35, BUILD:44 | Phrase check only; no ticket or file scan; the adapter's hook is described but not shipped | Spec only (strong) |
| 2 | Full artifacts copied into critique | WORKFLOW:39, BUILD:46, SCORE:44 | Phrase check only; no size cap; 07:55 asks for the complete document | Spec only |
| 3 | Repeated whole-framework rereads | WORKFLOW:54/56, SCORE:43 | Phrase check only; "coverage doubt" is self-certified; 07:17 rereads the whole document; the user's own re-read wrapper wins on precedence | Partly |
| 4 | Old findings restated as new | WORKFLOW:52, SCORE:44, 06:10 | Phrase check only; "same defect" is undefined; 03, 07, 13 and 16 have no Finding ID | Partly |
| 5 | Duplicate deductions for one defect | SCORE:124 | No arithmetic check; no rule for one defect that hits two criteria | Partly |
| 6 | Empty rounds and endless final audits | WORKFLOW:94/115/248, SCORE:48/200 | "Not required" is not "prohibited"; T410 accepts the copied phrase; 03:3 says a repeated invocation is a new round | Partly |
| 7 | Resumed reviewer shown as fresh | SCORE:34, WORKFLOW:54, RESEARCH:156 | T419 accepts any "independent review — …"; README:125, 01:69, 15:28, 13:114 and BUILD:57 still define independence without excluding resumed reviewers | Partly |
| 8 | Documentation-only increments | WORKFLOW:39/102, BUILD:83 | Phrase check only; a status report can be registered as a "deliverable" | Spec only (moderate) |

**No row reaches "prevented by spec plus check".**

## Contradictions, ranked
1. **No ticket-level enforcement of any of the 8** (the probe passes; mutations stay green).
2. **Artifact ownership:**
   - 04:3 "update only understanding" vs 04:82 and WORKFLOW:27, which allow PRD/TRD;
   - 05:15 "never a new plan file" vs WORKFLOW:27, which lists a plan as a deliverable;
   - 13:5 "only when explicitly requested" vs "requested or justified".
3. **Convergence wording:** "full relevant review of the current revision" can be read as a fresh full audit after every fix.
4. **Two definitions of independence** (row 7).
5. **03:3** (a repeated invocation is a new round) vs WORKFLOW:101 and README:5.
6. **Routes that raise findings without IDs:** 07, 13 and 16.
7. **Precedence:** a user's "re-read the docs every round" prompt overrides delta review, and the conflict isn't flagged.
8. **Minor:**
   - append (01:22, 07:48) vs prepend (WORKFLOW:25, SCORE:22);
   - RULES:211 "re-attacked every round";
   - WORKFLOW:45 copies the whole open ledger every round.

## Claude Code adapter
Its prose covers subagents, worktrees, hooks, deny rules and memory, and it is honest that behaviour is Not tested. It does not:
- ship a hook or `settings.json`;
- map delta review to `git diff`;
- map compaction recovery to SessionStart/PreCompact hooks;
- say that SendMessage-resumed or forked agents count as continued review, not independent review.

Its suggested Stop hook runs `check_ticket.py`, which checks none of the 8.

## Fixes
1. **`scripts/check_ticket.py`** (seed unit tests from the probe fixture):
   - parse the Artifact Registry and scan for unregistered or versioned files;
   - findings ledger: unique IDs, every open ID carried or closed, no duplicate artifact+section+root cause;
   - one deduction per ID, with the score arithmetic checked;
   - cap pasted content in scoring;
   - reject "independent" when the label also says resumed, continued or same-context;
   - flag consecutive no-change rounds.
2. **`adapters/claude-code.md`:**
   - ship `registry_guard.py` as a PreToolUse (Write|Edit|MultiEdit) hook, plus a Stop hook, in `settings.json`;
   - state that resumed and forked agents give continued review, not independent review;
   - do delta review with `git diff <baseline>` and `shasum`;
   - add a SessionStart(compact) re-injection hook.
3. **04:3, 05:15, 13:5:** allow in-place edits of registered artifacts.
4. **WORKFLOW:94/140, SCORE:200, BUILD:126, RESEARCH:55:** "current revision reviewed" means the baseline review plus delta reviews of every change since.
5. **README:125, 01:69, 15:28, 13:114, BUILD:57:** add the resumed-reviewer exclusion.
6. **Route fixes:**
   - 03:3: a repeated invocation resumes, not a new round;
   - copy 06:10's reopen rule into 03;
   - add a Finding ID column to 07:41 and 16:43.
7. **SCORE:124:** define the dedup key (artifact, section, root cause) and how one defect is allocated across several criteria.
8. **Scripts:**
   - add the script's own folder to `sys.path` in `run_evals.py:21` and `check_ticket.py:19`;
   - `check_ticket.py:395/399`: use `parser.error`.
9. **Evals:** add `file_not_contains` preconditions for contradictory phrases across all prompt files.

## Behavioural test still needed
Real Claude Code sessions in a disposable repo, at least 5 runs per scenario, with and without hooks, and with the user's re-read wrapper prompt. Capture:
- transcripts;
- `git status` and file inventories;
- Read calls on unchanged files;
- finding-ID diffs between rounds;
- review labels.

Until then: specified, not demonstrated.
