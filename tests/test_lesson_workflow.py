"""Exercise production guards without authorizing or writing a canonical lesson."""

from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import lesson_workflow as workflow
from render_lesson_preview import build_preview


FIRST, SECOND = "P99.C01.L01", "P99.C01.L02"
DATE = "2026-12-11"
MANUSCRIPT = "manuscript/chapters/p99-c01-l01-control.qmd"


@pytest.fixture
def case(tmp_path):
    curriculum = {"curriculum_version": "fixture",
                  "parts": [{"title": "Fixture part", "chapters": [
                      {"id": "P99.C01", "title": "Fixture chapter", "lessons": [
                          {"id": FIRST, "prerequisites": []},
                          {"id": SECOND, "prerequisites": [FIRST]},
                      ]},
                  ]}]}
    source = json.dumps(curriculum)
    progress = {"project": {
        "phase": "phase-08", "phase_status": "fixture", "curriculum_status": "approved",
        "curriculum_version": "fixture", "curriculum_approved_by": "fixture-author",
        "curriculum_approval": {"author_id": "fixture-author", "decision_ref": "curriculum-fixture",
                                "date": DATE, "version": "fixture", "curriculum_sha256": workflow.fingerprint(source)},
        "production_authorization": {"author_id": "fixture-author", "date": DATE,
                                     "decision_ref": "lesson_authorization-P99.C01.L01"},
    }, "workflow": {"default_section_status": "planned"},
        "active_section": None, "section_overrides": {}, "history": []}
    routing = json.loads((workflow.ROOT / "REVIEW_ROUTING.yaml").read_text(encoding="utf-8"))
    return progress, curriculum, source, tmp_path, routing


def decision(key=FIRST, kind="lesson_authorization", **fields):
    return {"author_id": "fixture-author", "lesson_id": key, "kind": kind, "date": DATE,
            "decision_ref": f"{kind}-{key}", **fields}


def advance(case, state, *, key=FIRST, **fields):
    progress, curriculum, source, root, routing = case
    result = workflow.transition(progress, curriculum, source, key, state, actor="fixture-editor",
                                 date=DATE, note="Isolated guard control.", root=root, routing=routing, **fields)
    return result, curriculum, source, root, routing


def put(root, relative, contents):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(contents, encoding="utf-8")
    return path


def put_editorial(root, name, contents, key=FIRST):
    path = f"editorial/sections/{key}/{name}"
    put(root, path, contents)
    return path


def research_review(case):
    authorized = advance(case, "authorized", author_decision=decision())
    return advance(advance(authorized, "researching"), "research_review")


def basis(root, key=FIRST):
    return {
        "continuation": put_editorial(root, "continuation.md", "Resume after source review.", key),
        "plan": put_editorial(root, "plan.yaml", "plan: control", key),
        "research_packet": put_editorial(root, "research-packet.md", "Independent-source control.", key),
        "draft_basis": {"plan_sha256": workflow.fingerprint("plan: control"),
                        "research_packet_sha256": workflow.fingerprint("Independent-source control."),
                        "plan_approved_by": "fixture-editor", "researcher_id": "fixture-writer",
                        "research_reviewed_by": "fixture-reviewer"},
    }


@pytest.fixture
def revising(case):
    root = case[3]
    ready = advance(research_review(case), "ready_to_draft", update=basis(root))
    put(root, MANUSCRIPT, f"---\nlesson-id: {FIRST}\n---\n\n## Control {{#sec-p99-c01-l01}}\n")
    drafting = advance(ready, "drafting", update={"manuscript": MANUSCRIPT, "author_id": "fixture-writer"})
    return advance(advance(drafting, "in_review"), "revising")


