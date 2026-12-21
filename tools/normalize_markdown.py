"""Normalize a chapter exported from Google Docs (or pasted from a chat)
into the book's Markdown house format.

Google Docs' "Download as Markdown" escapes almost every punctuation
mark, wraps headings in bold, puts a blank line between list items,
writes equations as bare lines, and embeds images as base64. Chat
exports add "CopyEdit" labels and emoji headings. This tool fixes the
mechanical part of all that, the same way every time:

- headings lose their bold, emoji, and "Chapter I A:" labels;
- a chapter with no Markdown headings gets them from its bold-only
  lines (module titles become `##`, other titles `###`, numbered
  subsections such as "2.1" become `####` under a numbered `###`);
- Google's backslash escapes are removed where Markdown doesn't need
  them;
- a line of LaTeX becomes a `$$` display-math block;
- a FASTA record written as prose becomes a fenced `text` block;
- `*` bullets become `-`, lists lose the blank lines between items,
  and trailing spaces and runs of blank lines go;
- an embedded base64 image is written to `resources/images/` and
  linked by path;
- a drafting preamble (the seed prompt and Claude's reply, set off by
  `***` lines) is cut from the chapter and returned separately.

Anything it cannot fix safely (broken equations, chat leftovers, merged
lecture modules) is left for `tools/check_chapters.py` to report.

Run it through the task runner:

    uv run tip normalize Chapters/08_Bioinformatics--Biological_Databases.md

Running it again on its own output changes nothing.
"""

from __future__ import annotations

import argparse
import base64
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Punctuation that Google escapes but Markdown never needs escaped in
# running text. Kept escaped: * [ ] < > | ~ $ ` and backslash, which
# can start emphasis, links, HTML, tables, subscripts, or math.
SAFE_UNESCAPE = "=-+.:!()&_#'\"{}%@,;?/^"

EMOJI = re.compile(
    "["
    "\U0001f000-\U0001faff"  # pictographs, symbols, emoji
    "\u2600-\u27bf"  # misc symbols and dingbats
    "\u2b00-\u2bff"  # arrows and stars
    "\ufe0f\u200d"  # variation selector, zero-width joiner
    "]+"
)
ATX = re.compile(r"^(#{1,6})\s*(.*?)\s*#*\s*$")
BOLD_LINE = re.compile(r"^\*\*([^*].*?)\*\*\s*$")
LIST_ITEM = re.compile(r"^(\s*)([*+-]|\d+[.)])\s+")
BULLET_STAR = re.compile(r"^(\s*)\*(\s+)")
LATEX_CMD = re.compile(r"\\[A-Za-z]+")
CHAPTER_LABEL = re.compile(
    r"^(?:Chapter|Ch\.?)\s+[IVXLC\d]+\s*[A-Z]?\s*[:.\-–—]\s*", re.I
)
MODULE_TITLE = re.compile(
    r"^(?:Module|Section|Chapter|Lecture|Part)\s+\d+(?:[.\-]\d+)*\b"
    r"|^\d+-\d+:",
    re.I,
)
MODULE_OPENERS = re.compile(
    r"^(?:Introduction(?::.*)?$|Topics Covered$|"
    r"(?:Module|Chapter|Learning) Objectives$)",
    re.I,
)
MODULE_LABEL = re.compile(
    r"^(?:(?:Module|Section|Chapter|Lecture|Part)\s+)?\d+(?:[.\-]\d+)*\s*:\s*",
    re.I,
)
CLOSERS = re.compile(r"^(?:Conclusions?|Summary|Key Terms|Vocabulary)\b", re.I)
SINGLE_NUMBER = re.compile(r"^\d+\.\s")
DOUBLE_NUMBER = re.compile(r"^\d+\.\d+(?:\.\d+)*\s")
SEED_FENCE = re.compile(r"^(?:#\s*)?(?:\\\*){3}\s*$|^(?:#\s*)?\*{3}\s*$")
SEED_START = re.compile(r"\\\*\\\*\\\*|\*\*\\\*\\\*\\\*\*\*")
BYLINE = re.compile(
    r"^\*?Digital Biology\*?\s*·"
    r"|^(?:draft\s+)?[A-Z][a-z]{2} \d{1,2}, \d{4}\s*·\s*@"
)
DATA_IMAGE = re.compile(
    r"^\[(?P<id>[^\]]+)\]:\s*<?data:image/(?P<ext>png|jpe?g|gif|svg\+xml);"
    r"base64,(?P<data>[A-Za-z0-9+/=]+)>?\s*$"
)
FASTA_HEADER = re.compile(r"^\\?>\S")
SEQUENCE_LINE = re.compile(r"^(?:[A-Z*\-]+|[A-Za-z*\-]{20,})(?:\.\.\.)?$")


