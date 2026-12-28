"""Validate structured links and approval requirements for research claims."""

from research_common import CLAIM_ID, duplicate, iso_day, load, source_records, text
from validation_common import curriculum_section_ids, print_result


def validate(records=None, claims=None) -> list[str]:
    records = source_records() if records is None else records
    claims = load("claim-register.yaml")["claims"] if claims is None else claims
    schema = load("claim-schema.yaml")
    sources = {row["id"]: row for row in records}
    lesson_ids = set(curriculum_section_ids())
    errors = [f"duplicate claim {key}" for key in sorted(duplicate(row["id"] for row in claims))]
    for row in claims:
        key = row["id"]
        missing = set(schema["required"]) - row.keys()
        if missing:
            errors.append(f"{key}: missing claim fields {sorted(missing)}")
            continue
        if not CLAIM_ID.fullmatch(key) or row["lesson_id"] not in lesson_ids:
            errors.append(f"{key}: invalid claim or lesson ID")
        status = row["verification_status"]
        review = row["independent_review_status"]
        if (
            row["type"] not in schema["types"] or status not in schema["verification_statuses"]
            or review not in schema["independent_review_statuses"]
        ):
            errors.append(f"{key}: invalid claim type or status")
        if not all(text(row[field]) for field in ("statement", "market", "period", "researcher")):
            errors.append(f"{key}: missing claim statement, attribution or scope")
        if not all(isinstance(row[field], list) and all(map(text, row[field])) for field in ("assumptions", "limitations")):
            errors.append(f"{key}: assumptions and limitations must be text lists")
        if status in {"verified", "approved"} and not iso_day(row["verified_on"]):
            errors.append(f"{key}: verification date is missing")

        direct = False
        for item in row["evidence"]:
            source = sources.get(item.get("source_id"))
            if source is None or not text(item.get("locator")) or item.get("support") not in schema["support"]:
                errors.append(f"{key}: invalid source, missing locator or invalid support type")
                continue
            supports = source["metadata_status"] == "verified" and source["content_status"] == "full_text"
            if status in {"verified", "approved"} and item["support"] == "direct" and not supports:
                errors.append(f"{key}: verified direct claim requires an inspected source")
            direct |= item["support"] == "direct" and supports
        if status in {"verified", "approved"} and not direct:
            errors.append(f"{key}: verified claim lacks scoped direct inspected evidence")
        if review == "confirmed" and (not text(row["reviewer"]) or row["reviewer"] == row["researcher"]):
            errors.append(f"{key}: confirmed review needs an independent reviewer")
        if status == "approved" and (review != "confirmed" or not direct):
            errors.append(f"{key}: approval requires independent confirmation and direct evidence")
    return errors


if __name__ == "__main__":
    raise SystemExit(print_result("claim evidence", validate()))
