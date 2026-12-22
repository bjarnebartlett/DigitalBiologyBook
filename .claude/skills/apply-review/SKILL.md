---
name: apply-review
description: Apply the findings the author accepted in a reviews/ file, and record a verdict for each. Use when asked to apply, act on, or finish a chapter's review. Takes a chapter number.
---

# Apply a review

1. Open `reviews/<chapter file name>`. Findings marked `yes` or with a note are
   approved; a note overrides the proposed wording. `no` is declined. If no
   decision is filled in, stop and ask the author to decide. A finding left
   blank is skipped and listed in the report, unless the author said to apply
   everything.
2. Test each approved finding against the chapter as it is now. The text may
   have changed, or the finding may be wrong. If it fails, reject it and record
   the evidence.
3. Make the change in `Chapters/`. Follow each change through:
   - after moving or cutting a section, check that its terms are still defined
     before they are used, and read the text on both sides of the gap
   - a changed section number or heading: search every chapter for references
   - a new citation goes in `references.bib` with a DOI or PMID you opened
   - a changed listing: `uv run tip sync`, then reread the prose about it
4. Run `uv run tip verify-ch NN` and read `git diff Chapters/`.
5. Reread the changed paragraphs in place. New sentences often repeat a
   neighbour or lean on text that has moved.
6. Add `## Verdicts` to the review file, one line per finding: applied,
   rejected with the evidence, declined by the author, or undecided.
7. Update the chapter's row in `STATUS.md`. It becomes Reviewed only if it was
   already Edited, every finding has a verdict, and its citations are checked;
   ask the author to confirm.

Finish one chapter before starting another.
