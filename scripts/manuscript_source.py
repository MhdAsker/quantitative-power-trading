"""Read the documented Quarto source conventions without a YAML dependency."""

from dataclasses import dataclass
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from validation_common import ROOT


CALIBRATION = Path("editorial/calibration-samples")
PREFIX = r"(?:sec|eq|fig|tbl|lst|thm|lem|cor|prp|def|exm|exr)"
LABEL = rf"{PREFIX}-[a-z0-9]+(?:-[a-z0-9]+)*"
REFERENCE = re.compile(rf"(?<![\w@\\])@({LABEL})(?![\w-])")
ATTRIBUTE_ID = re.compile(r"\{(?:[^{}\n]*?\s)?#([A-Za-z][\w.-]*)(?=[\s}])")
HEADING = re.compile(r"^(#{1,6})[ \t]+(.+)$", re.MULTILINE)
LINK = re.compile(r"""(?<!!)\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^ \t\n()]+)(?:\s+"[^"\n]*")?\s*\)""")
FENCE = re.compile(r"^ {0,3}([`~]{3,})([^\n]*)$")
INLINE_CODE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")


@dataclass(frozen=True)
class Fence:
    line: int
    info: str
    body: str

    @property
    def options(self) -> dict[str, str]:
        return {
            key: scalar(value) for key, value in
            re.findall(r"(?m)^\s*#\|\s*([\w-]+):\s*(.*?)\s*$", self.body)
        }

    @property
    def language(self) -> str:
        return self.info[1:-1].lower() if re.fullmatch(r"\{[\w+-]+\}", self.info) else ""

    @property
    def code(self) -> str:
        return "\n".join(line for line in self.body.splitlines() if not line.lstrip().startswith("#|"))


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", text, re.DOTALL)
    if not match:
        return {}, text
    values = re.findall(r"(?m)^([\w-]+):[ \t]*([^\n]*)$", match.group(1))
    return {key: scalar(value) for key, value in values}, "\n" * match.group(0).count("\n") + text[match.end():]


def parts(text: str) -> tuple[dict[str, str], str, list[Fence]]:
    metadata, body = split_frontmatter(text)
    body = re.sub(r"<!--.*?-->", lambda match: "\n" * match.group().count("\n"), body, flags=re.DOTALL)
    prose: list[str] = []
    fences: list[Fence] = []
    opening = ""
    for line_no, line in enumerate(body.splitlines(), 1):
        match = FENCE.fullmatch(line)
        mark = match.group(1) if match and len(set(match.group(1))) == 1 else ""
        if opening:
            if mark.startswith(opening) and not match.group(2).strip():
                fences.append(Fence(start, info, "\n".join(code)))
                opening = ""
            else:
                code.append(line)
        elif mark:
            opening, start, info, code = mark, line_no, match.group(2).strip(), []
        else:
            prose.append(line)
            continue
        prose.append("")
    if opening:
        fences.append(Fence(start, info, "\n".join(code)))
    return metadata, "\n".join(prose), fences


def scopes() -> tuple[list[Path], list[Path]]:
    book = sorted(ROOT.glob("*.qmd")) + sorted((ROOT / "manuscript").rglob("*.qmd"))
    calibration = sorted((ROOT / CALIBRATION).glob("*.qmd"))
    return book, calibration


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def resolve_local(owner: Path, url: str) -> tuple[Path, str] | None:
    url = url.strip("<>")
    # Protocol-relative links and explicit URL schemes are external.
    split = urlsplit(url)
    if split.scheme or split.netloc:
        return None
    name = unquote(split.path)
    target = owner if not name else (owner.parent / name).resolve()
    return target, unquote(split.fragment)