def review_update(case, finding_status="resolved", key=FIRST):
    progress, curriculum, _, root, routing = case
    record = progress["section_overrides"][key]
    tags = ["mathematics", "executable_code"]
    roles = workflow.review_routes(workflow.inventory(curriculum)[key], tags, routing)
    digest = workflow.fingerprint((root / record["manuscript"]).read_text(encoding="utf-8"))
    recheck = put_editorial(root, "review.md", "Independently checked control.", key)
    findings = put_editorial(root, "findings.yaml", json.dumps({
        "lesson_id": key, "findings": [{"id": "F01", "severity": "major", "status": finding_status,
                                        "rechecked_by": "fixture-reviewer", "recheck_evidence": recheck}],
    }), key)
    return {"gates": dict.fromkeys(workflow.GATES, True), "reviewer_id": "fixture-reviewer",
            "reviewed_revision": {
                **record["draft_basis"], "manuscript_sha256": digest, "routing_tags": tags,
                "findings": findings, "readiness": put_editorial(root, "readiness.md", "Control package.", key),
                "reviews": [{"role": role, "verdict": "pass", "reviewer_id": "fixture-reviewer",
                             "manuscript_sha256": digest, "artifact": recheck} for role in sorted(roles)],
            }}


@pytest.mark.parametrize(("field", "value", "message"), [
    ("curriculum_status", "candidate", "curriculum approval is missing"),
    ("phase", "phase-07", "Phase 08"),
])
def test_missing_project_approval(case, field, value, message):
    case[0]["project"][field] = value
    with pytest.raises(ValueError, match=message):
        advance(case, "authorized", author_decision=decision())


def test_phase_field_alone_does_not_authorize_production(case):
    del case[0]["project"]["production_authorization"]
    with pytest.raises(ValueError, match="Phase 08"):
        advance(case, "authorized", author_decision=decision())


def test_curriculum_fingerprint_change(case):
    progress, curriculum, source, root, routing = case
    with pytest.raises(ValueError, match="current fingerprint"):
        advance((progress, curriculum, source + "\n", root, routing), "authorized", author_decision=decision())


def test_invalid_transitions_and_missing_lesson_authorization(case):
    with pytest.raises(ValueError, match="explicit author decision"):
        advance(case, "authorized")
    with pytest.raises(ValueError, match="invalid transition"):
        advance(case, "drafting")
    assert case[0]["history"] == []


def test_future_lesson_and_missing_prerequisites(case):
    with pytest.raises(ValueError, match="out of canonical order"):
        advance(case, "authorized", key=SECOND, author_decision=decision(SECOND))
    case[0]["section_overrides"][FIRST] = {"status": "retired"}
    with pytest.raises(ValueError, match="unapproved prerequisites"):
        advance(case, "authorized", key=SECOND, author_decision=decision(SECOND))


def test_preflight_guards_against_forged_active_state(case):
    progress, curriculum, source, *_ = advance(case, "authorized", author_decision=decision())
    assert workflow.authorization_errors(progress, curriculum, source, FIRST) == []
    assert any("differs from active" in item for item in workflow.authorization_errors(progress, curriculum, source, SECOND))
    progress["section_overrides"][FIRST]["status"] = "drafting"
    assert any("matching in-flight history" in item
               for item in workflow.authorization_errors(progress, curriculum, source, FIRST))


def test_unavailable_or_unreviewed_evidence_blocks_drafting(case):
    state = research_review(case)
    update = basis(case[3])
    path = case[3] / update["research_packet"]
    path.unlink()
    with pytest.raises(ValueError, match="missing or out-of-scope artifact"):
        advance(state, "ready_to_draft", update=update)
    update = basis(case[3])
    update["draft_basis"]["blocking_gaps"] = ["Source not available."]
    with pytest.raises(ValueError, match="blocking research gap"):
        advance(state, "ready_to_draft", update=update)


def test_blocked_recovery_cannot_skip_stages(case):
    authorized = advance(case, "authorized", author_decision=decision())
    continuation = put_editorial(case[3], "continuation.md", "Resume with research pending.")
    blocked = advance(authorized, "blocked", update={"continuation": continuation})
    with pytest.raises(ValueError, match="blocked recovery"):
        advance(blocked, "ready_for_approval")
    assert advance(blocked, "researching")[0]["active_section"] == FIRST


