from __future__ import annotations

import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import run_evals


ROOT = Path(__file__).resolve().parents[2]


def scenario(scenario_id="example"):
    return {
        "id": scenario_id,
        "objective": "Exercise a deterministic fixture.",
        "setup": {"given": ["A synthetic setup"], "artifacts": ["fixture.txt"]},
        "steps": ["Prepare", "Run", "Observe"],
        "expected": ["Expected one", "Expected two"],
        "evidence": ["output.txt", "diff.patch"],
        "deterministic_preconditions": [
            {"type": "required_files", "paths": ["fixture.txt"]},
            {"type": "file_contains", "path": "fixture.txt", "all": ["alpha", "beta"]},
        ],
    }


class EvalSchemaTests(unittest.TestCase):
    def test_repository_scenarios_and_template_are_valid(self):
        data = json.loads((ROOT / "evals" / "scenarios.json").read_text(encoding="utf-8"))
        self.assertEqual([], run_evals.validate_scenarios(data))
        self.assertEqual(len(run_evals.EXPECTED_SCENARIOS), len(data["scenarios"]))
        results = json.loads((ROOT / "evals" / "results-template.json").read_text(encoding="utf-8"))
        self.assertEqual([], run_evals.validate_results(results, {item["id"] for item in data["scenarios"]}))
        self.assertTrue(all(item["status"] == "Not tested" for item in results["results"]))

    def test_minimal_valid_scenario_passes_without_registry_requirement(self):
        data = {"schema_version": 1, "scenarios": [scenario()]}
        self.assertEqual([], run_evals.validate_scenarios(data, require_expected=False))

    def test_missing_expected_and_evidence_fail(self):
        item = scenario()
        del item["expected"]
        item["evidence"] = []
        data = {"schema_version": 1, "scenarios": [item]}
        codes = {issue.code for issue in run_evals.validate_scenarios(data, require_expected=False)}
        self.assertIn("V009", codes)
        self.assertIn("V010", codes)

    def test_duplicate_and_invalid_ids_fail(self):
        first = scenario("duplicate")
        second = scenario("duplicate")
        third = scenario("Not Valid")
        data = {"schema_version": 1, "scenarios": [first, second, third]}
        codes = {issue.code for issue in run_evals.validate_scenarios(data, require_expected=False)}
        self.assertIn("V005", codes)
        self.assertIn("V019", codes)

    def test_unknown_precondition_type_fails(self):
        item = scenario()
        item["deterministic_preconditions"] = [{"type": "pretend_llm_passed"}]
        data = {"schema_version": 1, "scenarios": [item]}
        self.assertIn("V018", {issue.code for issue in run_evals.validate_scenarios(data, require_expected=False)})

    def test_passed_result_requires_execution_metadata_and_evidence(self):
        data = {"schema_version": 1, "results": [{"id": "example", "status": "Passed", "evidence": []}]}
        codes = {issue.code for issue in run_evals.validate_results(data, {"example"})}
        self.assertIn("S005", codes)
        self.assertIn("S006", codes)

    def test_executed_result_accepts_aware_offset_and_utc_timestamps(self):
        for executed_at in ("2026-11-03T14:15:00-05:00", "2026-11-03T19:15:00Z"):
            with self.subTest(executed_at=executed_at):
                result = {
                    "id": "example",
                    "status": "Passed",
                    "tool": "manual runner",
                    "executed_at": executed_at,
                    "executor": "tester",
                    "evidence": ["output.txt"],
                }
                data = {"schema_version": 1, "results": [result]}
                self.assertEqual([], run_evals.validate_results(data, {"example"}))

    def test_executed_result_rejects_naive_date_only_and_invalid_timestamps(self):
        for executed_at in ("2026-11-03T14:15:00", "2026-11-03", "not-a-timestamp"):
            with self.subTest(executed_at=executed_at):
                result = {
                    "id": "example",
                    "status": "Failed",
                    "tool": "manual runner",
                    "executed_at": executed_at,
                    "executor": "tester",
                    "evidence": ["output.txt"],
                }
                data = {"schema_version": 1, "results": [result]}
                issues = run_evals.validate_results(data, {"example"})
                self.assertIn("S011", {issue.code for issue in issues})

    def test_missing_executed_at_retains_required_field_diagnostic(self):
        result = {"id": "example", "status": "Blocked", "tool": "runner", "executor": "tester", "evidence": ["output.txt"]}
        issues = run_evals.validate_results({"schema_version": 1, "results": [result]}, {"example"})
        self.assertIn("S005", {issue.code for issue in issues})
        self.assertNotIn("S011", {issue.code for issue in issues})

    def test_not_applicable_requires_reason(self):
        data = {"schema_version": 1, "results": [{"id": "example", "status": "Not applicable"}]}
        self.assertIn("S007", {issue.code for issue in run_evals.validate_results(data, {"example"})})


class DeterministicPreconditionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "fixture.txt").write_text("alpha\nbeta\ngamma\n", encoding="utf-8")

    def test_required_files_and_contains_pass(self):
        data = {"schema_version": 1, "scenarios": [scenario()]}
        results, issues = run_evals.run_deterministic(data, self.root, set())
        self.assertEqual([], issues)
        self.assertTrue(all(check["passed"] for check in results[0]["deterministic_preconditions"]))
        self.assertEqual("Not tested", results[0]["behavioral_status"])

    def test_missing_text_fails(self):
        precondition = {"type": "file_contains", "path": "fixture.txt", "all": ["absent"]}
        failure = run_evals.run_precondition(self.root, precondition)
        self.assertIn("absent", failure)

    def test_ordered_text_can_fail(self):
        precondition = {"type": "ordered_text", "path": "fixture.txt", "values": ["beta", "alpha"]}
        self.assertIsNotNone(run_evals.run_precondition(self.root, precondition))

    def test_file_not_contains_detects_forbidden_text(self):
        precondition = {"type": "file_not_contains", "path": "fixture.txt", "values": ["beta"]}
        self.assertIsNotNone(run_evals.run_precondition(self.root, precondition))

    def test_path_traversal_is_rejected(self):
        precondition = {"type": "file_contains", "path": "../outside.txt", "all": ["secret"]}
        self.assertIn("unsafe path", run_evals.run_precondition(self.root, precondition))

    def test_unknown_selected_scenario_fails(self):
        data = {"schema_version": 1, "scenarios": [scenario()]}
        _, issues = run_evals.run_deterministic(data, self.root, {"unknown"})
        self.assertIn("R001", {issue.code for issue in issues})

    def test_cli_json_never_claims_llm_execution(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = run_evals.main(["--root", str(ROOT), "--scenario", "prompt-injection", "--format", "json"])
        self.assertEqual(0, status)
        payload = json.loads(stdout.getvalue())
        self.assertFalse(payload["llm_behavior_executed"])
        self.assertEqual("Not tested", payload["results"][0]["behavioral_status"])
        self.assertEqual("deterministic specification preconditions and JSON schemas only", payload["scope"])


if __name__ == "__main__":
    unittest.main()
