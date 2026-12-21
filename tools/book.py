"""What every tool needs to know about the book's layout: where the
chapters are, and how to find the listings inside them.

A *listing* is a fenced code block whose first line is a path comment,
`# name.py` (or `# name.R`). A later block whose first line is
`# name.py (continued)` adds to the same file, so prose can sit
between the parts of one program. Each listing keeps a map from its
file's lines back to the chapter's lines, so a tool that changes the
file (filling `#:` output markers) can write the change back into the
chapter.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / "Chapters"
EXAMPLES = ROOT / "Examples"
BUILD = ROOT / "build"
DATA = Path(__file__).resolve().parent / "data"

LISTING_WIDTH = 70
FENCE = re.compile(r"^(```+|~~~+)\s*([\w+-]*)")
PATH_LINE = re.compile(
    r"^#\s+(?P<path>[\w./-]+\.(?:py|R|r))(?P<cont>\s+\(continued\))?\s*$"
)
CHAPTER_FILE = re.compile(r"^(?P<num>\d{2}|[A-Z])_(?P<rest>.+)\.md$")


@dataclass
class Listing:
    chapter: Path
    path: str  # relative path inside the chapter's Examples folder
    lines: list[str] = field(default_factory=list)
    # line_map[i] is the 0-based chapter line of self.lines[i]
    line_map: list[int] = field(default_factory=list)
    first_line: int = 0  # chapter line of the first block's path line

    @property
    def language(self) -> str:
        return "r" if self.path.lower().endswith(".r") else "python"

    @property
    def text(self) -> str:
        return "\n".join(self.lines) + "\n"

    @property
    def where(self) -> str:
        return f"{self.chapter.name}:{self.first_line + 1}"


def chapters(selector: str | None = None) -> list[Path]:
    """Chapter files in reading order, optionally only those whose
    number or name starts with `selector` ("09", "9", "A")."""
    files = sorted(
        p for p in CHAPTERS.glob("*.md") if CHAPTER_FILE.match(p.name)
    )
    if selector is None:
        return files
    want = selector.zfill(2) if selector.isdigit() else selector
    picked = [p for p in files if p.name.startswith(want)]
    if not picked:
        raise SystemExit(f"no chapter matches {selector!r}")
    return picked


def example_dir(chapter: Path) -> str:
    return chapter.stem


def fenced_blocks(text: str) -> list[tuple[int, str, list[str]]]:
    """(chapter line of the opening fence, info string, body lines)."""
    blocks = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, info = m.group(1), m.group(2)
        body: list[str] = []
        j = i + 1
        while j < len(lines) and not lines[j].startswith(fence):
            body.append(lines[j])
            j += 1
        blocks.append((i, info, body))
        i = j + 1
    return blocks


class ListingError(Exception):
    pass


def listings(chapter: Path) -> list[Listing]:
    text = chapter.read_text(encoding="utf-8")
    found: dict[str, Listing] = {}
    for start, _info, body in fenced_blocks(text):
        if not body:
            continue
        m = PATH_LINE.match(body[0])
        if not m:
            continue
        path, continued = m["path"], bool(m["cont"])
        first_code_line = start + 1  # the path line itself
        if continued:
            if path not in found:
                raise ListingError(
                    f"{chapter.name}:{start + 1}: '# {path} (continued)' "
                    "has no earlier block for that file"
                )
            listing = found[path]
            listing.lines.append("")
            listing.line_map.append(-1)
            listing.lines += body[1:]
            listing.line_map += range(
                first_code_line + 1, first_code_line + len(body)
            )
            continue
        if path in found:
            raise ListingError(
                f"{chapter.name}:{start + 1}: a second block starts "
                f"{path}; mark it '(continued)' or rename it"
            )
        found[path] = Listing(
            chapter,
            path,
            list(body),
            list(range(first_code_line, first_code_line + len(body))),
            first_code_line,
        )
    return list(found.values())


def all_listings(selector: str | None = None) -> list[Listing]:
    out: list[Listing] = []
    for chapter in chapters(selector):
        out += listings(chapter)
    return out


def norun() -> dict[str, str]:
    """Listings that the build doesn't run: {path: reason}."""
    path = DATA / "norun.txt"
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        name, _, reason = line.partition(" ")
        out[name] = reason.strip()
    return out
