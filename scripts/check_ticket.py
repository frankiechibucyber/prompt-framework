#!/usr/bin/env python3
"""Validate ticket working documents and block unsupported completion claims.

The inputs are the living <TICKET>-understanding.md and append-only
<TICKET>-scoring.md files. This is a deterministic document/evidence gate, not a
judge of solution quality and not an LLM behavioral test.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dataclasses import asdict
from typing import Iterable, Sequence

from validate_framework import Issue, without_fenced_code


RUNTIME_STATES = (
    "DISCOVER", "UNDERSTAND", "PLAN", "IMPLEMENT", "REVIEW", "VERIFY",
    "DOCUMENT", "HARVEST", "DONE", "BLOCKED", "PAUSED", "CANCELLED",
)
STATE_PATTERN = re.compile(
    r"^\s*(?:[-*]\s*)?(?:\*\*)?(?:runtime state|current state|state|current phase)(?:\*\*)?\s*:\s*([A-Z]+)\b",
    re.IGNORECASE | re.MULTILINE,
)
PLACEHOLDER = re.compile(r"^(?:\[.*\]|<.*>|[-—?]|tbd|todo|unknown|n/?a|none\.?)$", re.IGNORECASE)
EXCLUSION_REASONS = re.compile(
    r"(?i)\b(?:unnecessary|redundant|unsafe|unauthori[sz]ed|disproportionate|"
    r"not decision[- ]changing|not applicable|out of scope|already (?:run|covered)|"
    r"no (?:material )?(?:decision|requirement)|accepted by|human[- ]only)\b"
)
EXECUTION_EVIDENCE = re.compile(
    r"(?i)(?:```(?:text|console|bash|sh|shell|output)?\s*$|"
    r"^\s*(?:command|cmd|exit(?:\s+code)?|output|result|observed)\s*:|"
    r"\bexit(?:ed)?\s+(?:code\s+)?[01]\b|\b\d+\s+tests?\s+(?:passed|failed)\b)",
    re.MULTILINE,
)


def meaningful(value: str) -> bool:
    value = value.strip().strip("`").strip()
    return bool(value) and not PLACEHOLDER.fullmatch(value)


def has_heading(text: str, pattern: str) -> bool:
    return bool(re.search(rf"^#{{1,6}}\s+.*(?:{pattern}).*$", text, re.IGNORECASE | re.MULTILINE))


def section(text: str, pattern: str) -> str:
    match = re.search(rf"^(#{{1,6}})\s+.*(?:{pattern}).*$", text, re.IGNORECASE | re.MULTILINE)
    if not match:
        return ""
    level = len(match.group(1))
    following = re.search(rf"^#{{1,{level}}}\s+", text[match.end():], re.MULTILINE)
    end = match.end() + (following.start() if following else len(text) - match.end())
    return text[match.end():end]


def table_rows(text: str) -> Iterable[tuple[int, list[str]]]:
    for number, line in enumerate(text.splitlines(), 1):
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and not all(re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) for cell in cells):
            yield number, cells


COMMAND_EVIDENCE = re.compile(
    r"(?i)(?:\b(?:command|cmd)\s*:|`[^`\n]+`|"
    r"\b(?:python\d*|pytest|unittest|npm|pnpm|yarn|node|git|make|cargo|go)\b[^\n;|]*)"
)
OBSERVED_EVIDENCE = re.compile(
    r"(?i)(?:\b(?:output|observed|result)\s*:|"
    r"\bexit(?:ed)?(?:\s+code)?\s+[01]\b|"
    r"\b\d+\s+tests?\s+(?:passed|failed)\b|"
    r"\b(?:passed|failed)\s*:\s*\d+\b)"
)


def has_row_execution_evidence(value: str) -> bool:
    """Require both an executed command and its observed result in one table cell."""
    return meaningful(value) and bool(COMMAND_EVIDENCE.search(value)) and bool(OBSERVED_EVIDENCE.search(value))


def evidence_table_rows(
    text: str,
    evidence_headers: tuple[str, ...],
    status_header: str,
    evidence_fallback: int,
    status_fallback: int,
) -> Iterable[tuple[int, list[str], str, str]]:
    """Yield row-local evidence/status using headers, with legacy positional fallback."""
    evidence_index = evidence_fallback
    status_index = status_fallback
    header_seen = False
    for number, cells in table_rows(text):
        normalized = [cell.strip().strip("`*_").strip().lower() for cell in cells]
        if normalized and normalized[0] in ("component", "name", "requirement", "id", "requirement id"):
            if status_header in normalized:
                status_index = normalized.index(status_header)
                for candidate in evidence_headers:
                    if candidate in normalized:
                        evidence_index = normalized.index(candidate)
                        break
                header_seen = True
            continue
        status = cells[status_index] if status_index < len(cells) else ""
        evidence = cells[evidence_index] if evidence_index < len(cells) else ""
        # Unlabelled legacy tables retain their original column positions.
        if not header_seen:
            status = cells[status_fallback] if status_fallback < len(cells) else status
            evidence = cells[evidence_fallback] if evidence_fallback < len(cells) else evidence
        yield number, cells, evidence, status


def completion_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for line in section(text, r"completion evidence").splitlines():
        match = re.match(r"^\s*(?:[-*]\s*)?(?:\*\*)?([^:*]+?)(?:\*\*)?\s*:\s*(.*?)\s*$", line)
        if match:
            fields[match.group(1).strip().lower()] = match.group(2).strip()
    return fields


def has_detail(value: str) -> bool:
    detail = re.split(r"\s+(?:—|--)\s+", value, maxsplit=1)
    return len(detail) == 2 and meaningful(detail[1])


def reconciliation_supported(value: str) -> bool:
    details = re.split(r"\s+(?:—|--)\s+", value, maxsplit=1)
    if len(details) != 2 or not meaningful(details[1]):
        return False
    if re.search(r"(?i)\bupdated\b", details[0]):
        return True
    fallback = re.search(r"(?i)\b(?:in-chat|unavailable|fileless|no filesystem)\b", details[0])
    reason = re.search(r"(?i)(?:\bbecause\b|no filesystem|fileless|unavailable|not available|out of scope)", details[1])
    return bool(fallback and reason)


def check_done_closure(upath: Path, understanding: str, issues: list[Issue]) -> None:
    """DONE requires explicit, structured evidence for every documented closure gate."""
    name = str(upath)
    fields = completion_fields(understanding)

    def require(code: str, label: str, valid: bool, detail: str) -> None:
        if not valid:
            issues.append(Issue(name, 0, code, f"DONE completion evidence invalid or missing for {label}: {detail}"))

    convergence = fields.get("understanding convergence", "")
    require(
        "T410", "understanding convergence",
        bool(re.search(r"(?i)\ball\s+15\s+lines?\s+answered\b", convergence)
             and re.search(r"(?i)\ball\s+findings\s+closed\b", convergence)
             and re.search(r"(?i)\baffected\s+checks\s+green\b", convergence)
             and re.search(r"(?i)\bcurrent\s+revision\s+reviewed\b", convergence)),
        "record all 15 lines answered; all findings closed; affected checks green; current revision reviewed",
    )
    perfect = fields.get("definition of perfect", "")
    require("T411", "Definition of Perfect", bool(re.search(r"(?i)\bsourced\b.*\bstable\b", perfect) and has_detail(perfect)), "record sourced and stable status plus its source")
    choices = fields.get("defended choices", "")
    require("T412", "defended choices", bool(re.search(r"(?i)\ball\s+meaningful\s+choices\b.*\bdefended\s+winners?\b", choices) and has_detail(choices)), "record defended winners plus decision evidence")

    trace = section(understanding, r"requirement traceability")
    trace_rows = list(evidence_table_rows(trace, ("verification", "evidence"), "status", 2, 3))
    require("T413", "requirement coverage", bool(trace_rows), "provide at least one traceable requirement")
    for number, cells, evidence, status in trace_rows:
        if not re.fullmatch(r"(?i)covered", status.strip()) or not has_row_execution_evidence(evidence):
            issues.append(Issue(name, number, "T413", f"DONE requirement {cells[0]!r} must be Covered with command and observed output in its own verification cell"))

    components = section(understanding, r"component (?:status )?ledger|component status")
    component_rows = list(evidence_table_rows(components, ("evidence", "verification"), "status", 3, 1))
    require("T414", "component verification", bool(component_rows), "provide at least one component")
    for number, cells, evidence, status in component_rows:
        if not re.fullmatch(r"(?i)verified", status.strip()) or not has_row_execution_evidence(evidence):
            issues.append(Issue(name, number, "T414", f"DONE component {cells[0]!r} must be Verified with command and observed output in its own evidence cell"))

    writers = fields.get("writers", "")
    require("T415", "writers", bool(re.search(r"(?i)\b(?:no\s+active\s+writers|stopped)\b", writers) and re.search(r"(?i)\bownership\s+released\b", writers)), "record no active/stopped writers and ownership released")
    harvest = fields.get("harvest", "")
    require("T416", "HARVEST", bool(re.search(r"(?i)\bcompleted\b", harvest) and has_detail(harvest)), "record completion plus harvest evidence")
    require("T417", "EXPERIENCE reconciliation", reconciliation_supported(fields.get("experience reconciliation", "")), "record an update with evidence or an in-chat/unavailable fallback with a proportional reason")
    require("T418", "TICKETS reconciliation", reconciliation_supported(fields.get("tickets reconciliation", "")), "record an update with evidence or an in-chat/unavailable fallback with a proportional reason")
    review = fields.get("review", "")
    independent = bool(re.search(r"(?i)\bindependent\s+review\b", review) and has_detail(review))
    self_review = bool(re.search(r"(?i)\bself-review\b", review) and re.search(r"(?i)\bnot\s+independent\b", review))
    require("T419", "review", independent or self_review, "identify independent review or honestly label self-review as not independent")


def load_document(path: Path, label: str, issues: list[Issue]) -> str:
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        issues.append(Issue(str(path), 0, "T001", f"cannot read {label} as UTF-8: {exc}"))
        return ""
    if not raw.endswith(b"\n"):
        issues.append(Issue(str(path), text.count("\n") + 1, "T002", f"{label} must end with a newline"))
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if not match:
            continue
        if fence is None:
            fence = (match.group(1), number)
        elif match.group(1)[0] == fence[0][0] and len(match.group(1)) >= len(fence[0]):
            fence = None
    if fence:
        issues.append(Issue(str(path), fence[1], "T003", f"{label} has an unclosed code fence"))
    return text


def check_understanding(path: Path, text: str, issues: list[Issue]) -> None:
    name = str(path)
    required = {
        "T101": r"objective|high-level overview|the story",
        "T102": r"definition of perfect",
        "T103": r"scope profile|documented exclusions",
        "T104": r"component (?:status )?ledger|component status",
        "T105": r"requirement traceability|requirements?(?: and verification)?",
        "T106": r"handoff",
    }
    for code, pattern in required.items():
        if not has_heading(text, pattern):
            issues.append(Issue(name, 0, code, f"understanding is missing required section matching {pattern!r}"))

    plain = without_fenced_code(text)
    state_match = STATE_PATTERN.search(plain)
    if not state_match:
        issues.append(Issue(name, 0, "T107", "record an explicit current runtime state near the top of understanding"))
    elif state_match.group(1) not in RUNTIME_STATES:
        line = text.count("\n", 0, state_match.start()) + 1
        issues.append(Issue(name, line, "T108", f"unknown runtime state {state_match.group(1)!r}; expected {', '.join(RUNTIME_STATES)}"))

    if not re.search(r"(?i)plan completeness", plain) or not re.search(r"(?i)build completeness", plain):
        issues.append(Issue(name, 0, "T109", "track plan completeness and build completeness separately"))

    component_section = section(text, r"component (?:status )?ledger|component status")
    if component_section:
        for number, cells, evidence, status in evidence_table_rows(component_section, ("evidence", "verification"), "status", 3, 1):
            if re.fullmatch(r"(?i)verified", status.strip()) and not has_row_execution_evidence(evidence):
                issues.append(Issue(name, number, "T110", f"Verified component {cells[0]!r} lacks a command and observed output in its own evidence cell"))

    trace = section(text, r"requirement traceability")
    if trace:
        for number, cells, evidence, status in evidence_table_rows(trace, ("verification", "evidence"), "status", 2, 3):
            if re.fullmatch(r"(?i)covered", status.strip()) and not has_row_execution_evidence(evidence):
                issues.append(Issue(name, number, "T111", f"Covered requirement {cells[0]!r} lacks a command and observed output in its own verification cell"))


def check_scoring(path: Path, text: str, issues: list[Issue]) -> None:
    name = str(path)
    if not re.search(r"(?im)^#{1,6}\s+.*\bround\s*\d*\b", text) and not re.search(r"(?im)^\s*(?:\*\*)?round(?:\*\*)?\s*:\s*\d+", text):
        issues.append(Issue(name, 0, "T201", "scoring must identify its critique round"))
    for code, pattern, description in (
        ("T202", r"verdict|score|confidence|assessment", "verdict, score, confidence, or assessment"),
        ("T203", r"evidence|what (?:I|we) ran|commands?|verification", "executed evidence or explicit reasoning basis"),
        ("T204", r"handoff", "handoff to the next round"),
    ):
        if not re.search(pattern, text, re.IGNORECASE):
            issues.append(Issue(name, 0, code, f"scoring is missing {description}"))
    if re.search(r"(?i)(?:^|\s)(?:100\s*/\s*100|100%|score\s*[:=]?\s*100\b)", without_fenced_code(text)):
        for code, pattern, label in (
            ("T205", r"scale", "numeric scale"),
            ("T206", r"criteria", "observable criteria"),
            ("T207", r"evidence|command|output|source", "supporting evidence"),
        ):
            if not re.search(pattern, text, re.IGNORECASE):
                issues.append(Issue(name, 0, code, f"100/100 or 100% claim is missing mandatory {label}"))


def check_handoff(understanding_path: Path, scoring_path: Path, understanding: str, scoring: str, issues: list[Issue]) -> None:
    # The most recently supplied document is not necessarily newest on disk; both
    # handoffs must be structurally usable and neither may silently drop unknowns.
    for path, text in ((understanding_path, understanding), (scoring_path, scoring)):
        handoff = section(text, r"handoff(?: to the next round)?")
        if not handoff:
            continue
        if not re.search(r"(?i)next|what .* should do", handoff):
            issues.append(Issue(str(path), 0, "T301", "handoff needs an exact next action"))
        if not re.search(r"(?i)unknown|open gaps?|what remains", handoff):
            issues.append(Issue(str(path), 0, "T302", "handoff must carry open gaps or unknowns explicitly"))
        run_table = section(handoff, r"what .*should run|what .*should be run")
        if run_table:
            for number, cells in table_rows(run_table):
                if cells[0].lower() in ("command / query / spike", "command", "check"):
                    continue
                if len(cells) < 2 or not meaningful(cells[-1]):
                    issues.append(Issue(str(path), number, "T303", "each deferred run item must name the decision or reason it matters"))


def check_exclusions(text: str) -> tuple[bool, list[str]]:
    exclusions = section(text, r"documented exclusions|verification exclusions|scope profile and documented exclusions")
    if not exclusions:
        return False, []
    rows = []
    for _, cells in table_rows(exclusions):
        if cells[0].lower() in ("check", "check or area not run", "area", "dimension"):
            continue
        rows.append(" | ".join(cells))
    prose = [line.strip(" -*") for line in exclusions.splitlines() if meaningful(line) and not line.lstrip().startswith(("|", "#"))]
    entries = rows + prose
    valid = [row for row in entries if EXCLUSION_REASONS.search(row)]
    return bool(valid) and len(valid) == len(entries), valid


def check_completion_claims(upath: Path, spath: Path, understanding: str, scoring: str, issues: list[Issue]) -> None:
    combined = understanding + "\n" + scoring
    plain = without_fenced_code(combined)
    at_ceiling = bool(re.search(r"(?i)\bAt ceiling\s*:", plain))
    state_match = STATE_PATTERN.search(without_fenced_code(understanding))
    done_claim = bool(state_match and state_match.group(1).upper() == "DONE")
    perfect_claim = bool(re.search(r"(?i)(?:\b100\s*/\s*100\b|\b100%\s+(?:complete|understood|understanding))", plain))
    if not (at_ceiling or done_claim or perfect_claim):
        return

    evidence_ok = bool(EXECUTION_EVIDENCE.search(combined)) and bool(re.search(r"(?i)evidence", combined))
    if not evidence_ok:
        issues.append(Issue(str(upath), 0, "T401", "DONE/At ceiling/100% completion claim lacks executed evidence and observed output"))

    exclusions_ok, _ = check_exclusions(combined)
    no_exclusions = bool(re.search(r"(?i)no (?:material )?exclusions|exclusions\s*:\s*none", combined))
    undocumented = []
    for line in plain.splitlines():
        lowered = line.lower()
        if "check or area not run" in lowered or lowered.startswith("| why"):
            continue
        if re.search(r"(?i)\b(?:excluded|not run|skipped|blocked)\b", line) and not EXCLUSION_REASONS.search(line):
            undocumented.append(line.strip())
    if not re.search(r"(?i)documented exclusions|verification exclusions", combined) and not no_exclusions:
        issues.append(Issue(str(upath), 0, "T402", "completion claim must document exclusions or explicitly state that there are none"))
    elif (undocumented or (re.search(r"(?i)excluded|not run|skipped|blocked", combined) and not exclusions_ok)) and not no_exclusions:
        issues.append(Issue(str(upath), 0, "T403", "each excluded/unrun check needs its own proportional documented reason; undocumented: " + ("; ".join(undocumented[:3]) or "invalid exclusion entry")))

    trace = section(understanding, r"requirement traceability")
    if not trace:
        issues.append(Issue(str(upath), 0, "T404", "completion claim requires a requirement traceability section"))
    else:
        for number, cells, evidence, status in evidence_table_rows(trace, ("verification", "evidence"), "status", 2, 3):
            if re.fullmatch(r"(?i)(?:partial|missing)", status.strip()):
                issues.append(Issue(str(upath), number, "T405", "cannot claim DONE/At ceiling while a requirement is Partial or Missing"))
            elif re.fullmatch(r"(?i)covered", status.strip()) and not has_row_execution_evidence(evidence):
                issues.append(Issue(str(upath), number, "T406", f"Covered requirement {cells[0]!r} lacks executed verification evidence in its own row"))

    if at_ceiling:
        if not re.search(r"(?i)expected value|cost.{0,20}risk|risk.{0,20}cost", combined):
            issues.append(Issue(str(spath), 0, "T407", "At ceiling claim needs an expected-value cost/risk rationale"))
        if re.search(r"(?i)budget (?:exhausted|ran out)|tool(?:ing)? (?:exhausted|unavailable)|access (?:exhausted|unavailable)", combined):
            issues.append(Issue(str(spath), 0, "T408", "budget, tooling, or access exhaustion is BLOCKED/PAUSED, never At ceiling"))
    if done_claim:
        components = section(understanding, r"component (?:status )?ledger|component status")
        if components and re.search(r"\b(?:Researching|Settled|Built)\b", without_fenced_code(components), re.IGNORECASE):
            issues.append(Issue(str(upath), 0, "T409", "DONE is invalid while the component ledger contains Researching, Settled, or unverified Built work"))
        check_done_closure(upath, understanding, issues)


def check_convergence_hygiene(upath: Path, spath: Path, understanding: str, scoring: str, issues: list[Issue]) -> None:
    """Detect the convergence anti-patterns the framework forbids in ticket docs."""
    docs = ((upath, understanding), (spath, scoring))

    versioned = re.compile(
        r"(?i)\b[A-Za-z0-9][A-Za-z0-9_-]*-(?:v\d+|final(?:-final)*|reviewer[-\w]*|round-?\d+|copy)\.(?:md|markdown|txt|docx|pdf)\b"
    )
    for path, text in docs:
        for match in versioned.finditer(without_fenced_code(text)):
            line = text.count("\n", 0, match.start()) + 1
            issues.append(Issue(str(path), line, "T401",
                f"versioned/reviewer-specific artifact copy {match.group(0)!r}; improve the one registered canonical path in place"))

    deduction_lines: dict[str, list[int]] = {}
    for offset, line_text in enumerate(scoring.splitlines(), start=1):
        ids = re.findall(r"\bF-\d+\b", line_text)
        if ids and re.search(r"(?i)deduct|-\s?\d+\s*(?:points?|pts?)\b", line_text):
            for fid in ids:
                deduction_lines.setdefault(fid, []).append(offset)
    for fid, lines in sorted(deduction_lines.items()):
        if len(set(lines)) > 1:
            issues.append(Issue(str(spath), lines[1], "T402",
                f"finding {fid} is deducted on multiple lines; one underlying defect is deducted once — reopen the same Finding ID instead"))

    round_pattern = re.compile(r"(?im)^#{1,6}\s+.*\bround\b.*$|^\s*(?:\*\*)?round(?:\*\*)?\s*:\s*\d+.*$")
    boundaries = [m.start() for m in round_pattern.finditer(scoring)] + [len(scoring)]
    for index in range(len(boundaries) - 1):
        body = scoring[boundaries[index]:boundaries[index + 1]]
        plain = without_fenced_code(body)
        reports_nothing = re.search(r"(?i)no (?:new )?(?:findings?|changes?|gaps?|issues?)\b", plain)
        closes_something = re.search(r"(?i)closed|closure|verified|fixed|resolved|corrected|implemented", plain)
        if reports_nothing and not closes_something and len(plain.strip()) > 0:
            line = scoring.count("\n", 0, boundaries[index]) + 1
            issues.append(Issue(str(spath), line, "T403",
                "round reports no findings and closes nothing; empty rounds are not required — converge instead of auditing again"))

    fresh_then_resumed = re.compile(r"(?is)\bfresh\b[\s\S]{0,120}?\bresum\w*")
    for path, text in docs:
        for match in fresh_then_resumed.finditer(without_fenced_code(text)):
            line = text.count("\n", 0, match.start()) + 1
            issues.append(Issue(str(path), line, "T404",
                "a resumed reviewer is presented as fresh; continued review must be labelled continued, not fresh independence"))


def validate_ticket(understanding_path: Path | str, scoring_path: Path | str) -> list[Issue]:
    upath = Path(understanding_path).expanduser().resolve()
    spath = Path(scoring_path).expanduser().resolve()
    issues: list[Issue] = []
    if upath == spath:
        return [Issue(str(upath), 0, "T090", "understanding and scoring must be separate documents")]
    understanding = load_document(upath, "understanding", issues)
    scoring = load_document(spath, "scoring", issues)
    if upath.name.endswith("-understanding.md") and spath.name.endswith("-scoring.md"):
        if upath.name.removesuffix("-understanding.md") != spath.name.removesuffix("-scoring.md"):
            issues.append(Issue(str(spath), 0, "T091", "understanding/scoring ticket IDs do not match"))
    if understanding:
        check_understanding(upath, understanding, issues)
    if scoring:
        check_scoring(spath, scoring, issues)
    if understanding and scoring:
        check_handoff(upath, spath, understanding, scoring, issues)
        check_completion_claims(upath, spath, understanding, scoring, issues)
        check_convergence_hygiene(upath, spath, understanding, scoring, issues)
    return sorted(issues, key=lambda issue: (issue.path, issue.line, issue.code))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", metavar="PATH", help="optional positional UNDERSTANDING SCORING pair")
    parser.add_argument("--understanding", type=Path, help="path to <TICKET>-understanding.md")
    parser.add_argument("--scoring", type=Path, help="path to <TICKET>-scoring.md")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="diagnostic output format")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.paths:
        if len(args.paths) != 2 or args.understanding or args.scoring:
            args.parser.error("use either two positional paths or --understanding and --scoring, not both")
        understanding, scoring = map(Path, args.paths)
    else:
        if not args.understanding or not args.scoring:
            args.parser.error("both --understanding and --scoring are required")
        understanding, scoring = args.understanding, args.scoring
    issues = validate_ticket(understanding, scoring)
    if args.format == "json":
        print(json.dumps({"ok": not issues, "issues": [asdict(issue) for issue in issues]}, indent=2))
    else:
        for issue in issues:
            print(issue.format(), file=sys.stderr)
    if issues:
        if args.format == "text":
            print(f"Ticket validation FAILED: {len(issues)} defect(s).", file=sys.stderr)
        return 1
    if args.format == "text":
        print("Ticket validation passed: state, handoffs, traceability, evidence, exclusions, and completion claims are internally supported.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
