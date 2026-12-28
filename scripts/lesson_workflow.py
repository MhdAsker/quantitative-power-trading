"""Read-only production preflight and reusable in-memory lesson transition guards."""

from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import date as calendar_date
from hashlib import sha256
import json
from pathlib import Path
import re

from validation_common import ROOT, load_curriculum, load_progress, print_result, section_status


TRANSITIONS = {
    "planned": {"authorized", "retired"},
    "authorized": {"researching", "blocked"},
    "researching": {"research_review", "blocked"},
    "research_review": {"researching", "ready_to_draft", "blocked"},
    "ready_to_draft": {"drafting", "blocked"},
    "drafting": {"in_review", "blocked"},
    "in_review": {"revising", "blocked"},
    "revising": {"in_review", "researching", "ready_for_approval", "blocked"},
    "ready_for_approval": {"approved", "revising", "blocked", "batch_review"},
    "batch_review": {"approved"},
    "approved": {"authorized"},
    "blocked": {"researching", "research_review", "ready_to_draft", "drafting", "in_review",
                "revising", "ready_for_approval", "retired"},
    "retired": set(),
}
TERMINAL = {"approved", "retired"}
REVIEWED_STATES = {"ready_for_approval", "batch_review", "approved"}
DRAFT_BASIS_STATES = {"ready_to_draft", "drafting", "in_review", "revising", *REVIEWED_STATES}
EVIDENCE_STATES = {"researching", "research_review", "ready_to_draft"}
GATES = {"plan", "research", "market", "quantitative", "continuity", "citations", "independent", "technical", "editorial"}