@dataclass
class Result:
    text: str
    seed: str = ""
    images: dict[str, bytes] = field(default_factory=dict)


def unescape(text: str, *, everything: bool = False) -> str:
    """Remove Google's backslash escapes.

    With `everything`, remove all of them (for LaTeX and code, where
    Markdown escaping doesn't apply).
    """
    if everything:
        return re.sub(r"\\([^A-Za-z0-9\s])", r"\1", text)
    # An escape at the start of a line keeps the line from turning
    # into a heading or a list item, so it stays.
    lead = re.match(r"^(\s*)(\\[#+\-]|\d+\\\.)", text)
    prefix = ""
    if lead:
        prefix, text = lead.group(0), text[lead.end() :]
    text = re.sub(r"\\([" + re.escape(SAFE_UNESCAPE) + r"])", r"\1", text)
    # A bracket pair is a link only when ( [ or : follows it, and a
    # > quotes only at the start of a line.
    text = re.sub(r"\\\[([^\]\n]*?)\\\](?![(\[:])", r"[\1]", text)
    text = re.sub(r"(?<=\S)\\>", ">", text)
    return prefix + text


def clean_heading_text(text: str) -> str:
    text = text.strip()
    while True:
        m = re.fullmatch(r"\*\*(.*)\*\*", text) or re.fullmatch(
            r"__(.*)__", text
        )
        if not m:
            break
        text = m.group(1).strip()
    text = text.replace("**", "")
    text = unescape(text, everything=True)
    text = EMOJI.sub("", text)
    return re.sub(r"\s{2,}", " ", text).strip()


def split_seed(lines: list[str]) -> tuple[list[str], list[str]]:
    """Cut a drafting preamble off the top of a chapter."""
    head = [ln for ln in lines[:6] if ln.strip() and ln.strip() != "#"]
    if not head or not SEED_START.search(head[0]):
        return [], lines
    for i in range(1, len(lines)):
        if SEED_FENCE.match(lines[i].strip()):
            return lines[: i + 1], lines[i + 1 :]
    return [], lines


def extract_images(
    lines: list[str], stem: str
) -> tuple[list[str], dict[str, bytes]]:
    images: dict[str, bytes] = {}
    paths: dict[str, str] = {}
    kept: list[str] = []
    for line in lines:
        m = DATA_IMAGE.match(line)
        if not m:
            kept.append(line)
            continue
        ext = m["ext"].replace("jpeg", "jpg").replace("svg+xml", "svg")
        name = f"{stem}--{len(images) + 1}.{ext}"
        images[name] = base64.b64decode(m["data"])
        paths[m["id"]] = f"../resources/images/{name}"
    if not paths:
        return lines, images
    out = []
    for line in kept:
        for ref, path in paths.items():
            line = line.replace(f"][{ref}]", f"]({path})")
        out.append(line)
    return out, images


def is_math_line(line: str) -> bool:
    s = line.strip()
    if not s or s.startswith(("|", "#", "```")) or "$$" in s:
        return False
    if LIST_ITEM.match(line):
        return False
    return bool(LATEX_CMD.search(unescape(s, everything=True)))


def promote_bold_headings(lines: list[str]) -> list[str]:
    """Turn bold-only lines into headings, for chapters that have none."""
    titles = [
        (i, clean_heading_text(m.group(1)))
        for i, ln in enumerate(lines)
        if (m := BOLD_LINE.match(ln)) and not m.group(1).rstrip().endswith(":")
    ]
    levels: dict[int, int] = {}
    numbered_parent = False
    for k, (i, title) in enumerate(titles):
        nxt = titles[k + 1][1] if k + 1 < len(titles) else ""
        closing = CLOSERS.match(title) or MODULE_OPENERS.match(title)
        if MODULE_TITLE.match(title) or (
            MODULE_OPENERS.match(nxt) and not closing
        ):
            levels[i] = 2
            numbered_parent = False
        elif DOUBLE_NUMBER.match(title) and numbered_parent:
            levels[i] = 4
        else:
            levels[i] = 3
            if SINGLE_NUMBER.match(title):
                numbered_parent = True
    title_at = dict(titles)
    out = []
    for i, line in enumerate(lines):
        if i in levels:
            text = title_at[i]
            if levels[i] == 2:
                # "Module 5-1: Profiles" was a lecture's number, not
                # the book's.
                text = MODULE_LABEL.sub("", text) or text
            out.append(f"{'#' * levels[i]} {text}")
        else:
            out.append(line)
    return out


