from pathlib import Path

import pytest

from tools import book
from tools.validate_output import Outcome, apply_updates, run

CHAPTER = """# Demo

Some prose.

```python
# gc.py
def gc(s: str) -> float:
    return (s.count("G") + s.count("C")) / len(s)

print(f"{gc('ATGCGC'):.2f}")
#:
```

More prose between the parts.

```python
# gc.py (continued)
for s in ["GG", "AT"]:
    print(gc(s))
#: 9.9
```
"""


@pytest.fixture
def chapter(tmp_path: Path) -> Path:
    path = tmp_path / "01_Demo--Test.md"
    path.write_text(CHAPTER, encoding="utf-8")
    return path


def test_continued_blocks_join_one_file(chapter: Path) -> None:
    [listing] = book.listings(chapter)
    assert listing.path == "gc.py"
    assert listing.lines[0] == "# gc.py"
    assert 'for s in ["GG", "AT"]:' in listing.lines
    text = chapter.read_text().split("\n")
    for line, where in zip(listing.lines, listing.line_map, strict=True):
        if where >= 0:
            assert text[where] == line


def test_continued_without_start_is_an_error(tmp_path: Path) -> None:
    path = tmp_path / "02_Bad.md"
    path.write_text("```python\n# x.py (continued)\npass\n```\n")
    with pytest.raises(book.ListingError):
        book.listings(path)


def test_markers_checked_then_filled(chapter: Path, tmp_path: Path) -> None:
    [listing] = book.listings(chapter)
    outcome: Outcome = run(listing, tmp_path / "run")
    assert not outcome.ok
    assert apply_updates([outcome]) == 2
    text = chapter.read_text()
    assert "print(f\"{gc('ATGCGC'):.2f}\")\n#: 0.67\n" in text
    assert "    print(gc(s))\n#: 1.0\n#: 0.0\n```" in text
    [again] = book.listings(chapter)
    assert run(again, tmp_path / "run").ok


def test_unmarked_output_fails(tmp_path: Path) -> None:
    path = tmp_path / "03_Unmarked.md"
    path.write_text("```python\n# u.py\nprint('hi')\n```\n")
    [listing] = book.listings(path)
    outcome = run(listing, tmp_path / "run")
    assert not outcome.ok and outcome.unmarked
    assert "no #: block" in outcome.message


def test_exception_fails(tmp_path: Path) -> None:
    path = tmp_path / "04_Raises.md"
    path.write_text("```python\n# r.py\n1 / 0\n```\n")
    [listing] = book.listings(path)
    outcome = run(listing, tmp_path / "run")
    assert not outcome.ok and "ZeroDivisionError" in outcome.message
