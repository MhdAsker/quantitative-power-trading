"""Validate Phase 04 research artifacts without internet access."""

from __future__ import annotations

import re
from urllib.parse import urlparse

import generate_research_map
import validate_bibliography
import validate_claim_evidence
import validate_market_rules
from research_common import LIBRARY, SOURCE_ID, duplicate, iso_day, load, normalize_doi, source_records, text
from validation_common import ROOT, curriculum_section_ids, load_progress, print_result


DOMAINS = set(range(1, 19))


def trusted_link(value) -> bool:
    if not text(value):
        return False
    parts = urlparse(value)
    return parts.scheme in {"http", "https"} and bool(parts.hostname)


def validate_sources(rows: list[dict], lessons: set[str]) -> tuple[list[str], list[str]]:
    schema = load("source-schema.yaml")
    errors = []
    warnings = []
    for field in ("id", "key"):
        errors += [f"duplicate source {field} {value}" for value in sorted(duplicate(
            row[field].casefold() for row in rows
        ))]
    errors += [f"duplicate source DOI {value}" for value in sorted(duplicate(
        normalize_doi(row["doi"]) for row in rows if row.get("doi")
    ))]
    known = {row["id"] for row in rows}
    covered = set()
    undated = []
    for row in rows:
        key = row["id"]
        missing = set(schema["required"]) - row.keys()
        if missing:
            errors.append(f"{key}: required source fields missing: {sorted(missing)}")
            continue
        if not SOURCE_ID.fullmatch(key) or not re.fullmatch(r"[a-z][a-z0-9_]*", row["key"]):
            errors.append(f"{key}: invalid source ID or citation key")
        for field, values in schema["enums"].items():
            if row[field] not in values:
                errors.append(f"{key}: invalid {field}")
        if row["year"] is None:
            if row["type"] not in {"official_market", "official_data", "software"}:
                errors.append(f"{key}: missing publication year for a publication")
            else:
                undated.append(key)
        elif type(row["year"]) is not int or row["year"] < 1600:
            errors.append(f"{key}: invalid publication year")
        if not all(text(row[field]) for field in ("title", "venue", "limitations", "licensing")):
            errors.append(f"{key}: missing source identity, limits or licensing")
        if not isinstance(row["authors"], list) or not row["authors"] or not all(map(text, row["authors"])):
            errors.append(f"{key}: authors must be a nonempty text list")
        if not trusted_link(row["url"]):
            errors.append(f"{key}: missing source URL")
        if row.get("doi") and not re.fullmatch(r"10\.\d{4,9}/\S+", normalize_doi(row["doi"])):
            errors.append(f"{key}: invalid DOI syntax")
        if not iso_day(row["retrieved_on"]) or (
            row["metadata_status"] == "verified" and not iso_day(row["verified_on"])
        ) or (iso_day(row["verified_on"]) and row["verified_on"] < row["retrieved_on"]):
            errors.append(f"{key}: invalid retrieval or verification date")
        domains = set(row["domains"])
        if not domains or domains - DOMAINS or set(row["lesson_ids"]) - lessons:
            errors.append(f"{key}: missing or unknown domain or lesson")
        if row["metadata_status"] == "verified":
            covered.update(domains)
        if not isinstance(row["version_history"], list) or not row["version_history"]:
            errors.append(f"{key}: no source version trail")
        if row["content_status"] == "full_text" and (
            row["access"] == "inaccessible" or row["metadata_status"] != "verified"
            or not text(row["accessible_version"]) or not row["locators"] or not all(map(text, row["locators"]))
        ):
            errors.append(f"{key}: full-text status needs accessible, identified passages")
        if row["review_status"] == "accepted" and (
            row["metadata_status"] != "verified" or not text(row.get("reviewer"))
            or row["reviewer"] == row.get("discovered_by")
        ):
            errors.append(f"{key}: accepted source lacks verified metadata and independent review")
        relationships = set(row.get("related_source_ids", []))
        if row.get("supersedes_source_id"):
            relationships.add(row["supersedes_source_id"])
        if relationships - known or key in relationships:
            errors.append(f"{key}: invalid source-version relationship")
    if DOMAINS - covered:
        errors.append(f"research domains lack a verified source: {sorted(DOMAINS - covered)}")
    if undated:
        warnings.append(f"{len(undated)} living official/data/software pages have no publication year; retrieval dates retained")
    return errors, warnings


