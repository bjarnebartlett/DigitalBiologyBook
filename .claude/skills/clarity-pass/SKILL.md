---
name: clarity-pass
description: Fix the sentences in a chapter that a reader has to read twice, such as unclear "this" or "it", buried actors, overloaded sentences, two possible meanings, metaphors in place of mechanisms, and AI-sounding filler. Use when asked to clarify, tighten, untangle, de-slop, or improve the flow of a chapter. Takes a chapter number and optionally a section.
---

# Clarity pass

A light edit for meaning, not a rewrite. The author's phrasing wins every tie.
If more than about one sentence in twenty needs work, make the clearest fixes
and list the rest. If the author has an editing pass open on this chapter, ask
first, because these edits would mix with theirs.

Change a sentence only if it has one of these faults:

| Fault | Fix |
|---|---|
| **Unclear pointer:** "this", "it", or "which" could mean two things | Name the thing |
| **Buried actor:** the doer is missing or late ("degradation is mediated by...") | Put the doer first ("The proteasome degrades...") |
| **Too much at once:** the verb comes late, or three claims share a sentence | Split it where the claims join |
| **Two readings:** "cells treated with drug A and B", "the first three samples" | Reword so only the true one is left |
| **Image for mechanism:** "the gene lights up", "the signal cascades" | Say what is measured or what binds what |
| **Backward order:** the new point comes before what it rests on | Known first, new last |
| **Stacked negatives:** "not unlikely to be absent" | Say what is the case |
| **Filler:** announcing the next point, praising the topic, closing with a slogan, grouping by three out of habit | Cut it, or say the specific thing |

**Biology needs extra care:**

- Established terms are not metaphors: transcription, translation, expression,
  library, read, noise, chaperone, scaffold. Keep them.
- Keep the passive when the doer is unknown or beside the point ("samples were
  stored at -80 °C").
- Keep hedges that carry evidence. "May" and "is associated with" are often the
  claim. Cut a hedge only when the source supports the stronger statement.
- Purpose is shorthand ("the enzyme wants..."). Give the mechanism, or the
  selection argument, when the chapter depends on it.
- Repeat a technical term rather than vary it. "Reads" and "sequences" in one
  paragraph look like two things.

Leave alone code blocks, `#:` markers, equations, sequences, tables of data,
quotations, citations, and headings.

Work paragraph by paragraph. Before rewording a claim about a listing or a
paper, check it against the listing or the paper; list what you can't check.
Then run `uv run tip lint NN` and read the diff once for changed meaning.

Report the number of edits, the most useful few as before and after, and the
sentences left for the author. If the author changes or reverts an edit, that is
a lesson: log it as `CLAUDE.md` describes.
