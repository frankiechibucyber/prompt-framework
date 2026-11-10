from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_ticket
from helpers import VALID_DONE_UNDERSTANDING, VALID_SCORING, VALID_UNDERSTANDING


class TicketValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.understanding = self.root / "DEMO-1-understanding.md"
        self.scoring = self.root / "DEMO-1-scoring.md"
        self.understanding.write_text(VALID_UNDERSTANDING, encoding="utf-8")
        self.scoring.write_text(VALID_SCORING, encoding="utf-8")

    def issues(self):
        return check_ticket.validate_ticket(self.understanding, self.scoring)

    def codes(self):
        return {issue.code for issue in self.issues()}

    def test_valid_ticket_with_proportional_exclusions_passes(self):
        self.assertEqual([], [issue.format() for issue in self.issues()])

    def test_fully_evidenced_done_ticket_passes(self):
        self.understanding.write_text(VALID_DONE_UNDERSTANDING, encoding="utf-8")
        self.assertEqual([], [issue.format() for issue in self.issues()])

    def test_formatted_done_without_completion_evidence_fails_closure_gates(self):
        for state in ("**Current state**: DONE", "- Current state: DONE"):
            with self.subTest(state=state):
                text = VALID_UNDERSTANDING.replace("Current state: VERIFY", state)
                self.understanding.write_text(text, encoding="utf-8")
                codes = self.codes()
                self.assertNotIn("T107", codes)
                self.assertTrue({"T410", "T411", "T412", "T415", "T416", "T417", "T418", "T419"}.issubset(codes))

    def test_valid_formatted_done_passes(self):
        for state in ("**Current state**: DONE", "- Current state: DONE"):
            with self.subTest(state=state):
                text = VALID_DONE_UNDERSTANDING.replace("Current state: DONE", state)
                self.understanding.write_text(text, encoding="utf-8")
                self.assertEqual([], [issue.format() for issue in self.issues()])

    def test_done_accepts_explicit_fileless_reconciliation_fallbacks(self):
        text = VALID_DONE_UNDERSTANDING.replace(
            "EXPERIENCE reconciliation: updated — ticket log and source index updated",
            "EXPERIENCE reconciliation: in-chat block updated — no filesystem available",
        ).replace(
            "TICKETS reconciliation: updated — active ticket reconciled with completion state",
            "TICKETS reconciliation: unavailable — fileless environment; chat checkpoint updated",
        )
        self.understanding.write_text(text, encoding="utf-8")
        self.assertEqual([], [issue.format() for issue in self.issues()])

    def test_unrelated_global_output_cannot_fill_other_rows(self):
        text = VALID_DONE_UNDERSTANDING.replace(
            "| Validator | Verified | Positive and negative controls pass | `python3 -m unittest` output below; exit 0 | None |",
            "| Validator | Verified | Positive and negative controls pass | `python3 -m unittest` output below; exit 0 | None |\n| Renderer | Verified | Reviewed visually | reasoned assessment only | None |",
        ).replace(
            "| R1 Reject defects | scripts/check_ticket.py | `python3 -m unittest`: 2 tests passed, exit 0 | Covered |",
            "| R1 Reject defects | scripts/check_ticket.py | `python3 -m unittest`: 2 tests passed, exit 0 | Covered |\n| R2 Preserve schema | scripts/check_ticket.py | reasoned assessment only | Covered |",
        )
        self.understanding.write_text(text, encoding="utf-8")
        issues = self.issues()
        codes = {issue.code for issue in issues}
        self.assertTrue({"T110", "T111", "T406", "T413", "T414"}.issubset(codes))
        self.assertTrue(any("Renderer" in issue.message for issue in issues))
        self.assertTrue(any("R2 Preserve schema" in issue.message for issue in issues))

    def test_done_requires_completion_evidence_section(self):
        text = VALID_DONE_UNDERSTANDING.replace("## Completion Evidence", "## Informal Notes")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertTrue({"T410", "T411", "T412", "T415", "T416", "T417", "T418", "T419"}.issubset(self.codes()))

    def test_done_convergence_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("all 15 lines answered", "14 lines answered")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T410", self.codes())

    def test_done_definition_of_perfect_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("sourced and stable", "drafted but unsourced")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T411", self.codes())

    def test_done_defended_choices_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("all meaningful choices have defended winners", "meaningful choices were recorded")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T412", self.codes())

    def test_done_requirement_row_evidence_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("`python3 -m unittest`: 2 tests passed, exit 0", "reasoning only")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T413", self.codes())

    def test_done_component_row_evidence_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("`python3 -m unittest` output below; exit 0", "reasoning only")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T414", self.codes())

    def test_done_writers_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("Writers: stopped; ownership released", "Writers: active; ownership retained")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T415", self.codes())

    def test_done_harvest_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("HARVEST: completed — reusable lessons and provenance recorded", "HARVEST: pending — lessons not harvested")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T416", self.codes())

    def test_done_experience_reconciliation_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("EXPERIENCE reconciliation: updated — ticket log and source index updated", "EXPERIENCE reconciliation: pending — reconciliation not attempted")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T417", self.codes())

    def test_done_tickets_reconciliation_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("TICKETS reconciliation: updated — active ticket reconciled with completion state", "TICKETS reconciliation: unavailable — reconciliation not attempted")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T418", self.codes())

    def test_done_review_gate(self):
        text = VALID_DONE_UNDERSTANDING.replace("Review: self-review — same context, not independent", "Review: self-review — reviewer independence claimed")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T419", self.codes())


    def test_versioned_artifact_copies_fail(self):
        with self.understanding.open("a", encoding="utf-8") as handle:
            handle.write("\nImprovements were written to PRD-v2.md and PRD-final-final.md; reviewer notes live in PRD-reviewer-R-copy.md.\n")
        self.assertIn("T401", self.codes())

    def test_duplicate_deduction_for_one_finding_fails(self):
        with self.scoring.open("a", encoding="utf-8") as handle:
            handle.write("\n| F-001 | missing retry | -10 points |\n| F-001 | missing retry again | deduct 5 points |\n")
        self.assertIn("T402", self.codes())

    def test_empty_round_fails(self):
        with self.scoring.open("a", encoding="utf-8") as handle:
            handle.write("\n## Round 9\nNo new findings this round.\n")
        self.assertIn("T403", self.codes())

    def test_resumed_reviewer_sold_as_fresh_fails(self):
        with self.scoring.open("a", encoding="utf-8") as handle:
            handle.write("\nFresh independent final audit (reviewer R resumed) confirms convergence.\n")
        self.assertIn("T404", self.codes())

    def test_honest_resumed_reviewer_label_passes(self):
        with self.scoring.open("a", encoding="utf-8") as handle:
            handle.write("\nResumed reviewer R provided continued review, not fresh independence.\n")
        self.assertNotIn("T404", self.codes())

    def test_missing_understanding_fails_usefully(self):
        self.understanding.unlink()
        self.assertIn("T001", self.codes())

    def test_mismatched_ticket_ids_fail(self):
        other = self.root / "OTHER-9-scoring.md"
        other.write_text(VALID_SCORING, encoding="utf-8")
        issues = check_ticket.validate_ticket(self.understanding, other)
        self.assertIn("T091", {issue.code for issue in issues})

    def test_missing_required_understanding_section_fails(self):
        text = VALID_UNDERSTANDING.replace("## Definition Of Perfect", "## Quality Notes")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T102", self.codes())

    def test_invalid_runtime_state_fails(self):
        self.understanding.write_text(VALID_UNDERSTANDING.replace("Current state: VERIFY", "Current state: FINISHED"), encoding="utf-8")
        self.assertIn("T108", self.codes())

    def test_separate_plan_and_build_progress_is_required(self):
        self.understanding.write_text(VALID_UNDERSTANDING.replace("Build completeness:", "Implementation amount:"), encoding="utf-8")
        self.assertIn("T109", self.codes())

    def test_verified_component_without_executed_evidence_is_blocked(self):
        understanding = VALID_UNDERSTANDING.replace("`python3 -m unittest` output below; exit 0", "[evidence]")
        understanding = understanding.replace("`python3 -m unittest`: 2 tests passed, exit 0", "not run")
        scoring = VALID_SCORING.replace("Command: `python3 -m unittest`\nOutput: 2 tests passed.\nExit code: 0", "Evidence: reasoning only")
        self.understanding.write_text(understanding, encoding="utf-8")
        self.scoring.write_text(scoring, encoding="utf-8")
        codes = self.codes()
        self.assertIn("T110", codes)
        self.assertIn("T401", codes)

    def test_perfect_score_requires_scale_criteria_and_evidence(self):
        self.scoring.write_text(VALID_SCORING + "\nScore: 100/100\n", encoding="utf-8")
        self.assertNotIn("T205", self.codes())
        self.scoring.write_text("## Round 3\nScore: 100/100\nEvidence: none\n", encoding="utf-8")
        codes = self.codes()
        self.assertIn("T205", codes)
        self.assertIn("T206", codes)

    def test_at_ceiling_without_execution_evidence_is_blocked(self):
        self.scoring.write_text(VALID_SCORING.replace("Command: `python3 -m unittest`\nOutput: 2 tests passed.\nExit code: 0", "Reasoning only"), encoding="utf-8")
        self.understanding.write_text(VALID_UNDERSTANDING.replace("`python3 -m unittest` output below; exit 0", "reasoning only").replace("`python3 -m unittest`: 2 tests passed, exit 0", "reasoning only"), encoding="utf-8")
        self.assertIn("T401", self.codes())

    def test_partial_requirement_blocks_completion(self):
        self.understanding.write_text(VALID_UNDERSTANDING.replace("| Covered |", "| Partial |"), encoding="utf-8")
        self.assertIn("T405", self.codes())

    def test_at_ceiling_requires_cost_risk_rationale(self):
        scoring = VALID_SCORING.replace("no remaining improvement has expected value that justifies its cost and risk for this fixture", "nothing else to do")
        self.scoring.write_text(scoring, encoding="utf-8")
        self.assertIn("T407", self.codes())

    def test_exhaustion_cannot_be_called_ceiling(self):
        self.scoring.write_text(VALID_SCORING + "\nBudget exhausted; At ceiling: cost/risk accepted.\n", encoding="utf-8")
        self.assertIn("T408", self.codes())

    def test_done_with_unverified_component_is_blocked(self):
        text = VALID_UNDERSTANDING.replace("Current state: VERIFY", "Current state: DONE").replace("| Validator | Verified |", "| Validator | Built |")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T409", self.codes())

    def test_handoff_must_carry_unknowns(self):
        text = VALID_UNDERSTANDING.replace("### What I don't know", "### Notes").replace("Unknown", "Item").replace("unknown", "item")
        self.understanding.write_text(text, encoding="utf-8")
        self.assertIn("T302", self.codes())

    def test_undocumented_exclusion_blocks_ceiling(self):
        self.scoring.write_text(VALID_SCORING + "\nIntegration check not run.\n", encoding="utf-8")
        # The valid deployment exclusion must not excuse a different skipped check.
        self.assertIn("T403", self.codes())

    def test_json_cli_output_and_nonzero_status(self):
        self.understanding.write_text(VALID_UNDERSTANDING.replace("Current state: VERIFY", "Current state: NOPE"), encoding="utf-8")
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = check_ticket.main([
                "--understanding", str(self.understanding),
                "--scoring", str(self.scoring),
                "--format", "json",
            ])
        self.assertEqual(1, status)
        payload = json.loads(stdout.getvalue())
        self.assertFalse(payload["ok"])
        self.assertIn("T108", {issue["code"] for issue in payload["issues"]})


if __name__ == "__main__":
    unittest.main()
