from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path


FRAMEWORK_ROOT = Path(__file__).resolve().parents[2]


class FrameworkFixture(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "framework"
        shutil.copytree(
            FRAMEWORK_ROOT,
            self.root,
            ignore=shutil.ignore_patterns("scripts", "evals", ".codex", "__pycache__"),
        )

    def write(self, relative: str, text: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def append(self, relative: str, text: str) -> None:
        with (self.root / relative).open("a", encoding="utf-8") as handle:
            handle.write(text)


VALID_UNDERSTANDING = """# DEMO-1 Understanding

Current state: VERIFY

## Objective

Demonstrate the ticket validator with observable success.

## Definition Of Perfect

Done: the command exits zero. Perfect: positive and negative controls pass.

## Scope Profile And Documented Exclusions

| Check or area not run | Why |
|---|---|
| External production deployment | Not decision-changing for this local document fixture and out of scope |

## Component Status Ledger

| Component | Status | Why | Evidence | Next action |
|---|---|---|---|---|
| Validator | Verified | Positive and negative controls pass | `python3 -m unittest` output below; exit 0 | None |

## Requirement Traceability

| Requirement | Implementation | Verification | Status |
|---|---|---|---|
| R1 Reject defects | scripts/check_ticket.py | `python3 -m unittest`: 2 tests passed, exit 0 | Covered |

## Progress

Plan completeness: 100% weighted by the single requirement.
Build completeness: 100% weighted by the single requirement.

## Handoff To The Next Round

### What I think we should do next
No further action unless evidence changes.

### What I don't know
| Unknown | Does it matter? | How we close it |
|---|---|---|
| None | No material unknown remains | Reopen on contradictory output |

### Documented exclusions
| Check or area not run | Why unnecessary, redundant, unsafe, unauthorized, or disproportionate |
|---|---|
| External production deployment | Not decision-changing and out of scope for this local fixture |
"""

VALID_DONE_UNDERSTANDING = VALID_UNDERSTANDING.replace(
    "Current state: VERIFY", "Current state: DONE"
).replace(
    "## Handoff To The Next Round",
    """## Completion Evidence

Understanding convergence: all 15 lines answered; all findings closed; affected checks green; current revision reviewed
Definition of Perfect: sourced and stable — approved acceptance criteria in the objective
Defended choices: all meaningful choices have defended winners — decision record compares alternatives and evidence
Writers: stopped; ownership released
HARVEST: completed — reusable lessons and provenance recorded
EXPERIENCE reconciliation: updated — ticket log and source index updated
TICKETS reconciliation: updated — active ticket reconciled with completion state
Review: self-review — same context, not independent

## Handoff To The Next Round""",
    1,
)

VALID_SCORING = """# DEMO-1 Scoring

## Round 2

Verdict: ready. Confidence: high. Criteria: valid documents and executed controls.
Scale: qualitative only; no numeric score.

### Evidence

Command: `python3 -m unittest`
Output: 2 tests passed.
Exit code: 0

At ceiling: no remaining improvement has expected value that justifies its cost and risk for this fixture.

### Documented exclusions

External deployment was not run because it is not decision-changing and out of scope.

## Handoff To The Next Round

### What I think we should do next
Stop unless new evidence appears.

### What I don't know
No material unknown remains.
"""
