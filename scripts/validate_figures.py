"""Check figure identifiers, captions, alt text and source assets."""

import re

from manuscript_source import ATTRIBUTE_ID, parts, relative, resolve_local, scopes
from validation_common import ROOT, print_result


IMAGE = re.compile(r"""!\[([^\]\n]*)\]\(\s*(<[^>\n]+>|[^\s()]+)(?:\s+"[^"\n]*")?\s*\)\s*(\{[^}\n]*\})?""")
ALT = re.compile(r"""(?:\s|\{)fig-alt=(?:"([^"]+)"|'([^']+)')""")


def inspect(source: str, owner) -> list[str]:
    errors = []
    _, prose, fences = parts(source)
    location = relative(owner)
    for caption, url, attributes in IMAGE.findall(prose):
        resolved = resolve_local(owner, url)
        if resolved is not None:
            target, _ = resolved
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f"{location}: missing figure file {url}")
        labels = ATTRIBUTE_ID.findall(attributes)
        if not any(label.startswith("fig-") for label in labels):
            errors.append(f"{location}: figure {url} lacks a stable fig- identifier")
        if not caption.strip():
            errors.append(f"{location}: figure {url} lacks a caption")
        match = ALT.search(attributes)
        if not match or not (match.group(1) or match.group(2)).strip():
            errors.append(f"{location}: figure {url} lacks fig-alt text")
    for cell in fences:
        options = cell.options
        label = options.get("label", "")
        if label.startswith("fig-") or options.keys() & {"fig-cap", "fig-alt"}:
            if not label.startswith("fig-") or not options.get("fig-cap") or not options.get("fig-alt"):
                errors.append(f"{location}:{cell.line}: computed figure needs fig- label, fig-cap and fig-alt")
    return errors


def validate() -> tuple[list[str], list[str]]:
    return [
        error for group in scopes() for path in group
        for error in inspect(path.read_text(encoding="utf-8"), path)
    ], []


if __name__ == "__main__":
    raise SystemExit(print_result("figures", *validate()))
