---
name: edit-start
description: Open the author's editing pass on one chapter by recording the starting commit, so /edit-done can learn from every change made after it. Use when the author says they are starting to edit, revise, or work through a chapter. Takes a chapter number or name.
---

# Open an editing pass

The author's edits show how they want the book to sound. They can only be
compared with the draft if the starting point is recorded first.

1. **Find the chapter.** Match the argument to one file in `Chapters/`. If it
   matches none or several, ask which one.
2. **Look for an open pass.** Read "Open editing passes" in `STATUS.md` and run
   `git tag -l 'edit-start-*'`. If this chapter is already open, report when it
   was opened and stop: moving the start would lose edits. If another chapter
   is open, mention it and carry on.
3. **Record the start in two places.**
   - Tag the current commit: `git tag -a edit-start-NN -m "Editing pass on NN"`.
   - Replace the `*(none)*` line, or add a line, under "Open editing passes":
     `- NN: started YYYY-MM-DD at <full commit hash>`.

   The tag exists only in this copy of the repository. The line in `STATUS.md`
   survives a new clone or a cloud session once it is committed, so commit it
   (`STATUS.md` alone) on the working branch. Record the hash from *before*
   that commit. Change the chapter's mark in the "Current pass" list to 🚧.
4. **Take a baseline, without fixing anything.** Run `uv run tip lint NN`,
   `uv run tip markers NN`, and `uv run tip extract --check`. Problems found now
   existed before the pass. Leave them, so the later diff holds the author's
   changes and not Claude's.
5. **Report** the file, the starting commit, the baseline, any uncommitted
   changes to the chapter (they count as part of the pass), and that
   `/edit-done NN` closes it. Don't comment on the chapter's content.