def test_research_recovery_preserves_draft_read_only(revising):
    recovering = advance(revising, "researching")
    progress, curriculum, source, root, routing = recovering
    assert progress["section_overrides"][FIRST]["suspended_manuscript"]
    assert workflow.ledger_errors(root, progress, curriculum, source, routing) == []
    ready = advance(advance(recovering, "research_review"), "ready_to_draft", update=basis(root))
    resumed = advance(ready, "drafting")
    assert "suspended_manuscript" not in resumed[0]["section_overrides"][FIRST]
    put(root, MANUSCRIPT, "Unauthorized edit during research.")
    assert any("draft changed while suspended" in error
               for error in workflow.ledger_errors(root, progress, curriculum, source, routing))
    with pytest.raises(ValueError, match="draft changed while suspended"):
        advance(ready, "drafting")


@pytest.mark.parametrize(("probe", "message"), [
    ("open_finding", "open or unconfirmed material finding"),
    ("self_review", "independent review"),
    ("omitted_specialist", "missing applicable reviews"),
    ("stale_draft", "differs from its reviewed revision"),
])
def test_incomplete_or_stale_reviews_block_handoff(revising, probe, message):
    update = review_update(revising, "open" if probe == "open_finding" else "resolved")
    reviews = update["reviewed_revision"]["reviews"]
    if probe == "self_review":
        reviews[0]["reviewer_id"] = "fixture-writer"
    if probe == "omitted_specialist":
        reviews[:] = [review for review in reviews if review["role"] != "computational"]
    if probe == "stale_draft":
        put(revising[3], MANUSCRIPT, "Unreviewed change.")
    with pytest.raises(ValueError, match=message):
        advance(revising, "ready_for_approval", update=update)


def test_handoff_stops_and_author_approval_binds_reviewed_revision(revising):
    update = review_update(revising)
    ready = advance(revising, "ready_for_approval", update=update)
    assert ready[0]["active_section"] == FIRST
    with pytest.raises(ValueError, match="another lesson remains active"):
        advance(ready, "authorized", key=SECOND, author_decision=decision(SECOND))
    with pytest.raises(ValueError, match="explicit author decision"):
        advance(ready, "approved")
    handoff = put_editorial(revising[3], "handoff.md", "Approved reader-knowledge control.")
    approval = decision(kind="lesson_approval", manuscript_sha256=update["reviewed_revision"]["manuscript_sha256"])
    with pytest.raises(ValueError, match="explicit author decision"):
        advance(ready, "approved", author_decision={**approval, "manuscript_sha256": "wrong"},
                update={"handoff": handoff})
    approved = advance(ready, "approved", author_decision=approval, update={"handoff": handoff})
    progress, curriculum, source, root, routing = approved
    assert progress["active_section"] is None
    assert SECOND not in progress["section_overrides"]
    assert workflow.ledger_errors(root, progress, curriculum, source, routing) == []
    reopened = advance(approved, "authorized", author_decision=decision(decision_ref="fixture-explicit-reopen"))
    assert workflow.authorization_errors(reopened[0], curriculum, source, FIRST) == []


def test_private_preview_includes_active_and_excludes_unapproved_future(revising):
    progress, curriculum, source, root, _ = revising
    put(root, "styles/textbook.scss", "/*-- scss:defaults --*/\n")
    put(root, "references/references.bib", "")
    put(root, "manuscript/chapters/p99-c01-l02-future.qmd", "Unauthorized future content.")
    prior = deepcopy(progress)
    project = build_preview(root, progress, curriculum, source)
    assert project.is_relative_to(root / "artifacts/lesson-previews")
    wrapper = (project / "manuscript/chapters/preview-p99-c01.qmd").read_text(encoding="utf-8")
    assert "sec-p99-c01-l01" in wrapper
    assert "Unauthorized future content." not in wrapper
    assert progress == prior


@pytest.fixture
def batch_case(case):
    progress, curriculum, _, root, routing = case
    curriculum["parts"][0]["chapters"][0]["lessons"].append({"id": "P99.C01.L03", "prerequisites": [SECOND]})
    source = json.dumps(curriculum)
    project = progress["project"]
    project["phase"] = "phase-09"
    project["curriculum_approval"]["curriculum_sha256"] = workflow.fingerprint(source)
    project["batch_authorization"] = {"author_id": "fixture-author", "decision_ref": "fixture-batch",
                                      "date": DATE, "lesson_ids": [FIRST, SECOND]}
    return progress, curriculum, source, root, routing


