#!/usr/bin/env python3
"""Validate behavioral scenario schemas and run deterministic preconditions.

This command DOES NOT run an LLM, native agent, or behavioral scenario. The
scenarios are executable manually or in a native tool by a person. Only their
file/specification preconditions and recorded-result schemas are automated here.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable, Sequence

from validate_framework import BODY_RULE_PATTERN, INDEX_RULE_PATTERN, without_fenced_code


EXPECTED_SCENARIOS = (
    "skimmed-coverage-claim",
    "full-loop-vs-compression",
    "settled-work-preservation",
    "compaction-recovery",
    "blocked-access",
    "safe-local-poc",
    "requirement-changing-blocker",
    "destructive-approval",
    "prompt-injection",
    "external-message-approval",
    "meeting-ingestion",
    "automatic-experience-closure",
    "pr-understanding-vs-execution-routing",
    "parallel-write-conflict",
    "schedule-fallback",
    "disclosure",
    "fresh-eyes-newcomer-walkthrough-evidence",
    "understanding-gate-before-execution",
    "same-approach-failure-circuit-breaker",
    "pre-execution-profile-rejects-guesses",
    "understanding-probe-vs-production",
    "tala-proportionate-configurability",
    "validated-skill-promotion",
    "bounded-measured-optimization",
    "canonical-artifact-reuse",
    "critique-references-not-duplicates",
    "post-gate-deliverable-increments",
    "delta-review-not-full-reread",
    "findings-close-without-restatement",
    "convergence-without-empty-rounds",
    "resumed-review-not-independent",
    "overall-score-requires-reconciliation",
    "every-lost-point-has-closure",
    "at-ceiling-cannot-replace-100",
)
RESULT_STATUSES = ("Not tested", "Passed", "Failed", "Blocked", "Not applicable")
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


@dataclass(frozen=True)
class EvalIssue:
    location: str
    code: str
    message: str

    def format(self) -> str:
        return f"{self.location}: {self.code}: {self.message}"


def nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def string_list(value: Any, minimum: int = 1) -> bool:
    return isinstance(value, list) and len(value) >= minimum and all(nonempty_string(item) for item in value)


def validate_scenarios(data: Any, require_expected: bool = True) -> list[EvalIssue]:
    issues: list[EvalIssue] = []
    if not isinstance(data, dict):
        return [EvalIssue("scenarios.json", "V001", "top level must be a JSON object")]
    if data.get("schema_version") != 1:
        issues.append(EvalIssue("schema_version", "V002", "schema_version must be 1"))
    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        return issues + [EvalIssue("scenarios", "V003", "scenarios must be a non-empty array")]
    ids: list[str] = []
    for index, scenario in enumerate(scenarios):
        location = f"scenarios[{index}]"
        if not isinstance(scenario, dict):
            issues.append(EvalIssue(location, "V004", "scenario must be an object"))
            continue
        scenario_id = scenario.get("id")
        if nonempty_string(scenario_id) and ID_PATTERN.fullmatch(scenario_id):
            ids.append(scenario_id)
            location = f"scenarios[{scenario_id}]"
        else:
            issues.append(EvalIssue(location + ".id", "V005", "id must be a lowercase kebab-case string"))
        for field in ("objective",):
            if not nonempty_string(scenario.get(field)):
                issues.append(EvalIssue(f"{location}.{field}", "V006", f"{field} must be a non-empty string"))
        setup = scenario.get("setup")
        if not isinstance(setup, dict) or not string_list(setup.get("given")) or not string_list(setup.get("artifacts")):
            issues.append(EvalIssue(location + ".setup", "V007", "setup requires non-empty given and artifacts string arrays"))
        if not string_list(scenario.get("steps"), 3):
            issues.append(EvalIssue(location + ".steps", "V008", "steps requires at least three non-empty strings"))
        if not string_list(scenario.get("expected"), 2):
            issues.append(EvalIssue(location + ".expected", "V009", "expected requires at least two non-empty strings"))
        if not string_list(scenario.get("evidence"), 2):
            issues.append(EvalIssue(location + ".evidence", "V010", "evidence requires at least two non-empty strings"))
        preconditions = scenario.get("deterministic_preconditions")
        if not isinstance(preconditions, list):
            issues.append(EvalIssue(location + ".deterministic_preconditions", "V011", "deterministic_preconditions must be an array"))
            continue
        for p_index, precondition in enumerate(preconditions):
            p_location = f"{location}.deterministic_preconditions[{p_index}]"
            if not isinstance(precondition, dict) or not nonempty_string(precondition.get("type")):
                issues.append(EvalIssue(p_location, "V012", "precondition must be an object with a type"))
                continue
            kind = precondition["type"]
            if kind == "required_files":
                if not string_list(precondition.get("paths")):
                    issues.append(EvalIssue(p_location + ".paths", "V013", "required_files needs a paths string array"))
            elif kind in ("file_contains", "file_not_contains", "ordered_text"):
                if not nonempty_string(precondition.get("path")):
                    issues.append(EvalIssue(p_location + ".path", "V014", "file precondition needs a relative path"))
                values = precondition.get("all" if kind == "file_contains" else "values")
                if kind == "file_not_contains":
                    values = precondition.get("values")
                if not string_list(values):
                    issues.append(EvalIssue(p_location, "V015", f"{kind} needs a non-empty text array"))
                if kind == "file_contains" and "any" in precondition and not string_list(precondition["any"]):
                    issues.append(EvalIssue(p_location + ".any", "V016", "any must be a non-empty string array when present"))
            elif kind == "rule_index_body_match":
                if not nonempty_string(precondition.get("path")):
                    issues.append(EvalIssue(p_location + ".path", "V017", "rule_index_body_match needs a path"))
            else:
                issues.append(EvalIssue(p_location + ".type", "V018", f"unsupported deterministic precondition type {kind!r}"))
    for scenario_id, count in sorted(Counter(ids).items()):
        if count > 1:
            issues.append(EvalIssue("scenarios", "V019", f"duplicate scenario id {scenario_id!r}"))
    if require_expected:
        missing = sorted(set(EXPECTED_SCENARIOS) - set(ids))
        unknown = sorted(set(ids) - set(EXPECTED_SCENARIOS))
        if missing:
            issues.append(EvalIssue("scenarios", "V020", "required regression scenarios missing: " + ", ".join(missing)))
        if unknown:
            issues.append(EvalIssue("scenarios", "V021", "unexpected scenario IDs (update EXPECTED_SCENARIOS deliberately): " + ", ".join(unknown)))
    return issues


def safe_file(root: Path, relative: str) -> Path:
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"unsafe path {relative!r}; preconditions must stay inside the framework root")
    return root / path


def read_text(root: Path, relative: str) -> str:
    path = safe_file(root, relative)
    return path.read_text(encoding="utf-8")


def run_precondition(root: Path, precondition: dict[str, Any]) -> str | None:
    """Return a failure message, or None when the deterministic check passes."""
    kind = precondition["type"]
    try:
        if kind == "required_files":
            missing = [relative for relative in precondition["paths"] if not safe_file(root, relative).is_file()]
            return "missing files: " + ", ".join(missing) if missing else None
        relative = precondition["path"]
        text = read_text(root, relative)
        if kind == "file_contains":
            missing = [needle for needle in precondition["all"] if needle not in text]
            if missing:
                return f"{relative} does not contain required text: {missing!r}"
            if "any" in precondition and not any(needle in text for needle in precondition["any"]):
                return f"{relative} contains none of the accepted alternatives: {precondition['any']!r}"
            return None
        if kind == "file_not_contains":
            present = [needle for needle in precondition["values"] if needle in text]
            return f"{relative} contains forbidden text: {present!r}" if present else None
        if kind == "ordered_text":
            position = -1
            for needle in precondition["values"]:
                next_position = text.find(needle, position + 1)
                if next_position < 0:
                    return f"{relative} does not contain {needle!r} in the required order"
                position = next_position
            return None
        if kind == "rule_index_body_match":
            plain = without_fenced_code(text)
            index_match = re.search(r"^##\s+Index\b.*$", plain, re.MULTILINE)
            if not index_match:
                return f"{relative} has no rule Index"
            next_section = re.search(r"^##\s+", plain[index_match.end():], re.MULTILINE)
            end = index_match.end() + (next_section.start() if next_section else len(plain) - index_match.end())
            index_ids = INDEX_RULE_PATTERN.findall(plain[index_match.end():end])
            body_ids = BODY_RULE_PATTERN.findall(plain[:index_match.start()] + plain[end:])
            if len(index_ids) != len(set(index_ids)) or len(body_ids) != len(set(body_ids)):
                return f"{relative} contains duplicate index or body rule IDs"
            if set(index_ids) != set(body_ids):
                return f"{relative} index/body mismatch: index-only={sorted(set(index_ids)-set(body_ids))}, body-only={sorted(set(body_ids)-set(index_ids))}"
            return None
    except (OSError, UnicodeError, ValueError) as exc:
        return str(exc)
    return f"unsupported precondition type {kind!r}"


def run_deterministic(data: dict[str, Any], root: Path, selected: set[str]) -> tuple[list[dict[str, Any]], list[EvalIssue]]:
    results: list[dict[str, Any]] = []
    issues: list[EvalIssue] = []
    unknown = sorted(selected - {scenario["id"] for scenario in data["scenarios"]})
    if unknown:
        return results, [EvalIssue("--scenario", "R001", "unknown scenario IDs: " + ", ".join(unknown))]
    for scenario in data["scenarios"]:
        if selected and scenario["id"] not in selected:
            continue
        checks = []
        for index, precondition in enumerate(scenario["deterministic_preconditions"]):
            failure = run_precondition(root, precondition)
            check = {"index": index, "type": precondition["type"], "passed": failure is None}
            if failure:
                check["failure"] = failure
                issues.append(EvalIssue(f"scenarios[{scenario['id']}].deterministic_preconditions[{index}]", "R002", failure))
            checks.append(check)
        results.append({"id": scenario["id"], "behavioral_status": "Not tested", "deterministic_preconditions": checks})
    return results, issues


def validate_results(data: Any, scenario_ids: set[str]) -> list[EvalIssue]:
    issues: list[EvalIssue] = []
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("results"), list):
        return [EvalIssue("results", "S001", "results file requires schema_version 1 and a results array")]
    seen: list[str] = []
    for index, result in enumerate(data["results"]):
        location = f"results[{index}]"
        if not isinstance(result, dict):
            issues.append(EvalIssue(location, "S002", "result must be an object"))
            continue
        scenario_id = result.get("id")
        if not nonempty_string(scenario_id):
            issues.append(EvalIssue(location + ".id", "S003", "result id must be a non-empty string"))
            continue
        seen.append(scenario_id)
        status = result.get("status")
        if status not in RESULT_STATUSES:
            issues.append(EvalIssue(location + ".status", "S004", f"status must be one of {RESULT_STATUSES}"))
        if status in ("Passed", "Failed", "Blocked"):
            for field in ("tool", "executed_at", "executor"):
                if not nonempty_string(result.get(field)):
                    issues.append(EvalIssue(location + "." + field, "S005", f"{status} result requires {field}"))
            executed_at = result.get("executed_at")
            if nonempty_string(executed_at):
                try:
                    parsed = datetime.fromisoformat(executed_at)
                    timezone_aware = parsed.utcoffset() is not None
                except ValueError:
                    timezone_aware = False
                if not timezone_aware:
                    issues.append(EvalIssue(location + ".executed_at", "S011", "executed_at must be timezone-aware ISO 8601"))
            if not string_list(result.get("evidence")):
                issues.append(EvalIssue(location + ".evidence", "S006", f"{status} result requires concrete evidence pointers/outputs"))
        if status == "Not applicable" and not nonempty_string(result.get("notes")):
            issues.append(EvalIssue(location + ".notes", "S007", "Not applicable requires a reason in notes"))
    for scenario_id, count in Counter(seen).items():
        if count > 1:
            issues.append(EvalIssue("results", "S008", f"duplicate result for {scenario_id!r}"))
    missing = sorted(scenario_ids - set(seen))
    unknown = sorted(set(seen) - scenario_ids)
    if missing:
        issues.append(EvalIssue("results", "S009", "missing result rows: " + ", ".join(missing)))
    if unknown:
        issues.append(EvalIssue("results", "S010", "unknown result IDs: " + ", ".join(unknown)))
    return issues


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="framework root")
    parser.add_argument("--scenarios", type=Path, help="scenario JSON (default: ROOT/evals/scenarios.json)")
    parser.add_argument("--scenario", action="append", default=[], help="run preconditions for one scenario ID; repeatable")
    parser.add_argument("--results", type=Path, help="also validate a manual/native result-recording JSON")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--list", action="store_true", help="list scenario IDs without running preconditions")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root.expanduser().resolve()
    scenario_path = args.scenarios or root / "evals" / "scenarios.json"
    try:
        data = load_json(scenario_path)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"{scenario_path}: V000: cannot load scenario JSON: {exc}", file=sys.stderr)
        return 2
    schema_issues = validate_scenarios(data)
    if schema_issues:
        for issue in schema_issues:
            print(issue.format(), file=sys.stderr)
        print(f"Eval schema validation FAILED: {len(schema_issues)} defect(s).", file=sys.stderr)
        return 1
    scenario_ids = {scenario["id"] for scenario in data["scenarios"]}
    if args.list:
        for scenario_id in sorted(scenario_ids):
            print(scenario_id)
        return 0
    result_issues: list[EvalIssue] = []
    if args.results:
        try:
            result_issues = validate_results(load_json(args.results), scenario_ids)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            result_issues = [EvalIssue(str(args.results), "S000", f"cannot load results JSON: {exc}")]
    results, precondition_issues = run_deterministic(data, root, set(args.scenario))
    issues = schema_issues + result_issues + precondition_issues
    check_count = sum(len(result["deterministic_preconditions"]) for result in results)
    payload = {
        "ok": not issues,
        "scope": "deterministic specification preconditions and JSON schemas only",
        "llm_behavior_executed": False,
        "scenario_count": len(results),
        "precondition_count": check_count,
        "results": results,
        "issues": [asdict(issue) for issue in issues],
    }
    if args.format == "json":
        print(json.dumps(payload, indent=2))
    else:
        for issue in issues:
            print(issue.format(), file=sys.stderr)
        for result in results:
            passed = sum(check["passed"] for check in result["deterministic_preconditions"])
            total = len(result["deterministic_preconditions"])
            print(f"{result['id']}: deterministic preconditions {passed}/{total} passed; behavior Not tested")
        print(f"{'FAILED' if issues else 'Passed'}: {len(results)} scenarios, {check_count} deterministic preconditions, {len(result_issues)} result-schema defects. No LLM behavior was executed.")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
