"""Write every listing in Chapters/ to its own file, or check that the
committed copies still match.

    uv run tip sync                  # rewrite Examples/ from Chapters/
    uv run tip extract --check       # fail if Examples/ has drifted
    uv run tip extract -o build/examples

Examples/ is generated: edit the code in the chapter, then sync. A
file in Examples/ that no listing produces is an *orphan*. The check
reports orphans but never deletes them; that is the author's call.
`Examples/utils/` holds hand-written helpers and is never an orphan.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tools.book import (
    EXAMPLES,
    ROOT,
    ListingError,
    all_listings,
    example_dir,
)

KEEP = {"utils", "__pycache__", ".idea", ".ruff_cache", "conftest.py"}


def generated(selector: str | None = None) -> dict[Path, str]:
    """{relative path: content} for every listing."""
    out: dict[Path, str] = {}
    for listing in all_listings(selector):
        rel = Path(example_dir(listing.chapter)) / listing.path
        out[rel] = listing.text
    return out


def write(files: dict[Path, str], dest: Path) -> int:
    changed = 0
    for rel, text in files.items():
        target = dest / rel
        if target.exists() and target.read_text(encoding="utf-8") == text:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        changed += 1
    return changed


def existing(dest: Path) -> set[Path]:
    if not dest.exists():
        return set()
    return {
        p.relative_to(dest)
        for p in dest.rglob("*")
        if p.is_file() and not KEEP.intersection(p.relative_to(dest).parts)
    }


def check(files: dict[Path, str], dest: Path) -> list[str]:
    problems = []
    for rel, text in sorted(files.items()):
        target = dest / rel
        if not target.exists():
            problems.append(f"missing: {rel} (run `uv run tip sync`)")
        elif target.read_text(encoding="utf-8") != text:
            problems.append(
                f"drifted: {rel} differs from its chapter "
                "(edit the chapter, then `uv run tip sync`)"
            )
    for rel in sorted(existing(dest) - set(files)):
        problems.append(
            f"orphan: {rel} has no listing behind it (report it; "
            "delete only with the author's go-ahead)"
        )
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("-o", "--out", type=Path, default=EXAMPLES)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--chapter", help="only this chapter (e.g. 09)")
    args = ap.parse_args(argv)
    try:
        files = generated(args.chapter)
    except ListingError as e:
        print(e, file=sys.stderr)
        return 1
    if args.check:
        problems = check(files, args.out)
        for p in problems:
            print(p)
        drift = [p for p in problems if not p.startswith("orphan")]
        print(f"{len(files)} listings, {len(problems)} problems")
        return 1 if drift else 0
    n = write(files, args.out)
    where = (
        args.out.relative_to(ROOT)
        if args.out.is_relative_to(ROOT)
        else args.out
    )
    print(f"{len(files)} listings, {n} written to {where}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
