"""Validate repository governance, curriculum, progress state, and manuscript scope."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from fnmatch import fnmatchcase
from pathlib import Path

from lesson_workflow import (
    EVIDENCE_STATES, GATES, REVIEWED_STATES, TRANSITIONS, current_cycle,
    fingerprint as manuscript_digest, ledger_errors,
)
from manuscript_source import ATTRIBUTE_ID, CALIBRATION, HEADING, parts, relative, scopes
from validation_common import (
    ROOT,
    load_curriculum,
    load_progress,
    print_result,
    section_status,
)


REQUIRED_FILES = [
    "AGENTS.md",
    "BOOK_CHARTER.md",
    "CURRICULUM.md",
    "CURRICULUM.yaml",
    "LESSON_SCHEMA.yaml",
    "PEDAGOGICAL_DEPENDENCIES.md",
    "STYLE_GUIDE.md",
    "RESEARCH_POLICY.md",
    "NOTATION.md",
    "GLOSSARY.md",
    "MARKET_RULES.md",
    "CONTINUITY.md",
    "PROGRESS.yaml",
    "_quarto.yml",
    "index.qmd",
    "references.qmd",
    "references/references.bib",
    "templates/SECTION_PLAN.md",
    "templates/RESEARCH_PACKET.md",
    "templates/REVIEW_REPORT.md",
    "templates/SECTION_EVALUATION.md",
    "LESSON_PRODUCTION.md",
    "REVIEW_ROUTING.yaml",
]

REQUIRED_SKILLS = [
    "section-planning",
    "source-research",
    "section-writing",
    "market-review",
    "quantitative-review",
    "continuity-review",
    "citation-audit",
    "final-editing",
    "lesson-production",
]

LATE_STATES = {"in_review", "revising", *REVIEWED_STATES}
MANUSCRIPT_STATES = {"drafting", "blocked", *LATE_STATES}


def public_render_errors(config: str, chapter_sources: list[str]) -> list[str]:
    """Keep raw editorial lesson sources out of the root book render inputs."""
    config = config.replace("\\", "/")
    if not re.search(r"(?m)^  render:\s*(?:\[|\n\s+-\s+)", config):
        return ["the public book requires an explicit project.render list"]
    errors = []
    for token in re.findall(r'''"[^"\r\n]+"|'[^'\r\n]+'|[^\s,\[\]{}:]+''', config):
        path = token.strip("\"'").removeprefix("./").lstrip("/")
        if path.startswith("!") or "://" in token:
            continue
        if (path.startswith("manuscript/chapters/") and path.endswith(".qmd")
                or any(fnmatchcase(source, path) for source in chapter_sources)):
            errors.append(f"public render may only use compiled chapter inputs: {path}")
    return list(dict.fromkeys(errors))


def lesson_errors(source: str, section_id: str, canonical_title: str | None = None) -> list[str]:
    metadata, prose, _ = parts(source)
    anchor = "sec-" + section_id.lower().replace(".", "-")
    expected = {"chapter-id": section_id.rsplit(".", 1)[0], "lesson-anchor": anchor}
    errors = [f"requires {key}: {value}" for key, value in expected.items() if metadata.get(key) != value]
    if not metadata.get("title"):
        errors.append("requires title frontmatter")
    elif canonical_title is not None and metadata["title"] != canonical_title:
        errors.append("title frontmatter must match the canonical curriculum")
    headings = HEADING.findall(prose)
    level = 1
    lesson_headings = [title for marks, title in headings if len(marks) == 2]
    if len(lesson_headings) != 1 or headings[0] != ("##", lesson_headings[0]) or anchor not in ATTRIBUTE_ID.findall(lesson_headings[0]):
        errors.append(f"first body heading must be the sole level-two lesson heading with #{anchor}")
    elif canonical_title is not None and re.sub(r"\s*\{[^{}]+\}\s*$", "", lesson_headings[0]) != canonical_title:
        errors.append("lesson heading must match the canonical title")
    for marks, _ in headings:
        depth = len(marks)
        if depth == 1 or depth > level + 1:
            errors.append("heading level conflicts with the lesson hierarchy")
            break
        level = depth
    return errors


def validate_approved(source: str, location: str, event: dict) -> list[str]:
    if event.get("manuscript") != location or not re.fullmatch(r"[a-f0-9]{64}", str(event.get("manuscript_sha256", ""))):
        return ["approval event requires the manuscript path and its normalized SHA-256"]
    if event["manuscript_sha256"] != manuscript_digest(source):
        return ["approved manuscript differs from the recorded text. Reopen for revision and review"]
    return []


def compare_section_history(progress: dict, baseline: dict) -> list[str]:
    previous = [event for event in baseline["history"] if isinstance(event, dict) and "section_id" in event]
    proposed = [event for event in progress["history"] if isinstance(event, dict) and "section_id" in event]
    if proposed[:len(previous)] != previous:
        return ["previously recorded section transitions must be preserved in order and without changes"]
    return []


def validate_history_baseline(progress: dict, revision: str) -> list[str]:
    if not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", revision):
        return ["BOOK_APPROVAL_BASE must identify a full Git commit"]
    try:
        prior = subprocess.run(
            ["git", "show", f"{revision}:PROGRESS.yaml"], cwd=ROOT, check=True,
            capture_output=True, encoding="utf-8", timeout=10,
        )
        return compare_section_history(progress, json.loads(prior.stdout))
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        return [f"cannot check section history at the approval baseline: {exc}"]


def validate() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for required in REQUIRED_FILES:
        if not (ROOT / required).is_file():
            errors.append(f"missing required file: {required}")
    for skill in REQUIRED_SKILLS:
        path = ROOT / ".agents" / "skills" / skill / "SKILL.md"
        if not path.is_file():
            errors.append(f"missing required skill: {skill}")

    try:
        progress = load_progress()
        curriculum = load_curriculum()
        routing = json.loads((ROOT / "REVIEW_ROUTING.yaml").read_text(encoding="utf-8"))
        titles = {
            lesson["id"]: lesson["title"]
            for part in curriculum["parts"]
            for chapter in part["chapters"]
            for lesson in chapter["lessons"]
        }
        section_set = titles.keys()
    except Exception as exc:  # validation must report malformed state cleanly
        return [f"Unreadable progress or curriculum: {exc}"], warnings
    if revision := os.environ.get("BOOK_APPROVAL_BASE"):
        errors.extend(validate_history_baseline(progress, revision))
    errors.extend(ledger_errors(ROOT, progress, curriculum, (ROOT / "CURRICULUM.yaml").read_text(encoding="utf-8"), routing))

    workflow = progress.get("workflow", {})
    allowed = set(workflow.get("allowed_statuses", []))
    in_flight = set(workflow.get("in_flight_statuses", []))
    default_status = workflow.get("default_section_status")
    if default_status not in allowed:
        errors.append("default_section_status is not allowed")

    overrides = progress.get("section_overrides", {})
    if not isinstance(overrides, dict):
        errors.append("section_overrides must be an object keyed by section ID")
        overrides = {}

    active = progress.get("active_section")
    if active is not None and active not in section_set:
        errors.append(f"active_section is not in curriculum: {active}")
    project = progress.get("project", {})
    design_phase = project.get("phase") in {
        "phase-0", "phase-02", "phase-03", "phase-04", "phase-05", "phase-06", "phase-07"
    }
    awaiting_approval = project.get("phase_status") == "awaiting_human_approval"
    if (design_phase or awaiting_approval) and (active is not None or overrides):
        errors.append("curriculum design and author approval gates prohibit lesson activation")

    active_by_status: list[str] = []
    for section_id, record in overrides.items():
        if section_id not in section_set:
            errors.append(f"progress override references unknown section: {section_id}")
            continue
        if not isinstance(record, dict):
            errors.append(f"override for {section_id} must be an object")
            continue
        status = record.get("status", default_status)
        if status not in allowed:
            errors.append(f"invalid status for {section_id}: {status}")
            continue
        if status in in_flight:
            active_by_status.append(section_id)

        author = record.get("author_id")
        reviewer = record.get("reviewer_id")
        if status in LATE_STATES and not author:
            errors.append(f"{section_id} in {status} requires author_id")
        if status in REVIEWED_STATES:
            if not reviewer:
                errors.append(f"{section_id} in {status} requires reviewer_id")
            elif reviewer == author:
                errors.append(f"{section_id} reviewer_id must differ from author_id")
            gates = record.get("gates", {})
            missing_gates = sorted(gate for gate in GATES if gates.get(gate) is not True)
            if missing_gates:
                errors.append(f"{section_id} has incomplete approval gates: {', '.join(missing_gates)}")

        for field in ("plan", "research_packet", "manuscript"):
            value = record.get(field)
            if value and not (ROOT / value).is_file():
                errors.append(f"{section_id} {field} path does not exist: {value}")

    if len(active_by_status) > 1:
        errors.append(f"more than one in-flight section: {', '.join(active_by_status)}")
    if active is None and active_by_status:
        errors.append("an in-flight section exists while active_section is null")
    if active is not None:
        if active not in active_by_status:
            errors.append("active_section must have an in-flight status")
        if active_by_status and active_by_status != [active]:
            errors.append("active_section does not match the sole in-flight section")

    history = progress.get("history", [])
    state_history: dict[str, list[str]] = defaultdict(list)
    current_history_state: dict[str, str] = {}
    approval_events: dict[str, dict] = {}
    in_flight_history: set[str] = set()
    for event in history:
        if not isinstance(event, dict) or "section_id" not in event:
            continue
        section_id = event.get("section_id")
        if design_phase or awaiting_approval:
            errors.append("lesson transition recorded before author approval and manuscript phase")
        if section_id not in section_set:
            errors.append(f"history references unknown section: {section_id}")
            continue
        from_status = event.get("from_status")
        to_status = event.get("to_status")
        expected_from = current_history_state.get(section_id, default_status)
        if from_status != expected_from:
            errors.append(
                f"history for {section_id} expected from_status {expected_from}, got {from_status}"
            )
        if to_status not in TRANSITIONS.get(from_status, set()):
            errors.append(f"invalid transition for {section_id}: {from_status} -> {to_status}")
        if not event.get("date") or not event.get("actor") or not event.get("note"):
            errors.append(f"state transition for {section_id} requires date, actor, and note")
        current_history_state[section_id] = to_status
        state_history[section_id].append(to_status)
        if to_status == "approved":
            approval_events[section_id] = event
        if to_status in in_flight:
            in_flight_history.add(section_id)
        else:
            in_flight_history.discard(section_id)
        if len(in_flight_history) > 1:
            errors.append(f"overlapping lesson authorizations in history: {sorted(in_flight_history)}")

    for section_id, status in current_history_state.items():
        if section_id not in overrides:
            errors.append(f"{section_id} has transition history but no progress override ({status})")

    for section_id, record in overrides.items():
        if not isinstance(record, dict):
            continue
        status = section_status(progress, section_id)
        if status != default_status and current_history_state.get(section_id) != status:
            errors.append(f"{section_id} override status {status} does not match final history state")
        if status in REVIEWED_STATES:
            traversed = current_cycle(state_history.get(section_id, []))
            if any(state not in traversed for state in ("drafting", "in_review", "revising")):
                errors.append(f"{section_id} must pass through drafting, independent review and revision in its current cycle")

    manuscript_dir = ROOT / "manuscript"
    if design_phase or awaiting_approval:
        for path in manuscript_dir.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".qmd", ".md", ".ipynb", ".rmd"}:
                errors.append(f"manuscript artifact before authorization: {path.relative_to(ROOT)}")

    chapter_dir = manuscript_dir / "chapters"
    manuscript_by_id = {}
    for manuscript in sorted(manuscript_dir.rglob("*.qmd")):
        source = manuscript.read_text(encoding="utf-8")
        metadata, prose, _ = parts(source)
        location = relative(manuscript)
        section_id = metadata.get("lesson-id")
        if manuscript.parent != chapter_dir:
            if section_id:
                errors.append(f"lesson source must be directly under manuscript/chapters: {location}")
            continue
        if not section_id:
            errors.append(f"{manuscript.relative_to(ROOT)} lacks lesson-id frontmatter")
            continue
        if section_id not in section_set:
            errors.append(f"{manuscript.relative_to(ROOT)} has unknown section ID {section_id}")
            continue
        if section_id in manuscript_by_id:
            errors.append(f"duplicate manuscript lesson ID {section_id}: {location} and {manuscript_by_id[section_id]}")
        manuscript_by_id[section_id] = location
        errors.extend(f"{location}: {error}" for error in lesson_errors(source, section_id, titles[section_id]))
        status = section_status(progress, section_id)
        cycle = state_history.get(section_id, [])
        approvals = [index for index, value in enumerate(cycle) if value == "authorized"]
        draft_started = bool(approvals and "drafting" in cycle[approvals[-1]:])
        retained = section_id == active and section_id in approval_events and not draft_started
        if retained:
            errors.extend(f"{location}: {error}" for error in validate_approved(source, location, approval_events[section_id]))
        elif section_id == active and status in EVIDENCE_STATES and draft_started:
            if manuscript_digest(source) != overrides[section_id].get("suspended_manuscript"):
                errors.append(f"{location}: suspended draft must retain its pre-research fingerprint")
        elif status not in MANUSCRIPT_STATES or (status == "blocked" and not draft_started):
            errors.append(f"manuscript file for {section_id} is premature in state {status}")
        if status not in {"approved", "batch_review"} and section_id != active:
            errors.append(f"unauthorized manuscript file for non-active section {section_id}")
        slug_prefixes = {section_id.lower(), section_id.lower().replace(".", "-")}
        if not any(manuscript.stem.startswith(prefix) for prefix in slug_prefixes):
            errors.append(f"manuscript filename must begin with {section_id.lower()} or hyphenated form")
        if status == "approved":
            errors.extend(f"{location}: {error}" for error in validate_approved(source, location, approval_events.get(section_id, {})))
            if re.search(r"\b(TODO|TBD|FIXME|LOREM IPSUM)\b", prose, re.I):
                errors.append(f"approved section {section_id} contains a placeholder marker")
        if status == "batch_review" and location != overrides[section_id].get("manuscript"):
            errors.append(f"{location}: parked batch manuscript must retain its reviewed source path")

    for section_id, record in overrides.items():
        if isinstance(record, dict) and section_status(progress, section_id) == "approved" and section_id not in manuscript_by_id:
            errors.append(f"approved section {section_id} lacks a manuscript file")

    # Calibration is a separate project, with its own references and chapter order.
    config_path = ROOT / "_quarto.yml"
    book_config = config_path.read_text(encoding="utf-8").replace("\\", "/") if config_path.is_file() else ""
    errors.extend(public_render_errors(book_config, [relative(source) for source in chapter_dir.glob("*.qmd")]))
    if CALIBRATION.as_posix() in book_config or re.search(r"(?m)^\s*-\s+.*sample-[\w-]+\.qmd", book_config):
        errors.append("the published book must exclude editorial calibration")
    calibration_ids = []
    for path in scopes()[1]:
        if not path.name.startswith("sample-"):
            continue
        metadata, prose, _ = parts(path.read_text(encoding="utf-8"))
        identifier = metadata.get("calibration-id", "")
        if not re.fullmatch(r"cal-[a-z0-9]+(?:-[a-z0-9]+)*", identifier) or not metadata.get("title"):
            errors.append(f"{relative(path)} requires a stable cal- identifier and title")
        calibration_ids.append(identifier)
        if "lesson-id" in metadata or not re.search(r"\bcalibration\b", prose, re.I):
            errors.append(f"{relative(path)} must identify itself as calibration outside lesson authorization")
        if metadata.get("data-basis") != "illustrative":
            errors.append(f"{relative(path)} must declare data-basis: illustrative")
    if len(calibration_ids) != len(set(calibration_ids)):
        errors.append("duplicate calibration identifier")

    return errors, warnings


def main() -> int:
    errors, warnings = validate()
    return print_result("manuscript", errors, warnings)


if __name__ == "__main__":
    sys.exit(main())