def fence_fasta(lines: list[str]) -> list[str]:
    out: list[str] = []
    in_fence = False
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("```"):
            in_fence = not in_fence
        if in_fence or not FASTA_HEADER.match(lines[i]):
            out.append(lines[i])
            i += 1
            continue
        block = [unescape(lines[i], everything=True)]
        j = i + 1
        while j < len(lines):
            s = lines[j].strip()
            if not s:
                j += 1
                continue
            if SEQUENCE_LINE.match(s) or FASTA_HEADER.match(s):
                block.append(unescape(s, everything=True))
                j += 1
                continue
            break
        while j > i + 1 and not lines[j - 1].strip():
            j -= 1
        out += ["```text", *block, "```"]
        i = j
    return out


def tighten_lists(lines: list[str]) -> list[str]:
    out: list[str] = []
    for i, line in enumerate(lines):
        if (
            not line.strip()
            and out
            and LIST_ITEM.match(out[-1])
            and i + 1 < len(lines)
            and LIST_ITEM.match(lines[i + 1])
        ):
            continue
        out.append(line)
    return out


def normalize(text: str, stem: str = "chapter") -> Result:
    lines = text.replace("\r\n", "\n").split("\n")
    seed, lines = split_seed(lines)
    lines, images = extract_images(lines, stem)
    lines = [ln.rstrip() for ln in lines if not BYLINE.match(ln)]

    has_headings = any(
        ATX.match(ln) and ATX.match(ln).group(2) for ln in lines
    )
    if not has_headings:
        lines = promote_bold_headings(lines)

    lines = fence_fasta(lines)

    out: list[str] = []
    in_fence = in_math = False
    for line in lines:
        if line.lstrip().startswith("```") and not in_math:
            in_fence = not in_fence
            out.append(line)
            continue
        if line.strip() == "$$" and not in_fence:
            in_math = not in_math
            out.append(line)
            continue
        if in_fence or in_math:
            out.append(line)
            continue
        m = ATX.match(line)
        if m:
            title = clean_heading_text(m.group(2))
            if not title:
                continue
            if len(m.group(1)) == 1:
                title = CHAPTER_LABEL.sub("", title)
            out.append(f"{m.group(1)} {title}")
            continue
        if is_math_line(line):
            out += ["$$", unescape(line.strip(), everything=True), "$$"]
            continue
        line = BULLET_STAR.sub(r"\1-\2", line)
        if line.lstrip().startswith("|"):
            # Inside a table, \| is a literal bar and must stay.
            line = unescape(line.replace("\\|", "\x00")).replace("\x00", "\\|")
        else:
            line = unescape(line)
        out.append(line)

    out = tighten_lists(out)
    text = "\n".join(space_blocks(out))
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    return Result(text, "\n".join(seed).strip(), images)


def space_blocks(lines: list[str]) -> list[str]:
    """Put a blank line around each heading, math block and fence."""
    out: list[str] = []
    in_math = in_fence = False
    after_block = False
    for line in lines:
        opens = closes = False
        if line.lstrip().startswith("```") and not in_math:
            opens, closes = not in_fence, in_fence
            in_fence = not in_fence
        elif line == "$$" and not in_fence:
            opens, closes = not in_math, in_math
            in_math = not in_math
        heading = not in_fence and not in_math and line.startswith("#")
        if (opens or heading or after_block) and out and out[-1].strip():
            if line.strip():
                out.append("")
        out.append(line)
        after_block = closes or heading
    return out


def _show(path: Path) -> Path:
    try:
        return path.relative_to(ROOT)
    except ValueError:
        return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument(
        "--write",
        action="store_true",
        help="rewrite the files (default: report which would change)",
    )
    ap.add_argument(
        "--seed-dir",
        type=Path,
        default=ROOT / "source_material" / "drafting",
        help="where a cut drafting preamble is saved",
    )
    args = ap.parse_args(argv)
    changed = 0
    for path in args.files:
        original = path.read_text(encoding="utf-8")
        result = normalize(original, path.stem)
        if result.text == original and not result.seed:
            continue
        changed += 1
        if not args.write:
            print(f"would reformat {path}")
            continue
        path.write_text(result.text, encoding="utf-8")
        print(f"reformatted {path}")
        if result.seed:
            args.seed_dir.mkdir(parents=True, exist_ok=True)
            seed_file = args.seed_dir / f"{path.stem}--seed.md"
            seed_file.write_text(
                f"# Drafting notes for {path.name}\n\n"
                "Cut from the top of the chapter by "
                "`tools/normalize_markdown.py`.\n\n"
                f"{unescape(result.seed)}\n",
                encoding="utf-8",
            )
            print(f"  seed prompt -> {_show(seed_file)}")
        for name, data in result.images.items():
            img = ROOT / "resources" / "images" / name
            img.parent.mkdir(parents=True, exist_ok=True)
            img.write_bytes(data)
            print(f"  image -> {_show(img)}")
    if changed and not args.write:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
