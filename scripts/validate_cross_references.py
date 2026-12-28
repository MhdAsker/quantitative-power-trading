"""Check Quarto reference targets and local manuscript links."""

from collections import Counter
import re

from manuscript_source import ATTRIBUTE_ID, HEADING, INLINE_CODE, LINK, REFERENCE, parts, relative, resolve_local, scopes
from validation_common import ROOT, print_result


def collect(source: str) -> tuple[list[str], str]:
    _, prose, fences = parts(source)
    prose = INLINE_CODE.sub("", prose)
    labels = ATTRIBUTE_ID.findall(prose)
    for cell in fences:
        labels.extend(ATTRIBUTE_ID.findall(cell.info))
        if label := cell.options.get("label"):
            labels.append(label)
    return labels, prose


def anchors(path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    labels, prose = collect(text)
    for _, title in HEADING.findall(prose):
        if ATTRIBUTE_ID.search(title):
            continue
        words = re.sub(r"[^\w .-]", "", title).strip().lower()
        labels.append(re.sub(r"\s+", "-", words))
    labels.extend(re.findall(r"""<a\b[^>]*(?:id|name)=["']([^"']+)["']""", prose))
    return set(labels)


def validate_scope(paths) -> list[str]:
    errors = []
    documents = {path: collect(path.read_text(encoding="utf-8")) for path in paths}
    counts = Counter(label for labels, _ in documents.values() for label in labels)
    for label, count in sorted(counts.items()):
        if count > 1:
            errors.append(f"duplicate document identifier #{label}")
    for path, (_, prose) in documents.items():
        location = relative(path)
        for label in sorted(set(REFERENCE.findall(prose)) - counts.keys()):
            errors.append(f"{location}: unresolved Quarto reference @{label}")
        for url in set(LINK.findall(prose)):
            resolved = resolve_local(path, url)
            if resolved is None:
                continue
            target, fragment = resolved
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{location}: broken local link {url}")
            elif target.suffix.lower() == ".qmd" and target not in documents:
                errors.append(f"{location}: linked Quarto file is outside this render scope: {url}")
            elif fragment and target.is_file() and target.suffix.lower() in {".qmd", ".md"}:
                if fragment not in anchors(target):
                    errors.append(f"{location}: broken local fragment {url}")
    return errors


def validate() -> tuple[list[str], list[str]]:
    return [error for group in scopes() for error in validate_scope(group)], []


if __name__ == "__main__":
    raise SystemExit(print_result("cross references", *validate()))