def fingerprint(source: str) -> str:
    """Hash UTF-8 text with a portable line-ending convention."""
    return sha256(source.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")).hexdigest()


def inventory(curriculum: dict) -> dict[str, dict]:
    return {
        lesson["id"]: lesson
        for part in curriculum["parts"] for chapter in part["chapters"] for lesson in chapter["lessons"]
    }


def next_lesson(progress: dict, lessons: dict[str, dict]) -> str | None:
    batch = batch_scope(progress, lessons)
    state = lambda key: section_status(progress, key)
    return next((key for key in lessons if is_next(key, lessons, batch, state)), None)


def is_next(key, lessons, batch, status) -> bool:
    """Skip reviewed but unapproved predecessors only within their authorized batch."""
    for predecessor in lessons:
        if predecessor == key:
            return status(key) not in TERMINAL | {"batch_review"}
        state = status(predecessor)
        if state not in TERMINAL and not (state == "batch_review" and key in batch and predecessor in batch):
            return False
    return False


def text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def dated(value) -> bool:
    try:
        return isinstance(value, str) and calendar_date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def batch_scope(progress: dict, lessons: dict[str, dict]) -> tuple[str, ...]:
    """Return the consecutive scope of an explicit author decision."""
    project = progress["project"]
    record = project.get("batch_authorization")
    if record is None:
        return ()
    if not isinstance(record, dict):
        raise ValueError("batch authorization must be a record")
    ids = record.get("lesson_ids")
    order = list(lessons)
    if not isinstance(ids, list) or len(ids) < 2 or not isinstance(ids[0], str) or ids[0] not in lessons:
        raise ValueError("batch authorization needs ordered consecutive lesson IDs")
    start = order.index(ids[0])
    if ids != order[start:start + len(ids)]:
        raise ValueError("batch authorization needs ordered consecutive lesson IDs")
    if (not text(record.get("author_id")) or record["author_id"] != project.get("curriculum_approved_by")
            or not text(record.get("decision_ref")) or not dated(record.get("date"))
            or record["decision_ref"] in {
                (project.get("curriculum_approval") or {}).get("decision_ref"),
                (project.get("production_authorization") or {}).get("decision_ref"),
            }):
        raise ValueError("batch authorization requires a distinct explicit author decision")
    return tuple(ids)


def batch_decision_errors(progress, key, decision, batch) -> list[str]:
    if key not in batch:
        return []
    scope = progress["project"]["batch_authorization"]
    if (decision or {}).get("decision_ref") != f"{scope['decision_ref']}-{key}" or (
        decision or {}
    ).get("date") != scope["date"]:
        return [f"{key}: lesson authorization must identify its batch decision"]
    return []


def usable_prerequisites(lessons, key, batch, status) -> set[str]:
    precedes = batch[:batch.index(key)] if key in batch else ()
    return {name for name in lessons if status(name) == "approved"} | {
        name for name in precedes if status(name) == "batch_review"
    }


def curriculum_errors(progress: dict, curriculum: dict, source: str) -> list[str]:
    project = progress["project"]
    if project.get("curriculum_status") not in {"approved", "frozen"}:
        return ["explicit curriculum approval is missing"]
    approval = project.get("curriculum_approval") or {}
    if (not text(project.get("curriculum_approved_by"))
            or approval.get("author_id") != project["curriculum_approved_by"]
            or not text(approval.get("decision_ref")) or not dated(approval.get("date"))
            or approval.get("version") != curriculum["curriculum_version"]
            or project.get("curriculum_version") != curriculum["curriculum_version"]
            or approval.get("curriculum_sha256") != fingerprint(source)):
        return ["curriculum approval must identify the author, decision, date, exact version and current fingerprint"]
    return []


def decision_errors(progress: dict, section_id: str, decision, kind: str, digest=None) -> list[str]:
    decision = decision or {}
    project = progress["project"]
    if (decision.get("kind") != kind or decision.get("lesson_id") != section_id
            or not text(decision.get("author_id"))
            or decision["author_id"] != project.get("curriculum_approved_by")
            or not text(decision.get("decision_ref")) or not dated(decision.get("date"))
            or decision["decision_ref"] == (project.get("curriculum_approval") or {}).get("decision_ref")
            or (kind == "lesson_approval" and (not text(digest) or decision.get("manuscript_sha256") != digest))):
        return [f"{section_id}: a separate explicit author decision for {kind} is required"]
    return []


def production_phase(progress: dict) -> bool:
    project = progress["project"]
    phase = re.fullmatch(r"phase-(\d{2})", project.get("phase", ""))
    signoff = project.get("production_authorization") or {}
    return bool(phase and int(phase[1]) >= 8 and project.get("phase_status") != "awaiting_human_approval"
                and text(signoff.get("author_id")) and signoff["author_id"] == project.get("curriculum_approved_by")
                and dated(signoff.get("date")) and text(signoff.get("decision_ref"))
                and signoff["decision_ref"] != (project.get("curriculum_approval") or {}).get("decision_ref"))


def prerequisites_errors(lesson: dict, approved: set[str]) -> list[str]:
    missing = [key for key in lesson["prerequisites"] if key not in approved]
    return [f"unapproved prerequisites: {', '.join(missing)}"] if missing else []


def recovery_allowed(blocked_from, target: str) -> bool:
    return target in {blocked_from, "researching", "retired"}


def current_cycle(states: list[str]) -> list[str]:
    return states[len(states) - 1 - states[::-1].index("authorized"):] if "authorized" in states else []


def authorization_errors(progress: dict, curriculum: dict, source: str, requested_id: str | None) -> list[str]:
    errors = curriculum_errors(progress, curriculum, source)
    if not production_phase(progress):
        errors.append("Phase 08 manuscript production has no recorded authorization")
    active = progress.get("active_section")
    lessons = inventory(curriculum)
    try:
        batch = batch_scope(progress, lessons)
    except ValueError as exc:
        return errors + [str(exc)]
    if active not in lessons:
        return errors + ["no authorized active lesson"]
    if requested_id is not None and requested_id != active:
        errors.append(f"requested lesson {requested_id} differs from active lesson {active}")
    events = [event for event in progress["history"] if event.get("section_id") == active]
    state = section_status(progress, active)
    if state in {"planned", "batch_review", *TERMINAL} or not events or events[-1].get("to_status") != state:
        errors.append(f"active lesson {active} has no matching in-flight history")
    authorization = next((event for event in reversed(events) if event.get("to_status") == "authorized"), {})
    status = lambda key: section_status(progress, key)
    if authorization.get("from_status") != "approved" and not is_next(active, lessons, batch, status):
        errors.append(f"active lesson {active} is out of canonical order")
    provisional_scope = batch if authorization.get("from_status") == "planned" else ()
    errors.extend(prerequisites_errors(lessons[active], usable_prerequisites(lessons, active, provisional_scope, status)))
    errors.extend(decision_errors(progress, active, authorization.get("author_decision"), "lesson_authorization"))
    if authorization.get("from_status") == "planned":
        errors.extend(batch_decision_errors(progress, active, authorization.get("author_decision"), batch))
    return errors


def review_routes(lesson: dict, tags, routing: dict) -> set[str]:
    roles = set(routing["always"])
    for label in lesson.get("reviews", []):
        roles.update(routing["curriculum_reviews"][label])
    for tag in tags:
        roles.update(routing["conditional"][tag])
    if not roles <= routing["roles"].keys():
        raise ValueError("review routing references an unknown role")
    return roles


def _artifact(root: Path, relative, directory: str) -> Path:
    if not text(relative):
        raise ValueError(f"missing artifact path in {directory}")
    path = (root / relative).resolve()
    if (not path.is_relative_to(root / directory) or not path.is_file()
            or not path.read_text(encoding="utf-8").strip()):
        raise ValueError(f"missing or out-of-scope artifact: {relative}")
    return path


def draft_basis_errors(root: Path, record: dict, key: str) -> list[str]:
    folder = f"editorial/sections/{key}"
    try:
        basis = record.get("draft_basis") or {}
        if basis.get("blocking_gaps"):
            raise ValueError("the approved draft basis still has a blocking research gap")
        for field in ("plan", "research_packet"):
            artifact = _artifact(root, record.get(field), folder)
            if fingerprint(artifact.read_text(encoding="utf-8")) != basis.get(field + "_sha256"):
                raise ValueError(f"{field} differs from its approved draft basis")
        for role in ("plan_approved_by", "researcher_id", "research_reviewed_by"):
            if not text(basis.get(role)):
                raise ValueError(f"draft basis lacks {role}")
        if basis["researcher_id"] == basis["research_reviewed_by"]:
            raise ValueError("research evidence requires an independent review")
    except (OSError, ValueError, UnicodeError) as exc:
        return [f"{key}: {exc}"]
    return []


def readiness_errors(root: Path, record: dict, lesson: dict, routing: dict) -> list[str]:
    key = lesson["id"]
    folder = f"editorial/sections/{key}"
    errors = draft_basis_errors(root, record, key)
    try:
        revision = record.get("reviewed_revision") or {}
        author = record.get("author_id")
        if not text(author):
            raise ValueError("the reviewed revision has no writer identity")
        manuscript = _artifact(root, record.get("manuscript"), "manuscript/chapters")
        digest = fingerprint(manuscript.read_text(encoding="utf-8"))
        if digest != revision.get("manuscript_sha256"):
            raise ValueError("manuscript differs from its reviewed revision")
        for field in ("plan", "research_packet"):
            if revision.get(field + "_sha256") != (record.get("draft_basis") or {}).get(field + "_sha256"):
                raise ValueError(f"reviewed {field} differs from its approved draft basis")
        _artifact(root, revision.get("readiness"), folder)
        finding_packet = json.loads(_artifact(root, revision.get("findings"), folder).read_text(encoding="utf-8"))
        if finding_packet["lesson_id"] != key:
            raise ValueError("findings belong to a different lesson")
        seen = set()
        for finding in finding_packet["findings"]:
            if finding["id"] in seen or finding["severity"] not in {"blocker", "major", "minor", "suggestion"}:
                raise ValueError("duplicate finding ID or invalid finding severity")
            seen.add(finding["id"])
            if finding["severity"] in {"blocker", "major"} and (
                finding.get("status") != "resolved" or not text(finding.get("rechecked_by"))
                or finding["rechecked_by"] == author or not text(finding.get("recheck_evidence"))
            ):
                raise ValueError(f"open or unconfirmed material finding {finding['id']}")
        required = review_routes(lesson, revision["routing_tags"], routing)
        covered = set()
        for review in revision["reviews"]:
            role = review["role"]
            if role in covered or role not in routing["roles"]:
                raise ValueError(f"duplicate or unknown review role {role}")
            if (not text(review.get("reviewer_id")) or review["reviewer_id"] == author
                    or review.get("verdict") != "pass" or review.get("manuscript_sha256") != digest):
                raise ValueError(f"{role} requires a passing independent review tied to the current revision")
            _artifact(root, review.get("artifact"), folder)
            covered.add(role)
        if required - covered:
            raise ValueError(f"missing applicable reviews: {', '.join(sorted(required - covered))}")
        if any((record.get("gates") or {}).get(gate) is not True for gate in GATES):
            raise ValueError("the approval gates are incomplete")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f"{key}: {exc}")
    return errors


