"""Run every Python listing and compare what it prints with its `#:`
output markers, or fill the markers in from the run.

    uv run tip markers            # check every chapter
    uv run tip markers 09 --update  # fill chapter 9's markers

A marker block is a run of `#:` comment lines directly after the
top-level statement that printed them:

    print(f"{gc_fraction('ATGCGC'):.2f}")
    #: 0.67

A bare `#:` is a placeholder for the tool to fill. A statement that
prints with no marker block after it fails the check, so shown output
always comes from a real run. Listings named in tools/data/norun.txt
are skipped. Only top-level statements carry markers; output printed
inside a function shows up at the call.

Each listing runs in its own process, from a copy under
build/examples/, with Examples/utils on PYTHONPATH and a time limit.
"""

from __future__ import annotations

import argparse
import ast
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from tools.book import (
    BUILD,
    EXAMPLES,
    Listing,
    ListingError,
    all_listings,
    example_dir,
    norun,
)

MARKER = re.compile(r"^#:(?: (.*))?$")
SENTINEL = "\x1e<<marker>>\x1e"
TIMEOUT_S = 60


@dataclass
class Slot:
    """One top-level statement (or several sharing its last line)."""

    end: int  # 0-based index of the statement's last line
    markers: tuple[int, int] | None  # [start, stop) of its #: lines


@dataclass
class Outcome:
    listing: Listing
    ok: bool
    message: str = ""
    updates: list[tuple[int, int, list[str]]] | None = None
    unmarked: bool = False  # printed output with no #: block


def slots(source: str) -> list[Slot]:
    lines = source.split("\n")
    tree = ast.parse(source)
    ends = sorted(
        {stmt.end_lineno - 1 for stmt in tree.body if stmt.end_lineno}
    )
    out = []
    for end in ends:
        start = stop = end + 1
        while stop < len(lines) and MARKER.match(lines[stop]):
            stop += 1
        out.append(Slot(end, (start, stop) if stop > start else None))
    return out


def instrument(source: str, found: list[Slot]) -> str:
    lines = source.split("\n")
    out: list[str] = []
    ends = {s.end for s in found}
    for i, line in enumerate(lines):
        out.append(line)
        if i in ends:
            out.append(f"print({SENTINEL!r}, flush=True)")
    return "\n".join(out) + "\n"


def run(listing: Listing, workdir: Path) -> Outcome:
    source = listing.text
    try:
        found = slots(source)
    except SyntaxError as e:
        return Outcome(listing, False, f"syntax error: {e}")
    target = workdir / example_dir(listing.chapter) / listing.path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(instrument(source, found), encoding="utf-8")
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(
        [str(EXAMPLES / "utils"), str(target.parent)]
    )
    env["PYTHONHASHSEED"] = "0"
    try:
        proc = subprocess.run(
            [sys.executable, target.name],
            cwd=target.parent,
            env=env,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        return Outcome(
            listing,
            False,
            f"ran longer than {TIMEOUT_S} s: speed it up or add it "
            "to tools/data/norun.txt with a reason",
        )
    if proc.returncode != 0:
        tail = proc.stderr.strip().splitlines()[-5:]
        return Outcome(listing, False, "raised:\n    " + "\n    ".join(tail))
    chunks = proc.stdout.split(SENTINEL + "\n")
    return compare(listing, found, chunks[: len(found)])


def render(output: str) -> list[str]:
    lines = output.rstrip("\n").split("\n") if output.strip() else []
    return [f"#: {ln}".rstrip() for ln in lines]


def compare(listing: Listing, found: list[Slot], chunks: list[str]) -> Outcome:
    lines = listing.lines
    problems: list[str] = []
    updates: list[tuple[int, int, list[str]]] = []
    unmarked = False
    for slot, output in zip(found, chunks, strict=True):
        want = render(output)
        if slot.markers is None:
            if want:
                unmarked = True
                problems.append(
                    f"line {slot.end + 1} prints but has no #: block after it"
                )
            continue
        start, stop = slot.markers
        have = [ln.rstrip() for ln in lines[start:stop]]
        if have == want:
            continue
        problems.append(
            f"line {start + 1}: markers {have} but the run printed {want}"
        )
        updates.append((start, stop, want))
    if not problems:
        return Outcome(listing, True)
    return Outcome(listing, False, "\n    ".join(problems), updates, unmarked)


def apply_updates(outcomes: list[Outcome]) -> int:
    """Write corrected marker blocks back into the chapters."""
    by_chapter: dict[Path, list[tuple[int, int, list[str]]]] = {}
    for oc in outcomes:
        for start, stop, want in oc.updates or []:
            lm = oc.listing.line_map
            if lm[start] < 0:
                continue
            # The marker block's chapter lines are contiguous.
            first = lm[start]
            last = lm[stop - 1] + 1 if stop > start else first
            by_chapter.setdefault(oc.listing.chapter, []).append(
                (first, last, want)
            )
    for chapter, edits in by_chapter.items():
        text = chapter.read_text(encoding="utf-8").split("\n")
        for first, last, want in sorted(edits, reverse=True):
            text[first:last] = want
        chapter.write_text("\n".join(text), encoding="utf-8")
    return sum(len(e) for e in by_chapter.values())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("chapter", nargs="?", help="e.g. 09; default all")
    ap.add_argument("--update", action="store_true")
    ap.add_argument("--workdir", type=Path, default=BUILD / "run")
    args = ap.parse_args(argv)
    try:
        todo = all_listings(args.chapter)
    except ListingError as e:
        print(e, file=sys.stderr)
        return 1
    skip = norun()
    outcomes: list[Outcome] = []
    skipped = 0
    for listing in todo:
        key = f"{example_dir(listing.chapter)}/{listing.path}"
        if listing.language != "python" or key in skip:
            skipped += 1
            continue
        outcomes.append(run(listing, args.workdir))
    failed = [oc for oc in outcomes if not oc.ok]
    if args.update:
        n = apply_updates(failed)
        if n:
            print(f"updated {n} marker blocks; check `git diff Chapters/`")
        failed = [oc for oc in failed if oc.unmarked or not oc.updates]
    for oc in failed:
        print(f"FAIL {oc.listing.where} {oc.listing.path}\n    {oc.message}")
    print(
        f"{len(outcomes)} run, {len(failed)} failed, {skipped} skipped "
        "(norun.txt or not Python)"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
