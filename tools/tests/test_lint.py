from pathlib import Path

from tools.check_chapters import lint

BAD = """## Not a title first

# Title

#### Skipped a level

**A bold line standing in for a heading**

The value A \\= B.

Would you like me to prepare a downloadable version?

See [@nobody2020] and ![x](missing.png).

We simply align.

```python
# wide.py
x = "%s"
```
""" % ("y" * 80)


def test_lint_finds_each_fault(tmp_path: Path) -> None:
    path = tmp_path / "05_Bad.md"
    path.write_text(BAD, encoding="utf-8")
    found = {
        (name, msg.split(":")[0])
        for name, _, msg in lint(path, set(), ["simply"])
    }
    names = {name for name, _ in found}
    assert names == {
        "headings",
        "leftovers",
        "listings",
        "cites",
        "images",
        "banned",
    }
    messages = " ".join(msg for _, msg in found)
    assert "the H1 title must be the first heading" in messages
    assert "heading jumps from level 1 to 4" in messages
    assert "bold-only line" in messages
    assert "Google Docs escape" in messages
    assert "chat or drafting leftover" in messages


def test_clean_chapter_passes(tmp_path: Path) -> None:
    path = tmp_path / "06_Good.md"
    path.write_text("# Title\n\n## Part\n\nPlain prose.\n", encoding="utf-8")
    assert lint(path, set(), ["simply"]) == []