def ledger_errors(root: Path, progress: dict, curriculum: dict, source: str, routing: dict) -> list[str]:
    """Recheck consent, historical ordering and applicable evidence without changing state."""
    project = progress["project"]
    errors = curriculum_errors(progress, curriculum, source) if project.get("curriculum_status") in {"approved", "frozen"} else []
    if re.fullmatch(r"phase-(?:0[89]|[1-9]\d)", project.get("phase", "")) and not production_phase(progress):
        errors.append("Phase 08 manuscript production has no recorded authorization")
    lessons = inventory(curriculum)
    try:
        batch = batch_scope(progress, lessons)
    except ValueError as exc:
        return errors + [str(exc)]
    if progress.get("active_section") is not None:
        errors.extend(authorization_errors(progress, curriculum, source, None))
    recorded: dict[str, str] = {}
    blocked_from: dict[str, str] = {}
    decision_refs = set()
    batch_authorized = set()
    for event in progress["history"]:
        key, status = event.get("section_id"), event.get("to_status")
        if key not in lessons:
            continue
        if status == "batch_review" and key not in batch_authorized:
            errors.append(f"{key}: batch review requires an explicit authorization for this lesson")
        if status == "authorized" and event.get("from_status") == "planned":
            if not is_next(key, lessons, batch, recorded.get):
                errors.append(f"{key}: authorization was out of canonical order")
            decision_issues = batch_decision_errors(progress, key, event.get("author_decision"), batch)
            errors.extend(decision_issues)
            if key in batch and not decision_issues:
                batch_authorized.add(key)
            available = usable_prerequisites(lessons, key, batch, recorded.get)
            errors.extend(f"{key}: {message}" for message in prerequisites_errors(lessons[key], available))
        if (status == "authorized" and event.get("from_status") == "approved") or status == "approved":
            approved = {name for name, state in recorded.items() if state == "approved"}
            errors.extend(f"{key}: {message}" for message in prerequisites_errors(lessons[key], approved))
        if (status == "authorized" and event.get("from_status") == "approved"
                and "batch_review" in recorded.values()):
            errors.append(f"{key}: approved prerequisites cannot be reopened while the batch is in author review")
        if status == "approved":
            batch_authorized.discard(key)
        if status in {"authorized", "approved"}:
            decision = event.get("author_decision") or {}
            kind = "lesson_authorization" if status == "authorized" else "lesson_approval"
            errors.extend(decision_errors(progress, key, decision, kind, event.get("manuscript_sha256")))
            ref = decision.get("decision_ref")
            if text(ref):
                if ref in decision_refs:
                    errors.append(f"{key}: author decision was already used for a lesson transition")
                decision_refs.add(ref)
        if recorded.get(key) == "blocked" and not recovery_allowed(blocked_from.get(key), status):
            errors.append(f"{key}: blocked recovery cannot skip to {status}")
        if status == "blocked":
            blocked_from[key] = event.get("from_status")
        recorded[key] = status
    for key, record in progress.get("section_overrides", {}).items():
        if key not in lessons or not isinstance(record, dict):
            continue
        status = record.get("status")
        folder = f"editorial/sections/{key}"
        if status in EVIDENCE_STATES and record.get("suspended_manuscript"):
            try:
                manuscript = _artifact(root, record.get("manuscript"), "manuscript/chapters")
                if fingerprint(manuscript.read_text(encoding="utf-8")) != record["suspended_manuscript"]:
                    errors.append(f"{key}: the draft changed while suspended for research")
            except (OSError, ValueError) as exc:
                errors.append(f"{key}: {exc}")
        if status in DRAFT_BASIS_STATES or status == "blocked":
            try:
                _artifact(root, record.get("continuation"), folder)
            except (OSError, ValueError) as exc:
                errors.append(f"{key}: {exc}")
        if status in REVIEWED_STATES:
            errors.extend(readiness_errors(root, record, lessons[key], routing))
            if status == "batch_review" and key not in batch:
                errors.append(f"{key}: batch review requires an explicit authorization for this lesson")
        elif status in DRAFT_BASIS_STATES:
            errors.extend(draft_basis_errors(root, record, key))
        if status == "approved":
            try:
                _artifact(root, record.get("handoff"), folder)
            except (OSError, ValueError) as exc:
                errors.append(f"{key}: {exc}")
    return list(dict.fromkeys(errors))


