"""Flag mechanical style patterns for editorial inspection."""

from collections import Counter, defaultdict
import re

from manuscript_source import INLINE_CODE, parts, relative, scopes
from validation_common import print_result


PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|LOREM IPSUM)\b", re.I)
BOILERPLATE = re.compile(
    r"\b(?:today.s rapidly evolving energy landscape|delve into|game.changer|"
    r"plays a crucial role|unlocks the power of|in this comprehensive guide)\b", re.I
)


def validate() -> tuple[list[str], list[str]]:
    warnings = []
    openings = defaultdict(list)
    for group in scopes():
        for path in group:
            name = relative(path)
            _, prose, _ = parts(path.read_text(encoding="utf-8"))
            prose = INLINE_CODE.sub("", prose)
            if PLACEHOLDER.search(prose):
                warnings.append(f"{name}: placeholder text requires disposition")
            phrases = Counter(match.lower() for match in BOILERPLATE.findall(prose))
            for phrase, count in sorted(phrases.items()):
                warnings.append(f"{name}: check boilerplate phrase '{phrase}' ({count} uses)")
            visible_lines = [line for line in prose.splitlines() if line.strip()]
            count = sum(bool(re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", line)) for line in visible_lines)
            if count >= 12 and count / len(visible_lines) > 0.35:
                warnings.append(f"{name}: check heavy list usage against the lesson's purpose")
            opening = next((
                re.sub(r"\s+", " ", block.strip()).casefold()
                for block in re.split(r"\n\s*\n", prose)
                if re.match(r"[A-Za-z]", block.strip()) and len(block.split()) >= 12
            ), "")
            if opening:
                openings[opening].append(name)
    for repeated in openings.values():
        if len(repeated) > 1:
            warnings.append(f"repeated opening paragraph in {', '.join(repeated)}")
    return [], warnings


if __name__ == "__main__":
    raise SystemExit(print_result("manuscript style", *validate()))