def validate_datasets(rows: list[dict], sources: set[str], lessons: set[str]) -> list[str]:
    errors = [f"duplicate dataset ID {value}" for value in sorted(duplicate(row["id"] for row in rows))]
    for row in rows:
        key = row["id"]
        source_id = row.get("source_id")
        mapped = row.get("lesson_ids")
        if (
            not re.fullmatch(r"DS-\d{3}", key) or (source_id is not None and source_id not in sources)
            or not isinstance(mapped, list) or not mapped
            or any(not isinstance(lesson, str) or lesson not in lessons for lesson in mapped)
        ):
            errors.append(f"{key}: invalid dataset ID or unresolved source/lesson")
        narrative_fields = (
            "title", "provider", "version", "description", "geography", "temporal_coverage",
            "resolution", "units", "timestamp_convention", "publication_timing",
            "revision_characteristics", "authentication", "licensing", "limitations", "acquisition",
        )
        variables = row.get("variables")
        if (
            not all(text(row.get(field)) for field in narrative_fields)
            or not all(iso_day(row.get(field)) for field in ("documentation_checked_on", "licence_checked_on"))
            or not isinstance(variables, list) or not variables or not all(map(text, variables))
        ):
            errors.append(f"{key}: missing dataset description, provenance, rights or dates")
        if row.get("redistribution") not in {"unknown", "restricted", "permitted"}:
            errors.append(f"{key}: invalid redistribution state")
        if row.get("redistribution") == "permitted" and not trusted_link(row.get("licence_url")):
            errors.append(f"{key}: redistribution permission needs a controlling rights URL")
        access, verification = row.get("access"), row.get("verification_status")
        retrieval, retrieved_on = row.get("retrieval_status"), row.get("retrieved_on")
        if access == "synthetic":
            local = (ROOT / row["source_path"]).resolve() if text(row.get("source_path")) else None
            if (
                local is None or not local.is_relative_to(ROOT) or not local.is_file()
                or row.get("source_url") is not None or retrieved_on is not None
                or (retrieval, verification) != ("local_synthetic", "synthetic_declared")
            ):
                errors.append(f"{key}: synthetic dataset needs a declared repository source")
        else:
            if not trusted_link(row.get("source_url")) or access not in {
                "publicly_viewable", "openly_licensed", "registration_required", "commercially_licensed", "restricted"
            }:
                errors.append(f"{key}: missing trusted provider link or data access classification")
            if retrieval == "not_retrieved":
                if verification != "documentation_verified" or retrieved_on is not None:
                    errors.append(f"{key}: documentation review cannot verify a payload")
            elif retrieval != "retrieved" or verification != "payload_verified" or not iso_day(retrieved_on):
                errors.append(f"{key}: invalid dataset retrieval or verification status")
            elif not re.fullmatch(r"[a-f0-9]{64}", str(row.get("checksum_sha256", ""))):
                errors.append(f"{key}: retrieved dataset needs a recorded payload checksum")
    return errors


def validate() -> tuple[list[str], list[str]]:
    try:
        rows = source_records()
        lessons = set(curriculum_section_ids())
        errors, warnings = validate_sources(rows, lessons)
        if errors:
            return errors, warnings
        claims = load("claim-register.yaml")["claims"]
        queue = load("research-queue.yaml")
        tasks = queue["items"]
        if set(row["domain"] for row in tasks) != DOMAINS or duplicate(row["id"] for row in tasks):
            errors.append("each required domain needs a queue route with stable unique IDs")
        if set(queue["continuation_order"]) - {row["id"] for row in tasks}:
            errors.append("continuation refers to an unknown research task")
        if any(not text(row["next_action"]) or row["status"] not in {"open", "blocked", "closed"} for row in tasks):
            errors.append("invalid queue action or status")
        errors += validate_datasets(load("dataset-register.yaml")["datasets"], {row["id"] for row in rows}, lessons)
        errors += validate_bibliography.validate(rows)
        errors += validate_claim_evidence.validate(rows, claims)
        errors += validate_market_rules.validate(rows)
        expected = generate_research_map.outputs(rows, claims)
        for name, content in expected.items():
            path = LIBRARY / name
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                errors.append(f"{name}: generated research view missing or stale")
        project = load_progress()["project"]
        index = load("source-register.yaml")
        if index["curriculum_version"] != project["curriculum_version"]:
            errors.append("research registry targets a different curriculum version")
        if project.get("curriculum_status") == "candidate" and index["mapping_status"] != "provisional":
            errors.append("unapproved curriculum must retain provisional research status")
        return errors, warnings
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        return [f"invalid research artifact: {exc}"], []


if __name__ == "__main__":
    raise SystemExit(print_result("research", *validate()))
