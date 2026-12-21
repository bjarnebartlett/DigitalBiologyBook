"""`tip`: the book's task runner. Run every task through uv:

    uv run tip <task> [args]

Tasks
  normalize FILE...   reformat a Google Docs / chat export in place
  sync                regenerate Examples/ from the chapters' listings
  extract [--check]   extract listings (check mode fails on drift)
  markers [NN] [--update]
                      run listings, compare or fill #: output markers
  lint [NN]           chapter lint (headings, leftovers, widths, cites)
  test                the tools' own tests
  check               fast gate: extract --check, lint, markers
  verify-ch NN        the verify loop for one chapter (see CLAUDE.md)
  verify              the verify loop for the whole book
"""

from __future__ import annotations

import shutil
import subprocess
import sys

from tools import (
    check_chapters,
    extract_examples,
    normalize_markdown,
    validate_output,
)
from tools.book import BUILD, ROOT, all_listings


def _run(cmd: list[str]) -> int:
    print("$", " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=ROOT).returncode


def _tool(name: str) -> list[str] | None:
    """Prefer the tool installed in the project's environment."""
    exe = shutil.which(name)
    return [exe] if exe else None


def static_checks(dest: str) -> int:
    """ruff and pyright over extracted listings (not a scratch copy:
    the config differs)."""
    if not any(BUILD.joinpath("examples").rglob("*.py")):
        print("no Python listings yet: skipping ruff and pyright")
        return 0
    status = 0
    ruff = _tool("ruff")
    if ruff:
        status |= _run([*ruff, "check", "--line-length", "70", dest])
    else:
        print("ruff not installed: run `uv sync`")
        status |= 1
    pyright = _tool("pyright")
    if pyright:
        status |= _run([*pyright, dest])
    else:
        print("pyright not installed: run `uv sync`")
        status |= 1
    return status


def tests(extra: list[str]) -> int:
    pytest = _tool("pytest")
    if not pytest:
        print("pytest not installed: run `uv sync`")
        return 1
    return _run([*pytest, "-q", "tools/tests", *extra])


def verify(chapter: str | None) -> int:
    """Steps 1-5 of the verify loop in CLAUDE.md."""
    only = ["--chapter", chapter] if chapter else []
    dest = str(BUILD / "examples")
    steps: list[tuple[str, int]] = []
    shutil.rmtree(dest, ignore_errors=True)
    steps.append(("extract", extract_examples.main(["-o", dest, *only])))
    steps.append(("ruff + pyright", static_checks(dest)))
    marker_args = [chapter] if chapter else []
    steps.append(("markers", validate_output.main([*marker_args, "--update"])))
    listing_tests = [
        str(p) for p in BUILD.joinpath("examples").rglob("test_*.py")
    ]
    steps.append(("tests", tests(listing_tests)))
    steps.append(("lint", check_chapters.main(marker_args)))
    print("\nverify summary")
    for name, code in steps:
        print(f"  {'ok  ' if code == 0 else 'FAIL'} {name}")
    print("Then check `git diff Chapters/`: marker updates change text.")
    return 1 if any(code for _, code in steps) else 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    task, rest = args[0], args[1:]
    match task:
        case "normalize":
            return normalize_markdown.main(["--write", *rest])
        case "sync":
            return extract_examples.main(rest)
        case "extract":
            return extract_examples.main(rest)
        case "markers":
            return validate_output.main(rest)
        case "lint":
            return check_chapters.main(rest)
        case "test":
            return tests(rest)
        case "check":
            codes = [
                extract_examples.main(["--check"]),
                check_chapters.main(["--summary"]),
                validate_output.main([]),
            ]
            return 1 if any(codes) else 0
        case "verify-ch":
            if not rest:
                print("usage: uv run tip verify-ch NN")
                return 2
            chapter = rest[0].removeprefix("CH=")
            return verify(chapter)
        case "verify":
            return verify(None)
        case "listings":
            for listing in all_listings(rest[0] if rest else None):
                print(f"{listing.where}  {listing.path}")
            return 0
        case _:
            print(f"unknown task {task!r}\n{__doc__}")
            return 2


if __name__ == "__main__":
    sys.exit(main())
