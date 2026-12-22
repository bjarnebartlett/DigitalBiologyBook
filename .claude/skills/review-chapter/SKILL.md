---
name: review-chapter
description: Review a chapter as its target reader and as a skeptical biologist, and save the findings to reviews/ for the author to decide on. Checks order, gaps, biological claims, statistics, citations, and whether the code shows what the prose says. Use when asked to review, deep-review, critique, or audit a chapter. Takes a chapter number.
---

# Review a chapter

A review produces a file of findings. It doesn't edit the chapter.

Read the whole chapter once before writing anything. Read any earlier review in
`reviews/` and its verdicts, so a settled question isn't raised again.

## Read 1: the order

List the sections. Beside each, note the ideas it needs and the ideas it
teaches, then compare the notes from top to bottom.

- Is any term, tool, or notation used before it is explained, here or in an
  earlier chapter?
- Does the biological question come before the method that answers it?
- Does each section have a reason to follow the one before it?
- Does any section repeat an earlier one? Chapters 08 to 11 are lecture modules
  joined together, so expect repeated introductions and summaries. Propose
  which copy to keep and what the others add.

## Read 2: the reader

The reader knows undergraduate molecular biology and some computing. Mark each
place where they would stop:

- a step missing from the reasoning
- two similar ideas never told apart (homology and similarity, E-value and
  p-value, global and local alignment)
- a likely misunderstanding the text leaves standing
- a result shown without how it came about
- a sensible wrong approach the reader would try, with no warning

## Read 3: the biology

List every claim a reader could dispute, then check it against a source you
open now. Don't check from memory.

- **Citations:** does the paper exist, and does it say this? Record its DOI or
  PMID. Check for a retraction or correction. "No source found" is a finding.
- **Scope:** is a result from one species, cell line, or cohort stated as
  general? Is an association written as a cause?
- **Numbers:** units, denominators, what a fold change is relative to, which
  genome build and database release.
- **Statistics:** test named, multiple testing handled, effect size given.
- **Age:** does a claim about a tool, database size, or best practice carry a
  date? Do the links still open?
- **Human data:** public, consented, de-identified, with terms recorded.

`CLAUDE.md` asks for fact-checking by an agent that hasn't seen the drafting.
Start one fresh agent for this read if this session wrote or revised any of
the chapter, and give it the chapter file without your opinion of it.

## Read 4: the code

If the chapter has listings, run `uv run tip markers NN`, which compares output
without changing the chapter (`verify-ch` rewrites markers, so don't use it
here). Check each sentence about a listing against its code and output. For the
listings' design, use `listing-design`. If the chapter has none, name the
one or two places where a short listing would teach the most.

## Write the file

Save to `reviews/<chapter file name>`. If a finished review is there, add a
dated section below it. Put the findings that need the author's judgment first:

```markdown
### 1. <the problem in one line>

**Where:** <section, and a few quoted words>
**Problem:** <what the reader would think or miss>
**Evidence:** <source with DOI/PMID, or the listing's output>
**Proposed change:** <exact wording where possible>
**Decision:**
```

The author writes `yes`, `no`, or a note after "Decision". Group fixes with one
sensible answer (typos, a broken link) in a "Small fixes" list with a single
decision line. End with "Checked and fine": the disputable claims that held up,
each with its source.

A finding is a hypothesis. Before keeping one, look for the sentence elsewhere
in the chapter that already answers it. Report how many findings there are, the
two or three that matter most, and that `/apply-review NN` comes next.
