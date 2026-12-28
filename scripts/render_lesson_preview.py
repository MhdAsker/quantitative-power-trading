"""Assemble the active lesson and approved context in an ignored Quarto preview."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import mkdtemp

from lesson_workflow import authorization_errors, batch_scope, fingerprint, inventory
from manuscript_source import split_frontmatter
from validation_common import ROOT, load_curriculum, load_progress, section_status
from validate_manuscript import validate


def build_preview(root: Path, progress: dict, curriculum: dict, source: str) -> Path:
    active = progress.get("active_section")
    errors = authorization_errors(progress, curriculum, source, active)
    if errors:
        raise ValueError(" | ".join(errors))
    if section_status(progress, active) not in {"drafting", "in_review", "revising", "ready_for_approval"}:
        raise ValueError("the active lesson does not have a renderable workflow state")
    batch = batch_scope(progress, inventory(curriculum))
    reviewed_predecessors = {
        key for key in batch[:batch.index(active)] if section_status(progress, key) == "batch_review"
    } if active in batch else set()
    overrides = progress["section_overrides"]
    allowed_assets = ("manuscript/figures", "companion", "data/synthetic", "data/samples")
    assets = {"styles/textbook.scss", "references/references.bib"}
    documents = {}
    source_hashes = {}
    parts = []
    for part in curriculum["parts"]:
        chapters = []
        for chapter in part["chapters"]:
            bodies = []
            kernel = None
            for lesson in chapter["lessons"]:
                key = lesson["id"]
                if key != active and key not in reviewed_predecessors and section_status(progress, key) != "approved":
                    continue
                record = overrides[key]
                manuscript = (root / record["manuscript"]).resolve()
                if manuscript.parent != root / "manuscript" / "chapters":
                    raise ValueError(f"{key}: manuscript path is outside the canonical source folder")
                raw = manuscript.read_text(encoding="utf-8")
                metadata, body = split_frontmatter(raw)
                if metadata.get("lesson-id") != key:
                    raise ValueError(f"{key}: preview source has the wrong lesson identity")
                if lesson_kernel := metadata.get("jupyter"):
                    if kernel and lesson_kernel != kernel:
                        raise ValueError(f"{chapter['id']}: preview has conflicting kernel declarations")
                    kernel = lesson_kernel
                source_hashes[key] = fingerprint(raw)
                if key in reviewed_predecessors and source_hashes[key] != record["reviewed_revision"]["manuscript_sha256"]:
                    raise ValueError(f"{key}: batch preview predecessor has changed after review")
                bodies.append(body.strip())
                for relative in record.get("preview_assets", []):
                    target = (root / relative).resolve()
                    if not any(target.is_relative_to(root / directory) for directory in allowed_assets):
                        raise ValueError(f"asset outside permitted preview inputs: {relative}")
                    if not target.is_file() or target.suffix.lower() not in {
                        ".png", ".jpg", ".jpeg", ".svg", ".pdf", ".csv", ".json", ".ipynb", ".py", ".md"
                    }:
                        raise ValueError(f"unsupported or missing preview asset: {relative}")
                    assets.add(target.relative_to(root).as_posix())
            if bodies:
                relative = f"manuscript/chapters/preview-{chapter['id'].lower().replace('.', '-')}.qmd"
                header = f"title: {json.dumps(chapter['title'], ensure_ascii=False)}\n"
                if kernel:
                    header += f"jupyter: {json.dumps(kernel)}\n"
                documents[relative] = "---\n" + header + "---\n\n" + "\n\n".join(bodies) + "\n"
                chapters.append(relative)
        if chapters:
            parts.append({"part": part["title"], "chapters": chapters})
    documents["index.qmd"] = "# Editorial preview {.unnumbered}\n\nPrivate author review build.\n"
    documents["references.qmd"] = "# References {.unnumbered}\n\n::: {#refs}\n:::\n"
    config = {
        "project": {"type": "book", "output-dir": "_preview", "render": list(documents)},
        "book": {"title": "Quantitative Power Trading", "subtitle": f"Editorial preview · {active}",
                 "chapters": ["index.qmd", *parts, "references.qmd"]},
        "bibliography": "references/references.bib", "link-citations": True,
        "cite-method": "citeproc", "crossref": {"chapters": True},
        "execute": {"freeze": False, "error": False},
        "format": {"html": {"theme": ["default", "styles/textbook.scss"], "toc": True,
                            "html-math-method": "mathjax", "number-sections": True, "code-overflow": "wrap"}},
    }
    archive = root / "artifacts" / "lesson-previews"
    archive.mkdir(parents=True, exist_ok=True)
    preview = Path(mkdtemp(prefix=active.lower().replace(".", "-") + "-", dir=archive))
    for relative in assets:
        destination = preview / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / relative, destination)
    for relative, content in documents.items():
        destination = preview / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8", newline="\n")
    (preview / "_quarto.yml").write_text(json.dumps(config, indent=2, ensure_ascii=False), encoding="utf-8")
    (preview / "preview-sources.json").write_text(json.dumps(source_hashes, indent=2), encoding="utf-8")
    return preview


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quarto", default="quarto", help="path to the local Quarto executable")
    args = parser.parse_args()
    errors, warnings = validate()
    for warning in warnings:
        print(f"Warning: {warning}")
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    try:
        preview = build_preview(ROOT, load_progress(), load_curriculum(),
                                (ROOT / "CURRICULUM.yaml").read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"{exc}\n")
    try:
        result = subprocess.run([args.quarto, "render", str(preview), "--to", "html"], cwd=ROOT, timeout=180)
    except (OSError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"Quarto preview unavailable: {exc}\n")
    if result.returncode:
        return result.returncode
    index = preview / "_preview" / "index.html"
    if not index.is_file():
        parser.exit(1, f"Quarto did not produce the preview index: {index}\n")
    print(f"Editorial preview build: {index}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
