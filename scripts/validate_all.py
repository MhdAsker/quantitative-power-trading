"""Run every repository validator."""

from __future__ import annotations

import sys

import check_manuscript_style
import validate_citations
import validate_code
import validate_code_snippets
import validate_cross_references
import validate_curriculum
import validate_figures
import validate_lab
import validate_manuscript
import validate_research
from validation_common import print_result


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    for name, validator in (
        ("curriculum", validate_curriculum.validate),
        ("manuscript", validate_manuscript.validate),
        ("citations", validate_citations.validate),
        ("code", validate_code.validate),
        ("cross references", validate_cross_references.validate),
        ("figures", validate_figures.validate),
        ("code snippets", validate_code_snippets.validate),
        ("manuscript style", check_manuscript_style.validate),
        ("laboratory", validate_lab.validate),
        ("research", validate_research.validate),
    ):
        stage_errors, stage_warnings = validator()
        errors.extend(f"{name}: {message}" for message in stage_errors)
        warnings.extend(f"{name}: {message}" for message in stage_warnings)
    return print_result("all", errors, warnings)


if __name__ == "__main__":
    sys.exit(main())