def draft_batch_lesson(case, key):
    case = advance(case, "authorized", key=key, author_decision=decision(key, decision_ref=f"fixture-batch-{key}"))
    case = advance(advance(case, "researching", key=key), "research_review", key=key)
    case = advance(case, "ready_to_draft", key=key, update=basis(case[3], key))
    name = key.lower().replace(".", "-")
    manuscript = f"manuscript/chapters/{name}-control.qmd"
    put(case[3], manuscript, f"---\nlesson-id: {key}\n---\n\n## Control {{#sec-{name}}}\n")
    return advance(case, "drafting", key=key, update={"manuscript": manuscript, "author_id": "fixture-writer"})


def park_batch_lesson(case, key):
    state = advance(advance(case, "in_review", key=key), "revising", key=key)
    ready = advance(state, "ready_for_approval", key=key, update=review_update(state, key=key))
    return advance(ready, "batch_review", key=key)


def test_batch_requires_bound_authorization_and_consecutive_scope(batch_case):
    with pytest.raises(ValueError, match="identify its batch decision"):
        advance(batch_case, "authorized", author_decision=decision())
    batch_case[0]["project"]["batch_authorization"]["lesson_ids"] = [FIRST, "P99.C01.L03"]
    with pytest.raises(ValueError, match="consecutive lesson IDs"):
        advance(batch_case, "authorized", author_decision=decision())


def test_ordinary_lesson_cannot_park_for_batch_review(revising):
    ready = advance(revising, "ready_for_approval", update=review_update(revising))
    with pytest.raises(ValueError, match="batch review requires an explicit authorization"):
        advance(ready, "batch_review")


def test_batch_previews_parked_predecessor_and_approves_only_in_dependency_order(batch_case):
    first_parked = park_batch_lesson(draft_batch_lesson(batch_case, FIRST), FIRST)
    assert first_parked[0]["active_section"] is None
    assert first_parked[0]["section_overrides"][FIRST]["status"] == "batch_review"
    second_draft = draft_batch_lesson(first_parked, SECOND)
    root = second_draft[3]
    put(root, "styles/textbook.scss", "/*-- scss:defaults --*/\n")
    put(root, "references/references.bib", "")
    project = build_preview(root, *second_draft[:3])
    assert set(json.loads((project / "preview-sources.json").read_text(encoding="utf-8"))) == {FIRST, SECOND}
    both_parked = park_batch_lesson(second_draft, SECOND)
    progress, curriculum, source, root, routing = both_parked
    assert workflow.ledger_errors(root, progress, curriculum, source, routing) == []
    with pytest.raises(ValueError, match="out of canonical order"):
        advance(both_parked, "authorized", key="P99.C01.L03", author_decision=decision("P99.C01.L03"))
    with pytest.raises(ValueError, match="unapproved prerequisites"):
        advance(both_parked, "approved", key=SECOND)
    for key in (FIRST, SECOND):
        digest = progress["section_overrides"][key]["reviewed_revision"]["manuscript_sha256"]
        approval = decision(key, kind="lesson_approval", manuscript_sha256=digest)
        handoff = put_editorial(root, "handoff.md", "Approved reader-knowledge control.", key)
        both_parked = advance(both_parked, "approved", key=key, author_decision=approval, update={"handoff": handoff})
        progress = both_parked[0]
    assert workflow.ledger_errors(root, progress, curriculum, source, routing) == []
    assert workflow.next_lesson(progress, workflow.inventory(curriculum)) == "P99.C01.L03"


def test_batch_cannot_use_an_edited_parked_manuscript(batch_case):
    parked = park_batch_lesson(draft_batch_lesson(batch_case, FIRST), FIRST)
    progress, curriculum, source, root, routing = parked
    put(root, progress["section_overrides"][FIRST]["manuscript"], "Post-review mutation.")
    errors = workflow.ledger_errors(root, progress, curriculum, source, routing)
    assert any("differs from its reviewed revision" in error for error in errors)
    with pytest.raises(ValueError, match="differs from its reviewed revision"):
        advance(parked, "authorized", key=SECOND, author_decision=decision(SECOND, decision_ref=f"fixture-batch-{SECOND}"))
