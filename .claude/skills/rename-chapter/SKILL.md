---
name: rename-chapter
description: Move, renumber, split, or merge chapters without breaking the references to them. Use before moving or renaming any file in Chapters/.
---

# Rename, renumber, split, or merge

The author decides the book's order. Confirm the new order before moving files,
unless they gave it.

1. **Check for open passes.** An `edit-start-NN` tag and a line in `STATUS.md`
   refer to a chapter by number. Close the pass first.
2. **Move first, edit later.** Use `git mv` in a commit with no other change, so
   git keeps the file's history. When several numbers shift, start from the
   highest so that no file lands on another. Move each of these that exists:
   - `Chapters/NN_Part--Topic.md`
   - `Examples/NN_Part--Topic/`
   - `Solutions/NN_Part--Topic/`
   - `reviews/NN_Part--Topic.md`
   - `source_material/drafting/NN_Part--Topic--seed.md`
   - `resources/images/NN_*`, `tools/figures/NN_*`, and `data/chNN/`

   Names use letters, digits, `_`, and `-` only.
3. **Fix what points at them.** Search for the old file name and the old number:

   ```
   git grep -n "OLD_NAME"
   git grep -nE "\b[Cc]hapters? [0-9]+|Figure [0-9]+\.|\b[Ss]ection [0-9]+" -- Chapters
   ```

   Known places: `STATUS.md` (three lists), `CLAUDE.md` ("Book layout"),
   `tools/data/norun.txt`, `tools/data/lint_skips.txt`, `data/MANIFEST.yaml`,
   figure numbers and image links, and exercise links to `Solutions/`. Dated
   records, such as old import notes, keep the old names.
4. **Read for references that no search finds:** "the previous chapter", "as we
   saw earlier", "later in this part". After a split or an insertion these can
   point to the wrong place while still reading well.
5. **Merging or splitting text** also needs one introduction and one summary per
   chapter, each term defined once at first use, and section numbers that still
   match the prose. Ask before cutting anything the author wrote.
6. **Check.** Run `uv run tip sync`, `uv run tip extract --check`, and
   `uv run tip verify`. `extract --check` reports folders left under the old
   name; ask before deleting them.
