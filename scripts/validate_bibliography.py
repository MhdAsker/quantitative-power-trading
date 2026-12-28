"""Check central BibTeX syntax, identity and duplicate bibliographic records."""

from __future__ import annotations

import argparse
import re
import unicodedata

from research_common import duplicate, normalize_doi, source_records
from validation_common import ROOT, print_result


BIB = ROOT / "references" / "references.bib"
ENTRY = re.compile(r"@([A-Za-z]+)\s*\{\s*([A-Za-z][A-Za-z0-9_:\-]*)\s*,")
FIELD = re.compile(r"\s*([A-Za-z][\w-]*)\s*=\s*")


def parse_bibliography(content: str) -> list[tuple[str, dict[str, str]]]:
    """Parse this project's braced BibTeX subset, including nested braces."""
    records = []
    content = re.sub(r"(?m)^\s*%[^\n]*", "", content)
    index = 0
    while index < len(content):
        if not content[index:].strip():
            break
        index += len(content[index:]) - len(content[index:].lstrip())
        entry = ENTRY.match(content, index)
        if not entry:
            raise ValueError(f"expected a braced entry at offset {index}")
        index = entry.end()
        fields = {}
        while True:
            index += len(content[index:]) - len(content[index:].lstrip())
            if content[index:index + 1] == "}":
                index += 1
                break
            field = FIELD.match(content, index)
            if not field or content[field.end():field.end() + 1] != "{":
                raise ValueError(f"{entry[2]}: malformed BibTeX field")
            name, index = field[1].casefold(), field.end() + 1
            if name in fields:
                raise ValueError(f"{entry[2]}: duplicate field {name}")
            start, depth = index, 1
            while index < len(content) and depth:
                char = content[index]
                if char == "\\":
                    index += 2
                    continue
                depth += (char == "{") - (char == "}")
                index += 1
            if depth:
                raise ValueError(f"{entry[2]}: unclosed field {name}")
            fields[name] = content[start:index - 1]
            index += len(content[index:]) - len(content[index:].lstrip())
            if content[index:index + 1] == ",":
                index += 1
            elif content[index:index + 1] != "}":
                raise ValueError(f"{entry[2]}: expected a comma or closing brace")
        records.append((entry[2], fields))
    return records


def normalized_title(value: str) -> str:
    return "".join(char for char in unicodedata.normalize("NFKC", value.casefold()) if char.isalnum())


def validate(records=None) -> list[str]:
    try:
        entries = parse_bibliography(BIB.read_text(encoding="utf-8"))
        records = source_records() if records is None else records
    except (OSError, ValueError, KeyError) as exc:
        return [str(exc)]
    errors = [f"duplicate BibTeX key {key}" for key in sorted(duplicate(k.casefold() for k, _ in entries))]
    errors += [
        f"duplicate BibTeX DOI {doi}"
        for doi in sorted(duplicate(normalize_doi(row["doi"]) for _, row in entries if row.get("doi")))
    ]
    errors += [
        f"duplicate publication title and year {title}, {year}"
        for title, year in sorted(duplicate(
            (normalized_title(row["title"]), row.get("year", "")) for _, row in entries if row.get("title")
        ))
    ]
    by_key = dict(entries)
    for row in records:
        key = row["key"]
        if row["metadata_status"] == "verified":
            record = by_key.get(key)
            if record is None:
                errors.append(f"{key}: verified source missing from central bibliography")
                continue
            if normalized_title(record.get("title", "")) != normalized_title(row["title"]):
                errors.append(f"{key}: source and bibliography titles disagree")
            if row["year"] is not None and record.get("year") != str(row["year"]):
                errors.append(f"{key}: source and bibliography years disagree")
            if row.get("doi") and normalize_doi(record.get("doi", "")) != normalize_doi(row["doi"]):
                errors.append(f"{key}: source and bibliography DOIs disagree")
        elif key in by_key:
            errors.append(f"{key}: unverified source already appears in bibliography")
    return errors


def render(row: dict) -> str:
    kind = {
        "peer_reviewed": "article",
        "foundational": "misc",
        "preprint": "misc",
    }.get(row["type"], "misc")
    if row["venue"] and ("Proceedings" in row["venue"] or "Advances in Neural Information" in row["venue"]):
        kind = "inproceedings"
    authors = row["authors"]
    if row["type"] in {"official_market", "official_data", "industry_report", "software"}:
        authors = ["{" + author + "}" if "," not in author else author for author in authors]
    fields = {
        "title": row["title"], "author": " and ".join(authors),
        "year": row["year"],
        "journal" if kind == "article" else "booktitle" if kind == "inproceedings" else "howpublished": row["venue"],
        "doi": row["doi"], "url": row["url"], "urldate": row["retrieved_on"],
    }
    return f"@{kind}{{{row['key']},\n" + "\n".join(
        f"  {field} = {{{value}}}," for field, value in fields.items() if value is not None
    ) + "\n}\n"


def sync_verified() -> None:
    content = BIB.read_text(encoding="utf-8")
    known = dict(parse_bibliography(content))
    additions = [
        render(row) for row in source_records()
        if row["metadata_status"] == "verified" and row["key"] not in known
    ]
    if additions:
        BIB.write_text(content.rstrip() + "\n\n" + "\n".join(additions), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync-verified", action="store_true", help="append new verified metadata only")
    if parser.parse_args().sync_verified:
        sync_verified()
    return print_result("bibliography", validate())


if __name__ == "__main__":
    raise SystemExit(main())
