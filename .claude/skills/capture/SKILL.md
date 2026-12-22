---
name: capture
description: Save what this session learned that a future session would otherwise rediscover, in CLAUDE.md or the file that owns it. Use at the end of a working session, before compacting, or when the author says to remember something about the book.
---

# Capture

Look back over the session for facts that were hard to find and will matter
again. Put each where it will be read:

| What was learned | Where |
|---|---|
| A trap that cost time | "Traps" in `CLAUDE.md`, dated |
| A rule or decision from the author | the matching section of `CLAUDE.md` |
| A lesson from one of the author's edits | `edit_log.md` |
| A chapter's state, or what blocks it | `STATUS.md` |
| A better way to do one job | that job's skill in `.claude/skills/` |
| A long record, such as a sweep's findings | its own file, linked from `CLAUDE.md` |

Skip what the repository already says, what the code makes plain, and anything
true only today. Correct an old entry rather than adding a second one that
disagrees. Keep `CLAUDE.md` short, since every session loads it.

Mark a guess as a guess. Never record contact details, credentials, or anything
private: this repository is public.

List what was added or changed, with the file for each.
