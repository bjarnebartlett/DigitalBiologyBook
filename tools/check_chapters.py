"""Lint the chapters for the faults that are cheap to find by machine.

    uv run tip lint          # every chapter
    uv run tip lint 09       # one chapter

Each line of output is `file:line: [check] message`. The checks:

- headings   one H1 per chapter, first; no skipped levels (## to ####);
             no bold, emoji, or "Chapter I A" labels in headings
- leftovers  Google Docs escapes, bold-only lines standing in for
             headings, embedded base64 images, drafting preambles,
             and chat leftovers ("Would you like...", "CopyEdit")
- listings   listing lines wider than the PDF allows (70 columns)
- cites      every [@key] is in references.bib
- images     every linked image file exists
- banned     phrases from tools/data/banned_phrases.txt
- spacing    trailing whitespace

A check that a chapter should skip for now goes in
tools/data/lint_skips.txt as `<chapter number> <check>` with a reason,
so the skip is visible and dated rather than silent.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from tools.book import (
    DATA,
    LISTING_WIDTH,
    ROOT,
    ListingError,
    chapters,
    listings,
)

ATX = re.compile(r"^(#{1,6})\s+(.*)$")
EMOJI = re.compile("[\U0001f000-\U0001faff\u2600-\u27bf\u2b00-\u2bff]")
ESCAPE = re.compile(r"(?<!\\)\\[=\-+.:!()&_#'\"{}%@,;?/^]")
BOLD_LINE = re.compile(r"^\*\*[^*].*[^:]\*\*\s*$")
CHAT = re.compile(
    r"\b(?:Would you like (?:me|this)|Let me know if you|CopyEdit|"
    r"Suggested Emojis|I can (?:also )?(?:generate|prepare|create) a|"
    r"As an AI\b|Claude (?:returned|finished)|seed prompt)",
    re.I,
)
CITE = re.compile(r"\[@([\w:.\-]+)")
BIB_KEY = re.compile(r"^@\w+\s*\{\s*([^,\s]+)\s*,", re.M)
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
LABEL = re.compile(r"^Chapter\s+[IVX\d]+\s*[A-F]?\s*[:.]", re.I)


def load_list(name: str) -> list[str]:
    path = DATA / name
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.append(line)
    return out


def skips() -> set[tuple[str, str]]:
    out = set()
    for line in load_list("lint_skips.txt"):
        parts = line.split()
        if len(parts) >= 2:
            out.add((parts[0].zfill(2), parts[1]))
    return out


def prose_lines(text: str) -> list[tuple[int, str, bool]]:
    """(0-based line, text, inside code or math)."""
    out = []
    in_fence = in_math = False
    for i, line in enumerate(text.split("\n")):
        s = line.strip()
        if s.startswith(("```", "~~~")) and not in_math:
            in_fence = not in_fence
            out.append((i, line, True))
            continue
        if s == "$$" and not in_fence:
            in_math = not in_math
            out.append((i, line, True))
            continue
        out.append((i, line, in_fence or in_math))
    return out


def check_headings(
    lines: list[tuple[int, str, bool]],
) -> list[tuple[int, str]]:
    found = []
    prev = 0
    h1s = 0
    for i, line, code in lines:
        if code:
            continue
        m = ATX.match(line)
        if not m:
            continue
        level, title = len(m.group(1)), m.group(2)
        if level == 1:
            h1s += 1
            if prev:
                found.append((i, "the H1 title must be the first heading"))
        elif prev and level > prev + 1:
            found.append((i, f"heading jumps from level {prev} to {level}"))
        if "**" in title or "__" in title:
            found.append((i, "bold inside a heading"))
        if EMOJI.search(title):
            found.append((i, "emoji in a heading"))
        if LABEL.match(title):
            found.append((i, "old 'Chapter I A' label in a heading"))
        prev = level
    if h1s != 1:
        found.append((0, f"chapter has {h1s} H1 headings; it needs one"))
    return found


def check_leftovers(
    lines: list[tuple[int, str, bool]],
) -> list[tuple[int, str]]:
    found = []
    for i, line, code in lines:
        if "data:image/" in line:
            found.append(
                (i, "embedded base64 image: save it under resources/images/")
            )
        if code:
            continue
        body = re.sub(r"`[^`]*`", "", line)
        body = re.sub(r"^\s*(\\[#+\-]|\d+\\\.)", "", body)
        if ESCAPE.search(body):
            found.append(
                (i, "Google Docs escape (run `uv run tip normalize`)")
            )
        if BOLD_LINE.match(line):
            found.append(
                (
                    i,
                    "bold-only line: a heading, or a lead-in that "
                    "needs a colon",
                )
            )
        if EMOJI.search(line):
            found.append((i, "emoji in prose"))
        if CHAT.search(line):
            found.append((i, "chat or drafting leftover"))
        if re.search(r"\\\*\\\*\\\*|^\*\*\*$", line.strip()):
            found.append((i, "drafting separator (***)"))
    return found


def check_listings(chapter: Path) -> list[tuple[int, str]]:
    found = []
    try:
        for listing in listings(chapter):
            for line, where in zip(
                listing.lines, listing.line_map, strict=True
            ):
                if where >= 0 and len(line) > LISTING_WIDTH:
                    found.append(
                        (
                            where,
                            f"{listing.path}: {len(line)} columns, "
                            f"limit {LISTING_WIDTH}",
                        )
                    )
    except ListingError as e:
        found.append((0, str(e)))
    return found


def check_cites(
    lines: list[tuple[int, str, bool]], keys: set[str]
) -> list[tuple[int, str]]:
    return [
        (i, f"[@{key}] is not in references.bib")
        for i, line, code in lines
        if not code
        for key in CITE.findall(line)
        if key not in keys
    ]


def check_images(
    chapter: Path, lines: list[tuple[int, str, bool]]
) -> list[tuple[int, str]]:
    found = []
    for i, line, code in lines:
        if code:
            continue
        for ref in IMAGE.findall(line):
            if ref.startswith(("http://", "https://", "data:")):
                continue
            if not (chapter.parent / ref).exists():
                found.append((i, f"image not found: {ref}"))
    return found


def check_banned(
    lines: list[tuple[int, str, bool]], phrases: list[str]
) -> list[tuple[int, str]]:
    pats = [(p, re.compile(rf"\b{re.escape(p)}\b", re.I)) for p in phrases]
    return [
        (i, f"banned phrase: {p!r}")
        for i, line, code in lines
        if not code
        for p, pat in pats
        if pat.search(line)
    ]


def check_spacing(lines: list[tuple[int, str, bool]]) -> list[tuple[int, str]]:
    return [
        (i, "trailing whitespace")
        for i, line, _ in lines
        if line != line.rstrip()
    ]


def lint(
    chapter: Path, keys: set[str], phrases: list[str]
) -> list[tuple[str, int, str]]:
    text = chapter.read_text(encoding="utf-8")
    lines = prose_lines(text)
    results: dict[str, list[tuple[int, str]]] = {
        "headings": check_headings(lines),
        "leftovers": check_leftovers(lines),
        "listings": check_listings(chapter),
        "cites": check_cites(lines, keys),
        "images": check_images(chapter, lines),
        "banned": check_banned(lines, phrases),
        "spacing": check_spacing(lines),
    }
    skipped = skips()
    num = chapter.name.split("_", 1)[0]
    return [
        (name, i, msg)
        for name, found in results.items()
        if (num, name) not in skipped
        for i, msg in found
    ]


def bib_keys() -> set[str]:
    bib = ROOT / "references.bib"
    if not bib.exists():
        return set()
    return set(BIB_KEY.findall(bib.read_text(encoding="utf-8")))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("chapter", nargs="?", help="e.g. 09; default all")
    ap.add_argument("--summary", action="store_true", help="counts only")
    args = ap.parse_args(argv)
    keys, phrases = bib_keys(), load_list("banned_phrases.txt")
    total = 0
    for chapter in chapters(args.chapter):
        found = lint(chapter, keys, phrases)
        total += len(found)
        if args.summary:
            counts: dict[str, int] = {}
            for name, _, _ in found:
                counts[name] = counts.get(name, 0) + 1
            shown = ", ".join(f"{k} {v}" for k, v in counts.items()) or "clean"
            print(f"{chapter.name}: {shown}")
            continue
        for name, i, msg in found:
            print(f"Chapters/{chapter.name}:{i + 1}: [{name}] {msg}")
    print(f"{total} problems")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
