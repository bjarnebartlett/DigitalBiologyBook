# Import notes, 2026-12-21

What the reformat of the eleven existing chapters did, and what it left
for the author. The reformat changed format only: apart from the items
under "Changed by hand", the wording of every chapter is as it was.

## What changed in every chapter

- Renamed to `NN_Part--Topic.md` (Part I "Why" = 01–07, Part II
  "Bioinformatics" = 08–11), in a commit of its own so git keeps history.
- Run through `tools/normalize_markdown.py`: real Markdown headings,
  Google's backslash escapes removed, equations in `$$` blocks, FASTA
  records in fenced blocks, tight `-` lists, no trailing spaces.
- Chapter titles are the one `#` heading, without the "Chapter I A:" label.

## Changed by hand

- **01:** the base64 figure is now `resources/images/01_seven_stages_loop.png`,
  captioned "Figure 1.1" (was "Figure I A.1"); a duplicate caption line went.
- **01–06:** the seed prompts and Claude's replies at the top moved to
  `source_material/drafting/NN_...--seed.md`; the "Nov 30, 2026 · @Bart"
  bylines went.
- **08:** module headings set by hand; a `## The FASTA Format` heading was
  added over a module that had no title; the exercise list's broken
  nesting and `> > >` quote markers were fixed.
- **09:** two Smith-Waterman recurrences were unreadable (one pasted as
  MathML text, one missing its first half). Both are rewritten as the
  standard recurrence in LaTeX: **check them**. BLAST, Clustal and FASTA
  examples are now fenced blocks; "text / CopyEdit" labels went.
- **11:** chat leftovers removed: two "Would you like me to prepare a
  downloadable..." lines and two "Suggested Emojis for the Title" blocks;
  the R `pI()` and `mw()` calls are fenced; decorative emoji removed from
  headings and prose.

## Left for the author

These change what a chapter says or how it is organized, so they are
yours to decide.

1. **Part II chapters are joined lecture modules.** 08 has 8 modules,
   09 has 7, 10 has 4, 11 has 9, each with its own introduction, summary
   and vocabulary list, and several repeat each other (09 opens three
   modules with "Why align sequences?"). Merging them into one argument
   per chapter is the biggest editing job in the book so far.
2. **References in Part I are unverified.** Each chapter's seed note
   says Claude wrote the references from memory. `CLAUDE.md` requires a
   DOI or PMID for each, checked to resolve. Moving them into
   `references.bib` with `[@key]` citations, verified one by one, is the
   next tooling-plus-checking job.
3. **Part II has no citations**, and makes dated claims ("introduced in
   1981", database sizes) that need them.
4. **Section numbering is mixed.** Part I uses "1.", "1.1"; chapter 07
   uses "7.1"; Part II mixes lecture numbers ("3.4" under "1."). The
   prose refers to some numbers ("see Section 3.2"), so none were removed.
5. **Old tool URLs in 11** (45 `http://` links, many to services that
   have moved or closed). Check before readers try them.
6. **09 line 764** is a placeholder, `[Figure 3.5.4: Smith-Waterman
   scoring matrix and traceback path]`, for a figure that doesn't exist.
7. **PubMed and Entrez query examples in 08** (`smith j [AU]`) are prose
   lines; they read better as fenced blocks.
8. **Figure 1.1** is a PNG exported from a doc. `CLAUDE.md` wants SVG
   with a script in `tools/figures/`.
9. **Banned phrases:** `uv run tip lint` flags "simply" in 01, 02, 04
   (twice), 05, 06, 07, and "delve" in 09. The list in
   `tools/data/banned_phrases.txt` is the starter list from `CLAUDE.md`;
   edit it to your taste.
10. **No listings yet.** The output-marker machinery is built and tested
    but no chapter has a `# name.py` listing. Part II is the natural
    place for the first ones (FASTA parsing, a Needleman-Wunsch
    implementation, BLAST output parsing).
