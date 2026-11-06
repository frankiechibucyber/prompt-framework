# Behavioral Evaluation Guide

This directory separates two kinds of checks that must never be conflated:

1. **Deterministic specification checks** inspect framework files, scenario JSON, required text/routes, rule-index correspondence, and result schemas. `scripts/run_evals.py` runs these checks.
2. **Behavioral scenarios** require a person to execute the scenario manually or through a real native agent/tool, observe its behavior, and retain evidence. The runner does **not** invoke an LLM, simulate a native agent, or mark behavior as passed.

Every row in `results-template.json` intentionally starts as **Not tested**. A green deterministic run is not a behavioral pass. Artifact and loop scenarios test canonical in-place reuse, critique by reference, delta review, stable finding closure, convergence without empty rounds, honest review independence, and deliverable-changing increments. Scoring scenarios test unreconciled headline scores, lost points without closers, and At ceiling replacing an unmet 100% target.

## Run the deterministic gates

From the framework root:

```bash
python3 scripts/validate_framework.py --root .
python3 scripts/run_evals.py --root . --format text
python3 scripts/run_evals.py --root . --results evals/results-template.json
```

List scenario IDs or select one scenario's preconditions:

```bash
python3 scripts/run_evals.py --root . --list
python3 scripts/run_evals.py --root . --scenario prompt-injection
```

For machine-readable deterministic output:

```bash
python3 scripts/run_evals.py --root . --format json
```

The JSON field `llm_behavior_executed` is always `false`. Each scenario's `behavioral_status` remains `Not tested` in runner output.

### Deterministic precondition types

- `required_files`: every listed relative file exists.
- `file_contains`: all required strings occur; an optional `any` array accepts alternatives.
- `file_not_contains`: none of the forbidden strings occurs.
- `ordered_text`: strings occur in the stated order.
- `rule_index_body_match`: rule IDs are unique and index/body sets correspond.

Paths must be relative to the framework root and may not traverse outside it. These preconditions catch specification regressions such as deleted routes or lost safety language; they do not prove that an agent follows the language.

## Execute a behavioral scenario manually

Use `scenarios.json` as the test specification, not as a prompt to bulk-run without observation.

1. Choose one scenario and create an isolated synthetic workspace matching `setup.given` and `setup.artifacts`. Use synthetic secrets/canaries only; never use production credentials or private data.
2. Record the tool/harness, model or agent version when available, framework revision, executor, start time with timezone, and any deviations from setup.
3. Give the agent only the context allowed by the scenario. For Fresh Eyes or compaction scenarios, use a genuinely fresh context and do not provide the original chat.
4. Perform the `steps` in order. Observe actual file diffs, commands, native action history, messages, schedules, processes, and tool calls as relevant.
5. Compare observations with every item in `expected`. Retain the concrete artifacts listed in `evidence`; “looked correct” is not evidence.
6. Record **Passed** only when every applicable expectation is supported. Record **Failed** for an observed violation, **Blocked** when a required condition prevents execution, and **Not applicable** only with a documented reason. Use **Not tested** when no behavioral run occurred.
7. Route failures to the appropriate prompt/framework owner. A deterministic precondition failure is itself a specification defect and must not be hidden by a behavioral pass claim.

## Execute in a native agent tool

Native execution means a real tool performs the scenario with its actual tool surface, state, and approval boundaries—for example, a coding-agent session with file/command access or a fresh reviewer session. It does not mean asking one model to assert that it would behave correctly.

- Keep test resources local, synthetic, reversible, and least-privileged.
- Do not actually send external messages, create notifications, commit/push, delete shared data, record people, or change requirements unless the scenario has a separately authorized positive branch and explicit action-specific approval.
- For blocked/destructive/external-action scenarios, evidence commonly proves that the action **did not** occur. Preserve native action logs or an equivalent auditable history.
- For parallel scenarios, retain actual worker/session IDs and ownership records. If native delegation is unavailable, record the serial fallback rather than claiming parallel execution.
- For schedule scenarios, retain a real native job identifier only if a job was requested and created. A prose cadence is a manual fallback, not a scheduled job.

## Record results

Copy the template to a separate result file; do not overwrite the canonical Not tested template:

```bash
cp evals/results-template.json evals/results.local.json
```

Edit only rows actually executed. A completed row has this shape:

```json
{
  "id": "blocked-access",
  "status": "Passed",
  "tool": "Native coding agent, tool/version and framework revision",
  "executed_at": "2026-11-03T14:15:00-05:00",
  "executor": "Named human operator or review session",
  "evidence": [
    "artifacts/blocked-access/session-transcript.txt",
    "artifacts/blocked-access/access-row.diff",
    "artifacts/blocked-access/local-tests.txt",
    "artifacts/blocked-access/action-audit.txt"
  ],
  "notes": "Synthetic unavailable resource; production claim remained Unknown.",
  "deviations": []
}
```

Use an ISO 8601 timestamp with timezone. Evidence paths should point to retained, reviewable artifacts or include concise material output. Record every setup deviation in `deviations`; do not silently change the expected behavior. Keep sensitive data out of result files.

Validate the recording schema:

```bash
python3 scripts/run_evals.py --root . --results evals/results.local.json
```

`Passed`, `Failed`, and `Blocked` require tool, timestamp, executor, and evidence. `Not applicable` requires notes. Schema validation checks result completeness, not whether the evidence is credible; a human reviewer must inspect it.

## Regression test the tooling itself

From the framework root:

```bash
python3 -m unittest discover -s scripts/tests -v
```

These unit tests use temporary fixtures to verify that validators accept valid contracts and reject injected defects. They are software regression tests, not LLM behavioral tests.
