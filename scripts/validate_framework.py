#!/usr/bin/env python3
"""Static quality gates for the distributable prompt framework.

This validator checks files and specifications only. It does not execute prompts or
make claims about model behavior. It intentionally uses only the Python standard
library so it can run in a fresh checkout.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence


ADAPTER_FILES = (
    "adapters/claude-code.md",
    "adapters/cursor.md",
    "adapters/codex.md",
    "adapters/github-copilot.md",
    "adapters/kimi.md",
    "adapters/astra.md",
)
REQUIRED_FILES = (
    "README.md",
    "CAPABILITIES.md",
    "WORKFLOW.md",
    "RESEARCH.md",
    "RULES.md",
    "EXPERIENCE.md",
    "CONTEXT.md",
    "DOMAIN.md",
    "ACCESS.md",
    "TICKETS.md",
    *(f"{number:02d}-{name}.md" for number, name in (
        (0, "agent-bootstrap"),
        (1, "primer"),
        (2, "ticket-problem-code"),
        (3, "iterate-plan"),
        (4, "new-understanding"),
        (5, "implement-plan-no-code"),
        (6, "iterate-execution"),
        (7, "readme-docs"),
        (8, "write-the-code"),
        (9, "harvest-experience"),
        (10, "onboarding-orchestrator"),
        (11, "programmatic-access"),
        (12, "meeting-intelligence"),
        (13, "newcomer-solution-walkthrough"),
        (14, "manager-communication"),
        (15, "agent-swarm"),
        (16, "pr-feedback"),
    )),
    "two-phase/BUILD.md",
    "two-phase/SCORE.md",
    *ADAPTER_FILES,
)
ROUTE_FILES = (
    "README.md",
    "CAPABILITIES.md",
    "00-agent-bootstrap.md",
    "two-phase/BUILD.md",
    "two-phase/SCORE.md",
    *ADAPTER_FILES,
)

# These are intentionally narrow: historical rule narratives can quote an old
# machine path as the mistake being taught. No other reusable prompt is exempt.
HISTORICAL_PATH_EXEMPTIONS = frozenset({"RULES.md"})

ACCESS_STATUSES = (
    "documented",
    "configured",
    "verified read",
    "write authorised",
    "blocked",
    "unavailable",
    "out of scope",
)

CORE_SECTIONS = {
    "README.md": ("## Choose A Route", "## File Map", "## Ticket State And Memory"),
    "WORKFLOW.md": (
        "Ticket State And Canonical Deliverables",
        "Artifact Registry",
        "Stable Findings And Delta Review",
        "Runtime States",
        "UNDERSTANDING_COMPLETE Is A Hard Phase Gate",
        "Same-approach failure circuit breaker",
        "Progressive Building",
        "Completion",
        "Handoff Format",
        "The Checks",
        "Empty rounds are not required",
        "Every lost point has an executable closer and check",
        "At ceiling never substitutes for an unmet 100 target",
    ),
    "RESEARCH.md": (
        "Evidence Language",
        "This Round's Job",
        "Define The Problem",
        "Class And Depth",
        "Check The Proven Way First",
        "pre-execution profile",
        "Bounded Measured Experiment Loops",
        "A repeated prompt does not reopen a settled fact",
        "Canonical Artifacts, Not Repeated Versions",
        "resuming the same reviewer",
    ),
    "adapters/claude-code.md": (
        "Artifact-proliferation preflight",
        "Inspect the final diff for unregistered files and duplicates",
        "PreToolUse hook",
    ),
    "RULES.md": ("## Index", "## The Format", "## The Rules"),
    "EXPERIENCE.md": (
        "## 0. Engineer, Role,",
        "## 6. Proactive Backlog",
        "## 8. Ticket Log",
        "## 12. Reusable Skills And Procedures",
        "## 13. Source And Provenance Index",
    ),
    "ACCESS.md": (
        "## 2. Connection inventory",
        "## 4. Read verification log",
        "## 5. Write authority register",
        "## 6. Access gaps and safe continuation",
    ),
    "two-phase/BUILD.md": ("Handoff", "Completion"),
    "two-phase/SCORE.md": ("Scoring", "Handoff", "Completion"),
}

TWO_PHASE_REQUIREMENTS = {
    "two-phase/BUILD.md": (
        "SCORE",
        "two working documents",
        "Artifact Registry",
        "canonical path",
        "exclusions",
        "explicit approval",
        "Verified",
        "every BUILD increment changes or verifies a registered deliverable or closes a verification finding",
        "Empty rounds are not required",
    ),
    "two-phase/SCORE.md": (
        "BUILD",
        "two working documents",
        "Finding ID + Artifact ID/path + section",
        "Review the delta",
        "never rewrite history",
        "exclusions",
        "explicit approval",
        "Verified",
        "Never state an overall percentage without this criterion-level reconciliation",
        "Every lost point has a closer and a check",
        "At ceiling never substitutes for an unmet 100 target",
        "Empty rounds are not required",
    ),
}

# High-confidence secret shapes, plus assignments with literal non-placeholder
# values. Documentation about secret *names* is deliberately not a violation.
SECRET_PATTERNS = (
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----")),
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("literal-credential", re.compile(
        r"(?i)\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|password|client[_-]?secret)"
        r"\b\s*[:=]\s*[\"']?(?!\$|\[|<|\{|val_\.\.\.|your[_-]|example|placeholder|redacted|none\b)"
        r"[A-Za-z0-9+/_.=-]{16,}"
    )),
)

MACHINE_PATH_PATTERN = re.compile(
    r"(?:file://)?(?:/Users/[^/\s`]+/|/home/[^/\s`]+/|/private/var/folders/|"
    r"[A-Za-z]:\\Users\\[^\\\s`]+\\)"
)
RULE_ID_PATTERN = re.compile(r"\bR\d{3}\b")
INDEX_RULE_PATTERN = re.compile(r"^-\s+\*\*(R\d{3})\*\*\s+—", re.MULTILINE)
BODY_RULE_PATTERN = re.compile(r"^#{2,3}\s+(R\d{3})\s+—", re.MULTILINE)
CHECK_PATTERN = re.compile(r"^(?:##\s+C(\d+)\.\s+|\*\*C(\d+)\s+[^*]+\.\*\*)", re.MULTILINE)
PLACEHOLDER_PATTERN = re.compile(r"^(?:\[.*\]|<.*>|[-—?]|n/?a|unknown|none\.?)$", re.IGNORECASE)


@dataclass(frozen=True)
class Issue:
    path: str
    line: int
    code: str
    message: str

    def format(self) -> str:
        location = f"{self.path}:{self.line}" if self.line else self.path
        return f"{location}: {self.code}: {self.message}"


class Reader:
    def __init__(self, root: Path):
        self.root = root
        self.texts: dict[str, str] = {}
        self.errors: list[Issue] = []

    def load(self) -> None:
        for relative in REQUIRED_FILES:
            path = self.root / relative
            if not path.is_file():
                self.errors.append(Issue(relative, 0, "E001", "required framework file is missing"))
                continue
            try:
                raw = path.read_bytes()
                text = raw.decode("utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                self.errors.append(Issue(relative, 0, "E002", f"cannot read UTF-8 file: {exc}"))
                continue
            self.texts[relative] = text
            if not raw.endswith(b"\n"):
                self.errors.append(Issue(relative, text.count("\n") + 1, "E101", "file must end with a newline"))

    def line(self, relative: str, offset: int) -> int:
        return self.texts.get(relative, "").count("\n", 0, offset) + 1


def without_fenced_code(text: str) -> str:
    """Replace fenced lines with blank lines, preserving offsets and line numbers."""
    output: list[str] = []
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker[0] * 3
                output.append("\n" if line.endswith("\n") else "")
                continue
            if marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
                output.append("\n" if line.endswith("\n") else "")
                continue
        output.append("\n" if fence is not None and line.endswith("\n") else ("" if fence is not None else line))
    return "".join(output)


def check_fences(reader: Reader) -> Iterable[Issue]:
    for relative, text in reader.texts.items():
        stack: tuple[str, int] | None = None
        for number, line in enumerate(text.splitlines(), 1):
            match = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
            if not match:
                continue
            marker, trailing = match.groups()
            if stack is None:
                stack = (marker, number)
            elif marker[0] == stack[0][0] and len(marker) >= len(stack[0]):
                if trailing.strip():
                    yield Issue(relative, number, "E103", "closing fence cannot have trailing text")
                stack = None
        if stack is not None:
            yield Issue(relative, stack[1], "E102", f"unclosed {stack[0][0] * 3} code fence")


def check_rules(reader: Reader) -> Iterable[Issue]:
    relative = "RULES.md"
    text = reader.texts.get(relative)
    if text is None:
        return
    plain = without_fenced_code(text)
    index_match = re.search(r"^##\s+Index\b.*$", plain, re.MULTILINE)
    if not index_match:
        yield Issue(relative, 0, "E201", "missing rule Index section")
        return
    next_section = re.search(r"^##\s+", plain[index_match.end():], re.MULTILINE)
    index_end = index_match.end() + (next_section.start() if next_section else len(plain) - index_match.end())
    index_text = plain[index_match.end():index_end]
    body_text = plain[:index_match.start()] + plain[index_end:]
    index_ids = INDEX_RULE_PATTERN.findall(index_text)
    body_ids = BODY_RULE_PATTERN.findall(body_text)
    for label, ids in (("index", index_ids), ("body", body_ids)):
        for rule_id, count in sorted(Counter(ids).items()):
            if count != 1:
                yield Issue(relative, 0, "E202", f"duplicate {label} rule ID {rule_id}: {count} occurrences")
    missing_body = sorted(set(index_ids) - set(body_ids))
    missing_index = sorted(set(body_ids) - set(index_ids))
    if missing_body:
        yield Issue(relative, 0, "E203", "indexed rules have no body: " + ", ".join(missing_body))
    if missing_index:
        yield Issue(relative, 0, "E204", "rule bodies missing from index: " + ", ".join(missing_index))
    if not index_ids:
        yield Issue(relative, reader.line(relative, index_match.start()), "E205", "rule Index contains no valid '- **R###** —' entries")
    if not body_ids:
        yield Issue(relative, 0, "E206", "no rule body headings found")


def check_checks(reader: Reader) -> Iterable[Issue]:
    relative = "WORKFLOW.md"
    text = reader.texts.get(relative)
    if text is None:
        return
    plain = without_fenced_code(text)
    matches = list(CHECK_PATTERN.finditer(plain))
    found = [int(match.group(1) or match.group(2)) for match in matches]
    expected = list(range(1, 20))
    if found != expected:
        yield Issue(relative, 0, "E301", f"C1-C19 headings must be unique and ordered; found {found or 'none'}")
    for number in expected:
        if number not in found:
            yield Issue(relative, 0, "E302", f"missing required check C{number}")


def check_core_sections(reader: Reader) -> Iterable[Issue]:
    for relative, needles in CORE_SECTIONS.items():
        text = reader.texts.get(relative)
        if text is None:
            continue
        for needle in needles:
            if needle.lower() not in text.lower():
                yield Issue(relative, 0, "E401", f"required core section or contract is missing: {needle!r}")
    for relative, needles in TWO_PHASE_REQUIREMENTS.items():
        text = reader.texts.get(relative)
        if text is None:
            continue
        for needle in needles:
            if needle.lower() not in text.lower():
                yield Issue(relative, 0, "E402", f"two-phase adapter lost operational requirement: {needle!r}")


def check_routes(reader: Reader) -> Iterable[Issue]:
    """Resolve Markdown/backtick routes in navigation files and all adapters."""
    for relative in ROUTE_FILES:
        text = reader.texts.get(relative)
        if text is None:
            continue
        candidates = re.findall(r"`([^`\n]+\.md)`", without_fenced_code(text))
        for route in candidates:
            if Path(route).name in ("AGENTS.md", "AGENTS.override.md", "CLAUDE.md"):
                continue  # Optional project/harness instructions, not required framework files.
            if "<" in route or route.startswith(("http://", "https://")) or " " in route.strip():
                continue
            local_target = (reader.root / relative).parent / route
            root_target = reader.root / route
            if not local_target.resolve().is_file() and not root_target.resolve().is_file():
                offset = text.find(f"`{route}`")
                yield Issue(relative, reader.line(relative, offset), "E501", f"route target does not exist: {route}")


def iter_table_rows(text: str) -> Iterable[tuple[int, list[str]]]:
    for number, line in enumerate(text.splitlines(), 1):
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if cells and not all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
            yield number, cells


def meaningful(cell: str) -> bool:
    cleaned = cell.strip().strip("`").strip()
    return bool(cleaned) and not PLACEHOLDER_PATTERN.fullmatch(cleaned)


def check_access(reader: Reader) -> Iterable[Issue]:
    relative = "ACCESS.md"
    text = reader.texts.get(relative)
    if text is None:
        return
    in_inventory = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            in_inventory = line.startswith("## 2. Connection inventory")
    for number, cells in iter_table_rows(text[text.find("## 2. Connection inventory"):text.find("## 3. Secret references")]):
        if len(cells) < 10 or cells[0] in ("ID",) or not re.fullmatch(r"A-\d{3}", cells[0]):
            continue
        status = cells[6].lower()
        # Bracketed template rows document the schema and are not evidence claims.
        is_template = cells[1].startswith("[") and cells[1].endswith("]")
        if is_template:
            continue
        if status not in ACCESS_STATUSES:
            yield Issue(relative, number, "E601", f"{cells[0]} has invalid status {cells[6]!r}; expected one of {', '.join(ACCESS_STATUSES)}")
        if status in ("verified read", "write authorised"):
            if not meaningful(cells[7]):
                yield Issue(relative, number, "E602", f"{cells[0]} claims {status!r} without a read-evidence pointer")
            if not meaningful(cells[8]):
                yield Issue(relative, number, "E603", f"{cells[0]} claims {status!r} without an observation timestamp")
        if status in ("blocked", "unavailable") and not meaningful(cells[9]):
            yield Issue(relative, number, "E604", f"{cells[0]} is {status} but has no owner/next action")


def check_secrets_and_paths(reader: Reader) -> Iterable[Issue]:
    for relative, text in reader.texts.items():
        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                yield Issue(relative, reader.line(relative, match.start()), "E701", f"possible {label} value; use a secret reference instead")
        if relative in HISTORICAL_PATH_EXEMPTIONS:
            continue
        for match in MACHINE_PATH_PATTERN.finditer(text):
            yield Issue(relative, reader.line(relative, match.start()), "E702", "machine-specific absolute path in reusable prompt; use relative discovery or a parameter")


def validate_framework(root: Path | str) -> list[Issue]:
    root = Path(root).expanduser().resolve()
    if not root.is_dir():
        return [Issue(str(root), 0, "E000", "framework root is not a directory")]
    reader = Reader(root)
    reader.load()
    issues = list(reader.errors)
    for check in (check_fences, check_rules, check_checks, check_core_sections, check_routes, check_access, check_secrets_and_paths):
        issues.extend(check(reader))
    return sorted(issues, key=lambda issue: (issue.path, issue.line, issue.code))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="framework root (default: parent of scripts/)")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    issues = validate_framework(args.root)
    for issue in issues:
        print(issue.format(), file=sys.stderr)
    if issues:
        print(f"Framework validation FAILED: {len(issues)} defect(s).", file=sys.stderr)
        return 1
    print(f"Framework validation passed: {len(REQUIRED_FILES)} required files including CAPABILITIES.md and {len(ADAPTER_FILES)} adapters; C1-C19, routes across those files, rules, safety and adapter checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
