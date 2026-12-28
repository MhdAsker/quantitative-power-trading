"""Check published Python listing contracts. Quarto executes the cells."""

import ast
import re

from manuscript_source import INLINE_CODE, LABEL, REFERENCE, parts, relative, scopes
from validation_common import print_result


DATA_LOAD = re.compile(r"\b(?:read_csv|read_excel|read_parquet|read_json|loadtxt|genfromtxt|open)\s*\(")


def inspect(source: str, location: str) -> tuple[list[str], list[str]]:
    metadata, prose, cells = parts(source)
    references = set(REFERENCE.findall(INLINE_CODE.sub("", prose)))
    errors, warnings = [], []
    if "data-basis" in metadata and metadata["data-basis"] not in {"illustrative", "empirical", "mixed"}:
        errors.append(f"{location}: invalid data-basis")
    if metadata.get("data-basis") in {"illustrative", "mixed"} and not re.search(
        r"\b(?:illustrative|synthetic)\b", prose, re.I
    ):
        errors.append(f"{location}: label the illustrative inputs in visible prose")
    for cell in cells:
        if not cell.language:
            continue
        options = cell.options
        label = options.get("label", "")
        line = f"{location}:{cell.line}"
        if options.get("echo", "").lower() not in {"false", "none"} and not label.startswith("fig-"):
            if not label.startswith("lst-") or not re.fullmatch(LABEL, label) or not options.get("lst-cap"):
                errors.append(f"{line}: visible executable code needs a stable lst- label and lst-cap")
            elif label not in references:
                errors.append(f"{line}: missing prose reference to @{label}")
        if cell.language != "python":
            continue
        try:
            ast.parse(cell.code)
        except SyntaxError as exc:
            errors.append(f"{line}: Python syntax error: {exc.msg}")
        if DATA_LOAD.search(cell.code) and "data-basis" not in metadata:
            errors.append(f"{line}: declare the data basis for input fixtures")
        if sum(bool(row.strip()) for row in cell.code.splitlines()) > 30:
            warnings.append(f"{line}: listing exceeds 30 nonblank lines; check editorial justification")
    return errors, warnings


def validate() -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    for group in scopes():
        for path in group:
            local_errors, local_warnings = inspect(path.read_text(encoding="utf-8"), relative(path))
            errors.extend(local_errors)
            warnings.extend(local_warnings)
    return errors, warnings


if __name__ == "__main__":
    raise SystemExit(print_result("code snippets", *validate()))
