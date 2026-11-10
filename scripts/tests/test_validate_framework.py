from __future__ import annotations

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate_framework
from helpers import FrameworkFixture


class FrameworkValidatorTests(FrameworkFixture):
    def codes(self):
        return {issue.code for issue in validate_framework.validate_framework(self.root)}

    def test_valid_framework_fixture_passes(self):
        issues = validate_framework.validate_framework(self.root)
        self.assertEqual([], [issue.format() for issue in issues])

    def test_missing_required_file_fails(self):
        (self.root / "DOMAIN.md").unlink()
        self.assertIn("E001", self.codes())

    def test_capabilities_and_every_adapter_are_required(self):
        paths = ("CAPABILITIES.md", *validate_framework.ADAPTER_FILES)
        self.assertEqual(35, len(validate_framework.REQUIRED_FILES))
        for relative in paths:
            with self.subTest(path=relative):
                (self.root / relative).unlink()
                issues = validate_framework.validate_framework(self.root)
                self.assertIn(relative, {issue.path for issue in issues if issue.code == "E001"})
                # Restore the fixture for the next independent missing-file case.
                self.write(relative, (validate_framework.Path(validate_framework.__file__).resolve().parents[1] / relative).read_text(encoding="utf-8"))

    def test_broken_adapter_route_fails(self):
        path = self.root / "adapters" / "cursor.md"
        self.write("adapters/cursor.md", path.read_text(encoding="utf-8").replace("../15-agent-swarm.md", "../missing-swarm.md"))
        issues = validate_framework.validate_framework(self.root)
        self.assertTrue(any(issue.code == "E501" and issue.path == "adapters/cursor.md" for issue in issues))

    def test_cli_success_reports_complete_coverage(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = validate_framework.main(["--root", str(self.root)])
        self.assertEqual(0, status)
        self.assertIn("35 required files including CAPABILITIES.md and 6 adapters", stdout.getvalue())
        self.assertIn("routes across those files", stdout.getvalue())

    def test_duplicate_rule_index_id_fails(self):
        path = self.root / "RULES.md"
        text = path.read_text(encoding="utf-8")
        needle = "- **R001** — Ask how the system already does this"
        self.assertIn(needle, text)
        self.write("RULES.md", text.replace(needle, needle + "\n" + needle, 1))
        self.assertIn("E202", self.codes())

    def test_index_without_body_fails(self):
        path = self.root / "RULES.md"
        text = path.read_text(encoding="utf-8").replace("### R001 —", "### RX01 —", 1)
        self.write("RULES.md", text)
        self.assertIn("E203", self.codes())

    def test_body_without_index_fails(self):
        path = self.root / "RULES.md"
        text = path.read_text(encoding="utf-8").replace("### R001 —", "### R999 —", 1)
        self.write("RULES.md", text)
        self.assertIn("E204", self.codes())

    def test_missing_check_fails(self):
        path = self.root / "WORKFLOW.md"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        self.write("WORKFLOW.md", "".join(line for line in lines if not line.startswith("**C19 ") and not line.startswith("## C19.")))
        codes = self.codes()
        self.assertIn("E301", codes)
        self.assertIn("E302", codes)

    def test_final_newline_is_enforced(self):
        path = self.root / "CONTEXT.md"
        self.write("CONTEXT.md", path.read_text(encoding="utf-8").rstrip("\n"))
        self.assertIn("E101", self.codes())

    def test_unclosed_markdown_fence_fails(self):
        self.append("CONTEXT.md", "\n```text\nunclosed\n")
        self.assertIn("E102", self.codes())

    def test_secret_literal_fails_but_secret_name_does_not(self):
        self.append("CONTEXT.md", '\napi_key = "abcdefghijklmnop"\n')
        self.assertIn("E701", self.codes())

    def test_machine_path_in_reusable_prompt_fails(self):
        self.append("README.md", "\nLoad `/Users/example/private/project/file.py`.\n")
        self.assertIn("E702", self.codes())

    def test_historical_rule_narrative_path_is_explicitly_exempt(self):
        self.append("RULES.md", "\nHistorical bad spike: `/Users/example/old-spike/test.py`.\n")
        self.assertNotIn("E702", self.codes())

    def add_access_row(self, row: str):
        path = self.root / "ACCESS.md"
        text = path.read_text(encoding="utf-8")
        self.write("ACCESS.md", text.replace("## 3. Secret references", row + "\n\n## 3. Secret references", 1))

    def test_invalid_adapter_status_fails(self):
        self.add_access_row("| A-900 | Internal API | DEMO | API | profile | read | connected | log | today | owner |")
        self.assertIn("E601", self.codes())

    def test_verified_adapter_status_requires_evidence_and_time(self):
        self.add_access_row("| A-901 | Internal API | DEMO | API | profile | read | verified read | [evidence] | [timestamp] | owner |")
        codes = self.codes()
        self.assertIn("E602", codes)
        self.assertIn("E603", codes)

    def test_blocked_adapter_status_requires_next_action(self):
        self.add_access_row("| A-902 | Internal API | DEMO | API | profile | read | blocked | error log | today | [owner/action] |")
        self.assertIn("E604", self.codes())

    def test_broken_route_fails(self):
        (self.root / "11-programmatic-access.md").unlink()
        codes = self.codes()
        self.assertIn("E001", codes)
        self.assertIn("E501", codes)

    def test_two_phase_operational_requirement_fails_when_removed(self):
        path = self.root / "two-phase" / "BUILD.md"
        text = path.read_text(encoding="utf-8").replace("explicit approval", "removed approval contract")
        self.write("two-phase/BUILD.md", text)
        self.assertIn("E402", self.codes())

    def test_cli_returns_nonzero_and_prints_useful_error(self):
        (self.root / "DOMAIN.md").unlink()
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            status = validate_framework.main(["--root", str(self.root)])
        self.assertEqual(1, status)
        self.assertIn("DOMAIN.md: E001", stderr.getvalue())
        self.assertIn("FAILED", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
