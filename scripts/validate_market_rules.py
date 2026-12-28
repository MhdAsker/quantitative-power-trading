"""Check official document references and versioned market-rule intervals."""

from collections import defaultdict
from datetime import date
import re

from research_common import duplicate, iso_day, load, source_records, text
from validation_common import curriculum_section_ids, print_result


def validate(records=None, documents=None, rules=None) -> list[str]:
    records = source_records() if records is None else records
    documents = load("market-document-register.yaml")["documents"] if documents is None else documents
    rules = load("market-rule-register.yaml")["rules"] if rules is None else rules
    sources = {row["id"]: row for row in records}
    docs = {row["id"]: row for row in documents}
    rule_by_id = {row["id"]: row for row in rules}
    lessons = set(curriculum_section_ids())
    errors = [
        f"duplicate official register identifier {key}"
        for key in sorted(duplicate(row["id"] for row in [*documents, *rules]))
    ]
    verified_scopes = defaultdict(list)

    def valid_interval(row: dict) -> bool:
        start, end = row.get("effective_from"), row.get("effective_to")
        return (start is None or iso_day(start)) and (end is None or iso_day(end)) and (
            start is None or end is None or start < end
        )

    for row in documents:
        key = row["id"]
        source = sources.get(row.get("source_id"))
        if not re.fullmatch(r"DOC-\d{3}", key) or any(
            not text(row.get(field)) for field in ("institution", "title", "url", "market", "zone", "product")
        ):
            errors.append(f"{key}: invalid document ID or missing scope")
        if not source or source["type"] not in {"official_market", "official_data", "industry_report"}:
            errors.append(f"{key}: unresolved or inappropriate document authority")
        dated = row.get("published_on")
        if (dated is not None and not iso_day(dated)) or not iso_day(row.get("retrieved_on")) or not valid_interval(row):
            errors.append(f"{key}: invalid document dates")
        status = row.get("verification_status")
        if status not in {"verified", "pending"}:
            errors.append(f"{key}: invalid document status")
        elif status == "verified":
            if not source or source["content_status"] != "full_text" or not row.get("locators"):
                errors.append(f"{key}: verified document needs inspected authoritative text and locator")
            if not iso_day(row.get("verified_on")):
                errors.append(f"{key}: verified document needs a verification date")
        if any(rule_by_id.get(rule_id, {}).get("document_id") != key for rule_id in row.get("supported_rules", [])):
            errors.append(f"{key}: supported rule does not link to this document")
        if "supersedes" in row:
            errors.append(f"{key}: use supersedes_document_id for historical links")
        if row.get("supersedes_document_id") and (
            row["supersedes_document_id"] not in docs or row["supersedes_document_id"] == key
        ):
            errors.append(f"{key}: unknown superseded document")
    for row in rules:
        key = row["id"]
        status = row.get("verification_status")
        doc = docs.get(row.get("document_id"))
        if not re.fullmatch(r"RULE-\d{3}", key) or status not in {"verified", "pending"}:
            errors.append(f"{key}: invalid rule identifier or status")
        scope_keys = ("topic", "jurisdiction", "market", "zone", "product")
        if not all(text(row.get(field)) for field in (*scope_keys, "statement")):
            errors.append(f"{key}: missing versioned rule scope or statement")
        if (row.get("document_id") is not None and doc is None) or set(row.get("lesson_ids", [])) - lessons:
            errors.append(f"{key}: unknown document or lesson")
        if not valid_interval(row):
            errors.append(f"{key}: invalid effective interval")
            continue
        superseded = row.get("supersedes_rule_id")
        if "supersedes" in row:
            errors.append(f"{key}: use supersedes_rule_id for historical links")
        if superseded and (superseded not in rule_by_id or superseded == key):
            errors.append(f"{key}: invalid superseded rule")
        if status == "verified":
            verified, review = row.get("verified_on"), row.get("next_review")
            if not iso_day(verified) or not iso_day(review) or review <= verified:
                errors.append(f"{key}: verified rule needs ordered verification and review dates")
            if not iso_day(row.get("effective_from")) or not text(row.get("locator")) or not doc or doc["verification_status"] != "verified":
                errors.append(f"{key}: verified rule lacks controlling document, locator or effective date")
                continue
            if doc.get("effective_from") and row["effective_from"] < doc["effective_from"]:
                errors.append(f"{key}: rule starts before the controlling document applies")
            if doc.get("effective_to") and (row.get("effective_to") or date.max.isoformat()) > doc["effective_to"]:
                errors.append(f"{key}: rule outlives the controlling document")
            scope = tuple(row[field].strip().casefold() for field in scope_keys)
            verified_scopes[scope].append(row)
    for same_scope in verified_scopes.values():
        ordered = sorted(same_scope, key=lambda row: row["effective_from"])
        for left, right in zip(ordered, ordered[1:]):
            if (left.get("effective_to") or date.max.isoformat()) > right["effective_from"]:
                errors.append(f"overlapping verified rules for identical scope: {left['id']}, {right['id']}")
    return errors


if __name__ == "__main__":
    raise SystemExit(print_result("market rules", validate()))