def transition(progress, curriculum, source, section_id, to_status, *, actor, date, note,
               author_decision=None, update=None, root: Path | None = None, routing: dict | None = None):
    """Build a candidate ledger snapshot. This helper never writes a file or approves autonomously."""
    lessons = inventory(curriculum)
    errors = curriculum_errors(progress, curriculum, source)
    if not production_phase(progress):
        errors.append("Phase 08 manuscript production has no recorded authorization")
    if section_id not in lessons or not text(actor) or not dated(date) or not text(note):
        errors.append("transition needs a known lesson, actor, date and note")
    if errors:
        raise ValueError("; ".join(errors))
    batch = batch_scope(progress, lessons)
    prior = section_status(progress, section_id)
    active = progress.get("active_section")
    status = lambda key: section_status(progress, key)
    if to_status not in TRANSITIONS[prior]:
        raise ValueError(f"invalid transition: {prior} -> {to_status}")
    if to_status == "batch_review":
        authorization = next((event for event in reversed(progress["history"])
                              if event.get("section_id") == section_id and event.get("to_status") == "authorized"), {})
        if (section_id not in batch or authorization.get("from_status") != "planned"
                or batch_decision_errors(progress, section_id, authorization.get("author_decision"), batch)):
            raise ValueError("batch review requires an explicit authorization for this lesson")
        if update:
            raise ValueError("batch review keeps the reviewed record intact")
    if prior == "blocked":
        last_block = next((event for event in reversed(progress["history"])
                           if event.get("section_id") == section_id and event.get("to_status") == "blocked"), {})
        if not recovery_allowed(last_block.get("from_status"), to_status):
            raise ValueError("blocked recovery must resume its prior stage or return to research")
    if prior in {"planned", "approved", "batch_review"}:
        if active is not None:
            raise ValueError("another lesson remains active")
        if prior == "planned" and not is_next(section_id, lessons, batch, status):
            raise ValueError("later lesson is out of canonical order")
        if prior == "approved" and any(status(key) == "batch_review" for key in batch):
            raise ValueError("approved prerequisites cannot be reopened while the batch is in author review")
        if prior == "batch_review" and section_id not in batch:
            raise ValueError("batch review requires an explicit authorization for this lesson")
    elif active != section_id:
        raise ValueError("transition targets a non-active lesson")
    else:
        errors.extend(authorization_errors(progress, curriculum, source, section_id))
    if to_status in REVIEWED_STATES:
        cycle = current_cycle([event["to_status"] for event in progress["history"]
                               if event.get("section_id") == section_id])
        if any(state not in cycle for state in ("drafting", "in_review", "revising")):
            errors.append("the current authorization cycle needs drafting, independent review and revision")
    if to_status == "authorized" and prior == "planned":
        available = usable_prerequisites(lessons, section_id, batch, status)
        errors.extend(prerequisites_errors(lessons[section_id], available))
        errors.extend(batch_decision_errors(progress, section_id, author_decision, batch))
        for key in available.intersection(batch):
            if status(key) == "batch_review":
                if root is None or routing is None:
                    errors.append("artifact workspace and review routing are required to use reviewed batch predecessors")
                    break
                errors.extend(readiness_errors(root, progress["section_overrides"][key], lessons[key], routing))
    if (to_status == "authorized" and prior == "approved") or to_status == "approved":
        approved = {key for key in lessons if section_status(progress, key) == "approved"}
        errors.extend(prerequisites_errors(lessons[section_id], approved))
    if to_status == "authorized":
        errors.extend(decision_errors(progress, section_id, author_decision, "lesson_authorization"))
    if to_status in {"authorized", "approved"} and author_decision and any(
        (previous.get("author_decision") or {}).get("decision_ref") == author_decision.get("decision_ref")
        for previous in progress["history"] if previous.get("author_decision")
    ):
        errors.append("author decision was already used")
    new = deepcopy(progress)
    record = new["section_overrides"].setdefault(section_id, {})
    if to_status == "authorized":
        record.clear()
    record.update(deepcopy(update or {}))
    record["status"] = to_status
    suspended = (progress["section_overrides"].get(section_id) or {}).get("suspended_manuscript")
    if to_status == "researching" and prior in {"revising", "blocked"} and record.get("manuscript"):
        try:
            if root is None:
                raise ValueError("an artifact workspace is required to suspend a draft for research")
            manuscript = _artifact(root, record["manuscript"], "manuscript/chapters")
            record["suspended_manuscript"] = suspended or fingerprint(manuscript.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
    if to_status == "drafting" and suspended:
        errors.extend(ledger_errors(root, progress, curriculum, source, routing) if root is not None else
                      ["an artifact workspace is required to resume a suspended draft"])
        record.pop("suspended_manuscript", None)
    event = {"section_id": section_id, "from_status": prior, "to_status": to_status,
             "actor": actor, "date": date, "note": note}
    if to_status == "approved":
        digest = (record.get("reviewed_revision") or {}).get("manuscript_sha256")
        errors.extend(decision_errors(progress, section_id, author_decision, "lesson_approval", digest))
        if update and set(update) - {"handoff"}:
            errors.append("lesson approval may add its handoff. Revising the reviewed delivery requires a separate transition")
        event.update(manuscript=record.get("manuscript"), manuscript_sha256=digest)
    if to_status in DRAFT_BASIS_STATES or to_status == "blocked":
        if root is None:
            errors.append("an artifact workspace is required for this transition")
        else:
            folder = f"editorial/sections/{section_id}"
            try:
                _artifact(root, record.get("continuation"), folder)
                if to_status == "approved":
                    _artifact(root, record.get("handoff"), folder)
            except (OSError, ValueError) as exc:
                errors.append(str(exc))
            if to_status in REVIEWED_STATES:
                if routing is None:
                    errors.append("review routing is required for this transition")
                else:
                    errors.extend(readiness_errors(root, record, lessons[section_id], routing))
            elif to_status in DRAFT_BASIS_STATES:
                errors.extend(draft_basis_errors(root, record, section_id))
    if errors:
        raise ValueError("; ".join(errors))
    if to_status in {"authorized", "approved"}:
        event["author_decision"] = deepcopy(author_decision)
    new["history"].append(event)
    new["active_section"] = None if to_status in TERMINAL | {"batch_review"} else section_id
    return new


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lesson", help="check the requested lesson against the active authorization")
    parser.add_argument("--inspect", action="store_true", help="report current state even when authorization is pending")
    args = parser.parse_args()
    progress, curriculum = load_progress(), load_curriculum()
    source = (ROOT / "CURRICULUM.yaml").read_text(encoding="utf-8")
    try:
        suggested = next_lesson(progress, inventory(curriculum))
    except ValueError:
        suggested = None
    active = progress["active_section"]
    print(f"Active lesson: {active or 'none'}")
    print(f"Next curriculum candidate: {suggested or 'none'}")
    parked = [key for key, record in progress["section_overrides"].items() if record.get("status") == "batch_review"]
    if parked:
        print(f"Batch lessons awaiting individual author approval: {', '.join(parked)}")
    errors = authorization_errors(progress, curriculum, source, args.lesson)
    if active and section_status(progress, active) in {"ready_for_approval", "blocked"}:
        errors.append("active lesson requires an author decision or an explicit continuation. Stop this execution.")
    if args.inspect:
        for message in errors:
            print(f"Pending: {message}")
        return 0
    return print_result("lesson production preflight", errors)


if __name__ == "__main__":
    raise SystemExit(main())
