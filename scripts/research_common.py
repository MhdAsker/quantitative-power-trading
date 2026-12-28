"""Shared access to repository-local research records."""

from __future__ import annotations

from datetime import date
import json
import re
from pathlib import Path

from validation_common import ROOT


LIBRARY = ROOT / "research"
SOURCE_ID = re.compile(r"SRC-\d{4}")
CLAIM_ID = re.compile(r"CLM-\d{4}")


def load(name: str):
    return json.loads((LIBRARY / name).read_text(encoding="utf-8"))


def dump(data) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def source_records() -> list[dict]:
    collections = load("source-register.yaml")["collections"]
    records = []
    seen = set()
    for collection in collections:
        path = (LIBRARY / collection).resolve()
        if not path.is_relative_to(LIBRARY.resolve()) or path in seen:
            raise ValueError(f"unsafe or duplicate source collection {collection!r}")
        seen.add(path)
        records.extend(load(collection)["sources"])
    return records


def normalize_doi(value: str) -> str:
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", value.strip(), flags=re.I).casefold()


def text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def iso_day(value) -> bool:
    if not text(value) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def duplicate(values) -> set:
    seen = set()
    duplicates = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates
