"""Validate citation keys and basic BibTeX integrity without external packages."""

from __future__ import annotations

import re
import sys
from manuscript_source import INLINE_CODE, REFERENCE, parts, scopes

from validation_common import ROOT, print_result


ENTRY_START_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
CITATION_RE = re.compile(r"(?<![\w@])@([A-Za-z0-9_][A-Za-z0-9_:.#$%&+?<>~/\-]*)")


def _entries(text: str) -> list[tuple[str, str, str]]:
    starts = list(ENTRY_START_RE.finditer(text))
    result: list[tuple[str, str, str]] = []
    for index, match in enumerate(starts):
        end = starts[index + 1].start() if index + 1 < len(starts) else len(text)
        result.append((match.group(1).lower(), match.group(2), text[match.start():end]))
    return result


def validate() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    bib_path = ROOT / "references" / "references.bib"
    if not bib_path.is_file():
        return ["missing references/references.bib"], warnings

    entries = _entries(bib_path.read_text(encoding="utf-8"))
    keys: set[str] = set()
    for entry_type, key, body in entries:
        if key in keys:
            errors.append(f"duplicate BibTeX key: {key}")
        keys.add(key)
        if not re.fullmatch(r"[a-z][a-z0-9_:-]*", key):
            errors.append(f"non-canonical BibTeX key: {key}")
        if entry_type not in {"comment", "preamble", "string"}:
            if not re.search(r"(?im)^\s*title\s*=", body):
                errors.append(f"BibTeX entry {key} lacks title")
            if not re.search(r"(?im)^\s*(author|editor|organization)\s*=", body):
                errors.append(f"BibTeX entry {key} lacks responsible author/editor/organization")
            if not re.search(r"(?im)^\s*(doi|url|isbn)\s*=", body):
                errors.append(f"BibTeX entry {key} lacks DOI, URL, or ISBN")
            if re.search(r"\b(TODO|TBD|example\.com)\b", body, re.I):
                errors.append(f"BibTeX entry {key} contains placeholder metadata")

    cited: set[str] = set()
    for book_scope, qmd_files in zip((True, False), scopes()):
        for path in qmd_files:
            _, prose, _ = parts(path.read_text(encoding="utf-8"))
            prose = REFERENCE.sub("", INLINE_CODE.sub("", prose))
            for match in CITATION_RE.findall(prose):
                key = match.rstrip(".")
                if key not in keys:
                    errors.append(f"unresolved citation @{key} in {path.relative_to(ROOT)}")
                if book_scope:
                    cited.add(key)

    uncited = sorted(keys - cited)
    if uncited:
        warnings.append(
            f"{len(uncited)} bibliography entries are not cited by the current manuscript"
        )
    return errors, warnings


def main() -> int:
    errors, warnings = validate()
    return print_result("citations", errors, warnings)


if __name__ == "__main__":
    sys.exit(main())

