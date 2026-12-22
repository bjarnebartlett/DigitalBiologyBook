---
name: edit-done
description: Finish the author's editing pass on a chapter. Compares the chapter with its starting commit, logs the lessons from the author's edits in edit_log.md, runs the verify loop, and clears the open pass. Use when the author says they are done editing a chapter. Takes a chapter number; with none, uses the only open pass.
---

# Close an editing pass

## 1. Find the starting point

Use the `edit-start-NN` tag. If it is missing (a fresh clone or a cloud
session), use the commit hash on the chapter's line under "Open editing passes"
in `STATUS.md`. With neither, say the pass was never opened and ask which
commit to compare with; don't guess. With several passes open and no argument,
ask which chapter.

## 2. Read the edits

```
git diff --word-diff=porcelain --ignore-all-space <start> -- Chapters/NN_*.md
```

Compare with the working tree, so uncommitted edits count. A paragraph is one
long line in these files, so a plain line diff hides what changed. Set aside
changes inside code blocks and `#:` markers.

## 3. Sort each edit

- **Local:** it fixes this spot only, such as a corrected fact or number, a
  name, or a transition this paragraph needed. Count it and move on.
- **General:** the same fault could appear in a chapter on another subject.
  Test it by imagining the old sentence there: would the same fix improve it?
- **Conflict:** it goes against a rule in `CLAUDE.md` or a "Retired" entry in
  `edit_log.md`. Name the rule and ask. Don't log a rule that contradicts one.

One edit is weak evidence. State the fault as narrowly as the edit supports,
with a yes-or-no test for a single sentence. "Cut hedges" is
too broad. "Cut 'may' where the cited result is a direct measurement" can be
tested. Edits that *add* something (a mechanism, an example, a caveat) are
rarer than cuts and say more about what the author values, so look for them.

## 4. Log the lessons

`CLAUDE.md` says to log each edit in the turn it happens, so first check which
ones `edit_log.md` already has. Then, for each general fault left:

- **New:** add a row under "Candidates" with the exact before and after text.
- **Already a candidate from another chapter:** it has earned a rule. Add it to
  "Promoted to rules" and to "Writing style" or "Code style" in `CLAUDE.md`.
- **Already a candidate from this chapter:** add the example, and leave it a
  candidate. Two sightings in one chapter are not independent.
- **Retired:** drop it.

Search the other chapters for each new fault and list the places in "Other
sites". Don't edit those chapters: `/apply-edit-rules` does that on request.

Expect a handful of lessons. More than eight usually means local edits are
being read as general ones, so keep the strongest and say how many were left.

## 5. Check the chapter

Run `uv run tip verify-ch NN`, then read `git diff Chapters/`. Refreshed `#:`
markers are fine if the prose around them is still true. If a listing now
fails, show the output and propose a fix. The author's wording stands.

## 6. Close and report

Remove the chapter's line under "Open editing passes" (put `- *(none)*` back if
the list is empty) and its 🚧 mark, then commit the pass on the working branch.
Only after that, delete the tag if it exists. Don't mark the chapter
Edited: ask the author whether to, because only they decide that.

Report the number of edits (local, general, conflicts), each lesson in one line
with where it was recorded, and the check result.
