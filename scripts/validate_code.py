"""Validate Python sources and executable Quarto cells."""

from __future__ import annotations

import ast
import re
import sys

from manuscript_source import scopes
from validation_common import ROOT, print_result


FENCE_RE = re.compile(r"^```\{([A-Za-z0-9_+-]+)\}\s*\n(.*?)^```\s*$", re.MULTILINE | re.DOTALL)
LABEL_RE = re.compile(r"(?m)^#\|\s*label:\s*([a-z][a-z0-9-]*)\s*$")
SECRET_RE = re.compile(
    r"(?i)(api[_-]?key|secret|token|password)\s*=\s*['\"][^'\"]{8,}['\"]"
)
ABSOLUTE_PATH_RE = re.compile(r"(?i)(?:[A-Z]:\\Users\\|/home/[^/]+/|/Users/[^/]+/)")


def validate() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    for path in sorted(ROOT.rglob("*.py")):
        relative = path.relative_to(ROOT)
        if relative.parts[0] == "artifacts" or any(
            part.startswith(".") or part in {"_book", "_calibration"} for part in relative.parts
        ):
            continue
        source = path.read_text(encoding="utf-8")
        try:
            ast.parse(source, filename=str(path))
        except SyntaxError as exc:
            errors.append(f"Python syntax error in {path.relative_to(ROOT)}:{exc.lineno}: {exc.msg}")
        if SECRET_RE.search(source):
            errors.append(f"possible hard-coded secret in {path.relative_to(ROOT)}")

    labels: dict[str, str] = {}
    book, calibration = scopes()
    for path in book + calibration:
        text = path.read_text(encoding="utf-8")
        if SECRET_RE.search(text):
            errors.append(f"possible hard-coded secret in {path.relative_to(ROOT)}")
        if ABSOLUTE_PATH_RE.search(text):
            errors.append(f"machine-specific absolute path in {path.relative_to(ROOT)}")
        for language, body in FENCE_RE.findall(text):
            label_match = LABEL_RE.search(body)
            if not label_match:
                errors.append(f"unlabelled executable {language} cell in {path.relative_to(ROOT)}")
            else:
                label = label_match.group(1)
                if label in labels:
                    errors.append(
                        f"duplicate code-cell label {label} in {path.relative_to(ROOT)} and {labels[label]}"
                    )
                labels[label] = str(path.relative_to(ROOT))
            if language.lower() == "python":
                code = "\n".join(
                    line for line in body.splitlines() if not line.lstrip().startswith("#|")
                )
                try:
                    ast.parse(code, filename=str(path))
                except SyntaxError as exc:
                    errors.append(
                        f"Python cell syntax error in {path.relative_to(ROOT)}:{exc.lineno}: {exc.msg}"
                    )
                if re.search(r"(?m)^\s*(import requests|from requests|import urllib|from urllib)", code):
                    warnings.append(
                        f"network-capable Python cell in {path.relative_to(ROOT)}; CI must use a fixture"
                    )

    return errors, warnings


def main() -> int:
    errors, warnings = validate()
    return print_result("code", errors, warnings)


if __name__ == "__main__":
    sys.exit(main())

