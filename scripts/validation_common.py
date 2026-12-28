"""Shared validation helpers; intentionally standard-library only."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def read_text(relative: str | Path) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def load_progress() -> dict[str, Any]:
    """PROGRESS.yaml is deliberately JSON-compatible YAML 1.2."""
    return json.loads(read_text("PROGRESS.yaml"))


def load_curriculum() -> dict[str, Any]:
    return json.loads(read_text("CURRICULUM.yaml"))


def curriculum_section_ids() -> list[str]:
    return [
        lesson["id"]
        for part in load_curriculum()["parts"]
        for chapter in part["chapters"]
        for lesson in chapter["lessons"]
    ]


def section_status(progress: dict[str, Any], section_id: str) -> str:
    override = progress.get("section_overrides", {}).get(section_id, {})
    return override.get("status", progress["workflow"]["default_section_status"])


def print_result(name: str, errors: list[str], warnings: list[str] | None = None) -> int:
    warnings = warnings or []
    for warning in warnings:
        print(f"WARNING [{name}] {warning}")
    for error in errors:
        print(f"ERROR [{name}] {error}")
    if errors:
        print(f"{name}: FAILED ({len(errors)} error(s), {len(warnings)} warning(s))")
        return 1
    print(f"{name}: OK ({len(warnings)} warning(s))")
    return 0

