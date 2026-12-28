"""Replay an editorial forecasting sample in an isolated Phase 07 dry run."""

import argparse
from copy import deepcopy
from hashlib import sha256
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from unittest.mock import patch

from manuscript_source import parts
from validate_cross_references import validate_scope
from validation_common import ROOT
import lesson_workflow as workflow
import validate_citations


PROJECT = Path("editorial/calibration-samples")
SAMPLE = "sample-statistical-forecasting.qmd"
STOP = "awaiting_author_review_calibration"
GOOD = "mean(abs(error) for error in forecast_error_eur_per_mwh)"
BAD = "mean(forecast_error_eur_per_mwh)"
EXPECTED = [
    "Forecasts (EUR/MWh): [54, 55, 59]",
    "Errors (EUR/MWh): [8, -7, 0]",
    "MAE: 5.0 EUR/MWh",
]
FIXTURE_LESSON = "P99.C01.L01"
FIXTURE_NEXT = "P99.C01.L02"


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def fingerprint(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def snapshots() -> dict[str, str]:
    protected = [ROOT / "CURRICULUM.yaml", ROOT / "PROGRESS.yaml", ROOT / PROJECT / SAMPLE]
    protected.extend(sorted(path for path in (ROOT / "manuscript").rglob("*") if path.is_file()))
    return {path.relative_to(ROOT).as_posix(): fingerprint(path) for path in protected}


def change_once(text: str, original: str, replacement: str) -> str:
    if text.count(original) != 1:
        raise ValueError(f"calibration fixture no longer contains one exact match for {original!r}")
    return text.replace(original, replacement)


def run_code(source: str) -> subprocess.CompletedProcess:
    _, _, cells = parts(source)
    selected = [cell.code for cell in cells if cell.options.get("label") == "lst-cal-forecast-seasonal"]
    if len(selected) != 1:
        raise ValueError("the calibration requires exactly one forecast listing")
    return subprocess.run(
        [sys.executable, "-c", selected[0]], cwd=ROOT, capture_output=True,
        encoding="utf-8", timeout=15, check=False,
    )


def validate_keys(run: Path, source: Path) -> list[str]:
    with patch.object(validate_citations, "ROOT", run), patch.object(
        validate_citations, "scopes", return_value=([], [source])
    ):
        errors, _ = validate_citations.validate()
    return errors


def prepare(run: Path) -> None:
    before = snapshots()
    run.mkdir(parents=True, exist_ok=False)
    preview = run / PROJECT
    preview.mkdir(parents=True)
    for relative in (
        "references/references.bib", "styles/textbook.scss", "styles/textbook.tex",
        str(PROJECT / "references.qmd"),
    ):
        target = run / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)
    configuration = (ROOT / PROJECT / "_quarto.yml").read_text(encoding="utf-8")
    other_samples = r"(?m)^[ \t]*- sample-(?!statistical-forecasting\.qmd$)[^\n]*\n"
    configuration = re.sub(other_samples, "", configuration)
    configuration = configuration.replace("Phase 05 editorial calibration", "Phase 07 workflow dry run")
    configuration = configuration.replace("qpt-editorial-calibration", "qpt-workflow-dry-run")
    write(preview / "_quarto.yml", configuration)
    write(preview / "index.qmd", "# Workflow calibration {.unnumbered}\n\nAn isolated editorial dry run using one existing synthetic forecasting sample.\n")

    original = (ROOT / PROJECT / SAMPLE).read_text(encoding="utf-8")
    draft = change_once(original, GOOD, BAD)
    initial = run / "draft-initial.qmd"
    write(initial, draft)
    trial = run_code(draft)
    if trial.returncode or trial.stdout.splitlines()[-1:] != ["MAE: 0.3 EUR/MWh"]:
        raise ValueError(f"initial signed-mean probe gave an unexpected result: {trial}")
    write(run / "initial-stdout.txt", trial.stdout)
    write(run / "context.md", """# Forecasting calibration context

The only draft input is a copy of the Phase 05 forecasting sample. Its source ID is `cal-forecast` and the rehearsal ID is `P07-DRY-FORECAST`. Its synthetic inputs do not represent a venue or any historical delivery. The scope concerns a fixed UTC grid, the last matching weekly slot, qualifying receipt at issuance, and paired price errors in EUR/MWh.

The candidate prerequisites for this material are UTC time conventions, simple baselines and error evaluation. The rehearsal grants no curriculum credit for those ideas. The scope excludes exchange timetables, forecast model fitting, backtests, empirical performance and forecast-to-decision gains.
""")
    write(run / "plan.md", """# Rehearsal plan

1. Define the forecast origin, delivery key and the 168-hour lag over a complete UTC grid.
2. Select the previously observed prices at slots 0, 1 and 2 as available at hour 156.
3. Use realized values only when scoring the three forecasts. Independently recompute the signed errors and mean absolute error in EUR/MWh.
4. Execute the exact archived listing and a late-receipt probe. Verify two research references and the equation and listing cross-references.
5. Assign forecasting and numerical review of the input and correction to a different reviewer. The editor consolidates the finding and reinspects the HTML. Stop at an author-review package.

The three records support an illustration. The sample contains no live rule claim, empirical performance finding, figure or external dataset.
""")
    if snapshots() != before:
        raise RuntimeError("a protected repository input changed during preparation")
    print(initial)


