---
name: listing-design
description: Propose better code listings for a chapter, or design its first ones, without editing. Checks whether each listing shows the biology, handles real sequence data honestly, and prints what the reader needs to see. Use when asked to review or improve listings, or to plan examples for a chapter. Takes a chapter number.
---

# Design the listings

Correct code can still be the wrong example. This skill proposes; the author
chooses. Read the whole chapter first, because a listing is judged by what the
chapter is trying to teach.

## For each listing, ask

1. **Which lines are about the subject?** If parsing and formatting outweigh
   the biology, move them to `Examples/utils/` or use a smaller input.
2. **Does the output show the point?** A reader should see the idea in the
   `#:` lines: the alignment and its score, not only the score.
3. **Can the reader check it by hand?** Prefer a first example small enough to
   work out on paper (two 6-base sequences), then a real one.
4. **Do names match the prose?** If the text says "gap penalty", the parameter
   is `gap_penalty`.
5. **What input breaks it?** Lower case, `N` and other ambiguity codes, gaps,
   an empty sequence, RNA. Handle it or say in the prose that it isn't handled.
6. **Are the conventions stated?** Coordinates (0- or 1-based), strand, genetic
   code table, substitution matrix, units.
7. **Would a library do this in practice?** Writing it by hand is right when the
   algorithm is the lesson. Then show the library call beside it and confirm
   that they agree.
8. **Is it reproducible?** Seeds set, floats rounded, no network, data listed in
   `data/MANIFEST.yaml`.

## For a chapter with no listings

Pick at most three places where running code would teach more than the prose.
For each, give the question it answers, the file name, the input, and what it
would print. Don't invent the output: run a draft in a scratch folder.

## Report

One entry per proposal: the listing, what is wrong, the change (with code when
it is short), and what it costs, meaning the prose, markers, and later listings
that would move. Order by value to the reader. Name the listings that are fine.
