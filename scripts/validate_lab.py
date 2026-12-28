"""Validate companion contracts and optionally execute their registered examples."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from manuscript_source import ATTRIBUTE_ID, parts
from validation_common import ROOT, curriculum_section_ids, print_result


SNIPPET_REGISTER = "companion/snippet-register.yaml"
FIGURE_REGISTER = "companion/figure-register.yaml"
DATA_MANIFEST = "data/manifests/phase06-synthetic.yaml"
EXPERIMENT_SCHEMA = "experiments/experiment-schema.yaml"
EXPERIMENTS = "experiments/manifests/calibration.yaml"


def load(relative: str):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def local_file(relative: str) -> Path:
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"unresolved local file {relative}")
    return path


def unique_ids(rows: list[dict], pattern: str) -> None:
    ids = [row["id"] for row in rows]
    if len(set(ids)) != len(ids) or any(not re.fullmatch(pattern, item) for item in ids):
        raise ValueError(f"malformed or duplicate IDs for {pattern}")


def snippet_code(row: dict) -> str:
    source = local_file(row["source_file"]).read_text(encoding="utf-8")
    _, prose, cells = parts(source)
    if row["equation_id"] not in ATTRIBUTE_ID.findall(prose):
        raise ValueError(f"{row['id']} references an absent equation")
    matches = [cell.code for cell in cells if cell.options.get("label") == row["id"] and cell.language == "python"]
    if len(matches) != 1:
        raise ValueError(f"{row['id']} must select exactly one executable Python cell")
    return matches[0]


def validate() -> tuple[list[str], list[str]]:
    try:
        lessons = set(curriculum_section_ids())
        dataset_ids = {row["id"] for row in load("research/dataset-register.yaml")["datasets"]}
        datasets = load(DATA_MANIFEST)["datasets"]
        unique_ids(datasets, r"DS-\d{3}")
        manifests = {row["id"]: row["version"] for row in datasets}
        for row in datasets:
            data = local_file(row["path"])
            if row["id"] not in dataset_ids or sha256(data.read_bytes()).hexdigest() != row["sha256"]:
                raise ValueError(f"dataset manifest ID or digest differs for {row['id']}")

        schema, experiments = load(EXPERIMENT_SCHEMA), load(EXPERIMENTS)["calibrations"]
        unique_ids(experiments, r"CAL-06-[A-E]")
        if {row["id"] for row in experiments} != {f"CAL-06-{key}" for key in "ABCDE"}:
            raise ValueError("the five provisional calibrations must be registered")
        for row in experiments:
            missing = set(schema["required_protocol_fields"]) - row.keys()
            if missing or row["lesson_ids"] or row["status"] not in schema["allowed_protocol_status"]:
                raise ValueError(f"invalid provisional experiment {row['id']}")
            if any(manifests.get(key) != value for key, value in row["datasets"].items()):
                raise ValueError(f"unresolved dataset version for {row['id']}")

        snippets = load(SNIPPET_REGISTER)["snippets"]
        unique_ids(snippets, r"lst-cal-[a-z0-9-]+")
        for row in snippets:
            if row["lesson_id"] is not None or not set(row["candidate_lesson_ids"]) <= lessons:
                raise ValueError(f"invalid provisional snippet mapping {row['id']}")
            snippet_code(row)
            if row.get("companion_notebook"):
                local_file(row["companion_notebook"])
            if not row.get("expected_stdout") or not row.get("test"):
                raise ValueError(f"missing executable checks for {row['id']}")

        figures = load(FIGURE_REGISTER)["figures"]
        unique_ids(figures, r"fig-cal-06-[a-z0-9-]+")
        experiment_ids = {row["id"] for row in experiments}
        for row in figures:
            local_file(row["generation_source"])
            if (row["lesson_id"] is not None or row["experiment_id"] not in experiment_ids
                    or not set(row["dataset_ids"]) <= dataset_ids
                    or not set(row["candidate_lesson_ids"]) <= lessons
                    or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", row["artifact_stem"])
                    or len(row["formats"]) != 2 or set(row["formats"]) != {"png", "svg"}
                    or not row["alt"] or not row["caption"] or not row["units"]):
                raise ValueError(f"invalid provisional figure {row['id']}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return [str(exc)], []
    return [], []


def execute() -> tuple[int, int]:
    import nbformat
    from nbclient import NotebookClient

    snippets = load(SNIPPET_REGISTER)["snippets"]
    notebooks = set()
    for row in snippets:
        result = subprocess.run(
            [sys.executable, "-c", snippet_code(row)], cwd=ROOT, check=True,
            capture_output=True, encoding="utf-8", timeout=15,
        )
        if result.stdout.splitlines() != row["expected_stdout"]:
            raise ValueError(f"stdout differs for {row['id']}: {result.stdout!r}")
        if row.get("companion_notebook"):
            notebooks.add(row["companion_notebook"])
    for relative in sorted(notebooks):
        notebook = nbformat.read(local_file(relative), as_version=4)
        if any(cell.get("outputs") or cell.get("execution_count") is not None for cell in notebook.cells):
            raise ValueError(f"clear saved outputs before validating {relative}")
        NotebookClient(
            notebook, timeout=30, kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        ).execute()
    return len(snippets), len(notebooks)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="run snippets and a fresh notebook kernel")
    args = parser.parse_args()
    errors, warnings = validate()
    if not errors and args.execute:
        snippets, notebooks = execute()
        print(f"Verified stdout for {snippets} snippets. Executed {notebooks} fresh notebook kernel(s).")
    return print_result("laboratory", errors, warnings)


if __name__ == "__main__":
    raise SystemExit(main())