class Markup(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.ids = set()
        self.refs = set()
        self.data = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if "href" in attrs:
            self.refs.add(attrs["href"])

    def handle_data(self, data):
        self.data.append(data)


def verify(run: Path, quarto: str) -> None:
    before = snapshots()
    review = run / "independent-review.md"
    if not review.is_file():
        raise FileNotFoundError("complete the independent review before revising")
    preview = run / PROJECT
    initial = run / "draft-initial.qmd"
    original = (ROOT / PROJECT / SAMPLE).read_text(encoding="utf-8")
    revised = change_once(initial.read_text(encoding="utf-8"), BAD, GOOD)
    if revised != original:
        raise ValueError("the targeted revision must restore the exact known calibration source")
    revised = change_once(
        revised, "[§5.4.2, Eq. (10) and accompanying text]",
        "[§5.4.2, pp. 11–12, second naïve forecast and subsequent rMAE definition]",
    )
    source = preview / SAMPLE
    write(source, revised)

    trial = run_code(revised)
    if trial.returncode or trial.stdout.splitlines() != EXPECTED:
        raise ValueError(f"corrected listing failed: {trial}")
    late = run_code(change_once(revised, "1: (2, 55)", "1: (157, 55)"))
    if late.returncode == 0 or "No eligible seasonal price for slot 169" not in late.stderr or late.stdout:
        raise ValueError(f"late receipt probe failed: {late}")
    write(run / "revised-stdout.txt", trial.stdout)
    write(run / "late-receipt.txt", late.stderr)

    if errors := validate_keys(run, source):
        raise ValueError(f"corrected citations failed: {errors}")
    unsupported = run / "unsupported-citation.qmd"
    write(unsupported, change_once(revised, "@lago2021_epf", "@qpt_unregistered_dryrun"))
    errors = validate_keys(run, unsupported)
    if len(errors) != 1 or "unresolved citation @qpt_unregistered_dryrun" not in errors[0]:
        raise ValueError(f"unsupported citation probe failed: {errors}")
    if errors := validate_scope(sorted(preview.glob("*.qmd"))):
        raise ValueError(f"corrected cross-references failed: {errors}")

    render = subprocess.run(
        [quarto, "render", "--to", "html"], cwd=preview, encoding="utf-8", errors="replace",
        env={**os.environ, "QUARTO_PYTHON": sys.executable}, capture_output=True, timeout=180, check=False,
    )
    write(run / "render.log", render.stdout + render.stderr)
    if render.returncode:
        raise RuntimeError(f"Quarto failed. See {run / 'render.log'}")
    html = preview / "_calibration" / "sample-statistical-forecasting.html"
    markup = Markup(html)
    refs = Markup(html.parent / "references.html")
    object_ids = {"eq-cal-forecast-seasonal", "lst-cal-forecast-seasonal", "sec-cal-forecast-origin"}
    citation_ids = {"ref-lago2021_epf", "ref-hyndman_athanasopoulos2021_fpp3"}
    if (not object_ids <= markup.ids or not citation_ids <= refs.ids
            or "#eq-cal-forecast-seasonal" not in markup.refs
            or "MAE: 5.0 EUR/MWh" not in "".join(markup.data)):
        raise ValueError("rendered equation, listing, references or expected output are absent")
    if snapshots() != before:
        raise RuntimeError("a protected repository input changed during verification")

    receipt = {
        "rehearsal_id": "P07-DRY-FORECAST",
        "status": "content_checks_passed",
        "initial_sha256": fingerprint(initial),
        "revised_sha256": fingerprint(source),
        "independent_review_sha256": fingerprint(review),
        "render_sha256": fingerprint(html),
        "render": html.relative_to(run).as_posix(),
        "stdout": trial.stdout.splitlines(),
        "negative_probes": ["signed mean differs from MAE", "late input rejected", "unknown citation rejected"],
        "protected_inputs_sha256": before,
    }
    write(run / "content-receipt.json", json.dumps(receipt, indent=2) + "\n")
    print(html)


def finalize(run: Path) -> None:
    """Replay the same guard API against an expressly fictional lesson ledger."""
    before = snapshots()
    content = json.loads((run / "content-receipt.json").read_text(encoding="utf-8"))
    preview = run / PROJECT / SAMPLE
    html = run / content["render"]
    input_review = run / "independent-review.md"
    if (fingerprint(preview) != content["revised_sha256"]
            or fingerprint(html) != content["render_sha256"]
            or fingerprint(input_review) != content["independent_review_sha256"]):
        raise ValueError("the reviewed content or render changed after verification")
    recheck = run / "independent-recheck.md"
    reader_review = run / "editorial-publication-review.md"
    for path, author in ((recheck, "p07_packages"), (reader_review, "p07_reader_check")):
        review_text = path.read_text(encoding="utf-8")
        if author not in review_text or content["revised_sha256"] not in review_text:
            raise ValueError("missing independently reviewed calibration artifact")

    canonical_source = (ROOT / "CURRICULUM.yaml").read_text(encoding="utf-8")
    canonical_progress = json.loads((ROOT / "PROGRESS.yaml").read_text(encoding="utf-8"))
    live = workflow.authorization_errors(canonical_progress, json.loads(canonical_source), canonical_source, None)
    if not any("curriculum approval" in error for error in live):
        raise ValueError("this rehearsal expects the real candidate to be awaiting author approval")

    scratch = run / "workflow-ledger"
    scratch.mkdir(exist_ok=True)
    if (scratch / "PROGRESS.yaml").exists():
        raise FileExistsError("this rehearsal already produced a stop-state ledger")
    folder = Path("editorial/sections") / FIXTURE_LESSON
    (scratch / folder).mkdir(parents=True, exist_ok=True)
    manuscript = Path("manuscript/chapters/p99-c01-l01-forecast-calibration.qmd")
    (scratch / manuscript).parent.mkdir(parents=True, exist_ok=True)
    # This file is a mirrored calibration artifact for the path and digest checks.
    # Its calibration front matter stays intact. The actual preview is isolated.
    shutil.copyfile(preview, scratch / manuscript)
    lesson = {
        "id": FIXTURE_LESSON, "title": "Forecasting workflow calibration",
        "prerequisites": [], "reviews": ["pedagogical"],
    }
    next_item = {
        "id": FIXTURE_NEXT, "title": "Unused control item",
        "prerequisites": [FIXTURE_LESSON], "reviews": [],
    }
    curriculum = {
        "curriculum_version": "workflow-test-v1",
        "parts": [{"chapters": [{"lessons": [lesson, next_item]}]}],
    }
    source = json.dumps(curriculum, indent=2) + "\n"
    write(scratch / "CURRICULUM.yaml", source)
    fixture_author = "fixture-author"
    date = "2026-12-10"
    progress = {
        "workflow": {"default_section_status": "planned"},
        "active_section": None, "section_overrides": {}, "history": [],
    }
    progress["project"] = {
        "phase": "phase-08", "phase_status": "fixture",
        "curriculum_status": "approved", "curriculum_approved_by": fixture_author,
        "curriculum_version": curriculum["curriculum_version"],
        "curriculum_approval": {
            "author_id": fixture_author, "date": date, "version": curriculum["curriculum_version"],
            "decision_ref": "mock-curriculum-decision", "curriculum_sha256": workflow.fingerprint(source),
        },
        "production_authorization": {
            "author_id": fixture_author, "date": date, "decision_ref": "mock-separate-lesson-decision",
        },
    }
    decision = {
        "kind": "lesson_authorization", "lesson_id": FIXTURE_LESSON,
        "author_id": fixture_author, "decision_ref": "mock-separate-lesson-decision", "date": date,
    }
    routing = json.loads((ROOT / "REVIEW_ROUTING.yaml").read_text(encoding="utf-8"))
    checks = {"canonical_preflight": live}

    def advance(status, note, *, key=FIXTURE_LESSON, **kwargs):
        return workflow.transition(
            progress, curriculum, source, key, status, actor="p07_dryrun", date=date, note=note,
            root=scratch, routing=routing, **kwargs,
        )

    def reject(label, expected, action):
        try:
            action()
        except ValueError as exc:
            if expected not in str(exc):
                raise
            checks[label] = str(exc)
        else:
            raise ValueError(f"{label} allowed an invalid transition")

    reject("missing_authorization", "explicit author decision",
           lambda: advance("authorized", "No author decision attached."))
    reject("future_lesson", "out of canonical order",
           lambda: advance("authorized", "Probe later item.", key=FIXTURE_NEXT))
    progress = advance("authorized", "Exercise a separate fictional lesson decision.", author_decision=decision)
    if workflow.authorization_errors(progress, curriculum, source, FIXTURE_LESSON):
        raise ValueError("valid fixture authorization was rejected")
    progress = advance("researching", "Assembled the context and opened both source passages.")
    progress = advance("research_review", "Independent reviewer inspected both source claims.")
    for origin, target in (
        ("plan.md", "plan.md"), ("evidence.md", "research-packet.md"),
        ("independent-review.md", "initial-review.md"), ("independent-recheck.md", "scientific-recheck.md"),
        ("editorial-publication-review.md", "editorial-publication-review.md"),
    ):
        shutil.copyfile(run / origin, scratch / folder / target)
    tags = ["mathematics", "executable_code", "external_claims", "forecasting"]
    roles = workflow.review_routes(lesson, tags, routing)
    plan = folder / "plan.yaml"
    plan_record = json.loads((ROOT / "templates/lesson-plan.yaml").read_text(encoding="utf-8"))
    plan_record.update(
        lesson_id=FIXTURE_LESSON, curriculum_version=curriculum["curriculum_version"],
        curriculum_edition=curriculum["curriculum_version"], curriculum_sha256=workflow.fingerprint(source),
        planner_id="p07_dryrun", routing_tags=tags,
        research_scope={"status": "authorized", "authorized_by": "fixture-editor", "authorized_on": date},
        approval={"status": "approved", "approved_by": "fixture-editor", "approved_on": date},
    )
    plan_record["scope"]["motivating_problem"] = "Compare three synthetic forecasts with a fixed weekly baseline."
    plan_record["scope"]["subsection_sequence"] = (run / "plan.md").read_text(encoding="utf-8").splitlines()[2:7]
    plan_record["code"]["snippet_task_or_omission_reason"] = "Archived listing and one deliberately late receipt."
    plan_record["assessment"]["applicable_review_roles"] = sorted(roles)
    write(scratch / plan, json.dumps(plan_record, indent=2, ensure_ascii=False) + "\n")
    research = folder / "research-packet.md"
    continuation = folder / "continuation.md"
    write(scratch / continuation, """# Rehearsal continuation

The fictional item remains active. Evidence, planned scope, first review, one targeted revision and final rechecks are recorded. The next action is author review of the rendered package. Production and any later item are outside the isolated rehearsal.
""")
    plan_hash = workflow.fingerprint((scratch / plan).read_text(encoding="utf-8"))
    research_hash = workflow.fingerprint((scratch / research).read_text(encoding="utf-8"))
    basis = {
        "plan": plan.as_posix(), "research_packet": research.as_posix(), "continuation": continuation.as_posix(),
        "draft_basis": {
            "plan_sha256": plan_hash, "research_packet_sha256": research_hash,
            "plan_approved_by": "fixture-editor", "researcher_id": "p07_dryrun",
            "research_reviewed_by": "p07_packages",
        },
    }
    reject("unavailable_research", "out-of-scope artifact",
           lambda: advance("ready_to_draft", "Probe missing evidence.", update={
               **basis, "research_packet": (folder / "missing-evidence.md").as_posix(),
           }))
    progress = advance("ready_to_draft", "Pin checked plan and evidence in the fictional ledger.", update=basis)
    progress = advance("drafting", "Use the Phase 05 calibration copy as the draft source.", update={
        "manuscript": manuscript.as_posix(), "author_id": "p07_dryrun",
    })
    progress = advance("in_review", "Initial independent review opened two findings.")
    progress = advance("revising", "Restore the metric and refine the source locator.")
    progress = advance("in_review", "Return the two changes for independent recheck.")
    progress = advance("revising", "Consolidate the closed findings and assemble verified delivery.")

    findings = {
        "schema_version": 1, "lesson_id": FIXTURE_LESSON,
        "findings": [
            {"id": "DR-F01", "role": "mathematics_statistics", "reviewer_id": "p07_packages",
             "severity": "blocker", "location": "Listing lst-cal-forecast-seasonal",
             "description": "Signed errors were averaged under the MAE label.",
             "evidence": "Exact input listing printed 0.3 EUR/MWh; independent MAE is 5.0 EUR/MWh.",
             "correction": "Take each error's absolute value before averaging.", "status": "resolved",
             "rechecked_by": "p07_packages", "recheck_evidence": "scientific-recheck.md"},
            {"id": "DR-F02", "role": "citation_evidence", "reviewer_id": "p07_packages",
             "severity": "minor", "location": "Lago comparator attribution",
             "description": "General equation pinpoint did not localize the comparator choice.",
             "evidence": "Section 5.4.2 defines three candidates and selects the second.",
             "correction": "Point to the second candidate and selection text in pp. 11–12.",
             "status": "resolved", "rechecked_by": "p07_packages", "recheck_evidence": "scientific-recheck.md"},
            {"id": "DR-F03", "role": "publication", "reviewer_id": "p07_reader_check",
             "severity": "minor", "location": "Forecasting: Principles and Practice bibliography link",
             "description": "The general chapter link lands on section 5.10.",
             "evidence": "The cited section 5.2 is available on the same chapter page.",
             "correction": "Use a passage-specific fragment if the example is adapted.",
             "status": "deferred_for_calibration"},
        ],
    }
    findings_path = folder / "findings.yaml"
    write(scratch / findings_path, json.dumps(findings, indent=2, ensure_ascii=False) + "\n")
    opened = deepcopy(findings)
    opened["findings"][0]["status"] = "open"
    open_path = folder / "control-open-findings.yaml"
    write(scratch / open_path, json.dumps(opened, indent=2) + "\n")
    reader_roles = {"pedagogy_continuity", "editorial", "publication"}
    science_roles = {"domain", "forecasting_ml", "mathematics_statistics", "computational", "citation_evidence"}
    if roles != reader_roles | science_roles:
        raise ValueError("calibration does not have evidenced reviews for the selected roles")
    digest = workflow.fingerprint(preview.read_text(encoding="utf-8"))
    readiness = folder / "readiness.md"
    package = """# Author review rehearsal

Item `P07-DRY-FORECAST` · Synthetic Phase 05 input · Stop state `ready_for_approval` in the fictional ledger.

The existing forecasting sample demonstrates a seven-day UTC baseline at hour 156 and scoring on three synthetic prices. Independent review identified a signed-mean error in the example code and a citation locator to tighten. The corrected listing produces 54, 55 and 59 EUR/MWh, signed errors 8, −7 and 0, and a mean absolute error of 5.0 EUR/MWh. Receipt at hour 157 correctly blocks target slot 169. The rendered HTML contains the verified output, citations and navigation anchors.

Scientific recheck by `p07_packages`. Pedagogy, editorial and publication review by `p07_reader_check`. Its minor finding concerns the bibliography link landing on another section of the same chapter. The in-text pinpoint is accurate. Scope is synthetic and fixed UTC. Market-rule, asset, empirical, PDF and production publication approval gates are outside this HTML rehearsal.

In production the author may approve the exact reviewed revision, request a targeted revision, or reject and request a rewrite. This rehearsal records no real author decision and never proceeds to the control item.
"""
    write(scratch / readiness, package)
    write(run / "author-review-package.md", package)
    revision = {
        "manuscript_sha256": digest, "plan_sha256": plan_hash, "research_packet_sha256": research_hash,
        "findings": findings_path.as_posix(), "readiness": readiness.as_posix(), "routing_tags": tags,
        "reviews": [
            {"role": role, "reviewer_id": "p07_reader_check" if role in reader_roles else "p07_packages",
             "verdict": "pass", "manuscript_sha256": digest,
             "artifact": (folder / ("editorial-publication-review.md" if role in reader_roles
                                    else "scientific-recheck.md")).as_posix()}
            for role in sorted(roles)
        ],
    }
    ready = {"gates": {gate: True for gate in sorted(workflow.GATES)},
             "reviewed_revision": revision, "reviewer_id": "p07_packages"}
    reject("open_material_finding", "open or unconfirmed material finding",
           lambda: advance("ready_for_approval", "Probe an open finding.", update={
               **ready, "reviewed_revision": {**revision, "findings": open_path.as_posix()},
           }))
    progress = advance("ready_for_approval", "Verified and rendered. Await author review and stop.", update=ready)
    reject("automatic_approval", "explicit author decision",
           lambda: advance("approved", "Probe automatic approval."))
    reject("automatic_progression", "another lesson remains active",
           lambda: advance("authorized", "Probe automatic progression.", key=FIXTURE_NEXT))
    if errors := workflow.ledger_errors(scratch, progress, curriculum, source, routing):
        raise ValueError(f"fictional stop-state ledger failed: {errors}")
    if (progress["active_section"] != FIXTURE_LESSON
            or any(row["status"] == "approved" for row in progress["section_overrides"].values())
            or snapshots() != before):
        raise ValueError("the rehearsal altered a protected input or went beyond author review")
    write(scratch / "PROGRESS.yaml", json.dumps(progress, indent=2, ensure_ascii=False) + "\n")
    write(run / "workflow-receipt.json", json.dumps({
        "rehearsal_id": "P07-DRY-FORECAST", "status": STOP,
        "stages": [event["to_status"] for event in progress["history"]],
        "roles": sorted(roles), "rejected": checks,
        "protected_inputs_sha256": before, "render": content["render"],
    }, indent=2, ensure_ascii=False) + "\n")
    print(run / "author-review-package.md")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare", "verify", "finalize"))
    parser.add_argument("--run-id", default="phase07-forecast")
    parser.add_argument("--quarto", default="quarto")
    arguments = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]+", arguments.run_id):
        parser.error("use a lowercase calibration run ID")
    parent = ROOT / "artifacts/workflow-dry-run"
    run = parent / arguments.run_id
    if not run.resolve().is_relative_to(parent.resolve()) or not parent.resolve().is_relative_to(ROOT):
        parser.error("calibration must remain inside the local artifacts directory")
    if arguments.stage == "prepare":
        prepare(run)
    elif arguments.stage == "verify":
        verify(run, arguments.quarto)
    else:
        finalize(run)


if __name__ == "__main__":
    main()
