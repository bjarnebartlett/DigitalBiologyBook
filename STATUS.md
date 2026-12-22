# Chapter status

This file tracks where every chapter stands, for my own bookkeeping. It follows
the model of the "Edit checklist" in *Thinking in Python*: one line per chapter,
a mark per pass, and the understanding that a book goes through several passes.
An unchecked box doesn't mean a chapter has never been edited. It means the
chapter hasn't had **this** pass yet.

Claude updates the checks in "The status table" (listings, data, citations) after
each verify run. Only I mark a chapter **Edited** or **Final**.

Chapter files follow Eckel's `NN_Part--Topic.md` pattern so they sort in
reading order and show their part.

---

## Legend

| Mark | Meaning |
|---|---|
| ⬜ | Not yet done in the current pass |
| 🚧 | In progress (an `edit-start-NN` tag is open) |
| ✅ | Done in the current pass |
| ⛔ | Blocked: see Notes |

Chapter status, in order (as defined in `CLAUDE.md`):

| Status | Meaning | Who marks it |
|---|---|---|
| Outline | Headings and the point of each section, approved | Me |
| Drafted | Full draft, every listing runs, `#:` markers filled | Claude |
| Edited | My own line-by-line edit pass is complete | Me |
| Reviewed | Review applied with verdicts; facts and citations verified | Claude, confirmed by me |
| Final | Builds clean in every format; I've read the rendered page | Me |

---

## Current pass

**Pass:** 1: First drafts
**Started:** 2026-12-20
**Goal:** every chapter reaches *Drafted*.

### Part I: Why
- ✅ 01_Why--How_Biological_Knowledge_Is_Created.md
- ✅ 02_Why--Biological_Data_as_Evidence.md
- ✅ 03_Why--Biology_as_Information.md
- ✅ 04_Why--Quantitative_Inference.md
- ✅ 05_Why--Interpreting_Biological_Data.md
- ✅ 06_Why--Figures_as_Arguments.md
- ✅ 07_Why--Digital_Biology_in_Society.md

### Part II: Bioinformatics
- ✅ 08_Bioinformatics--Biological_Databases.md
- ✅ 09_Bioinformatics--Pairwise_Sequence_Alignment.md
- ✅ 10_Bioinformatics--Multiple_Sequence_Alignment.md
- ✅ 11_Bioinformatics--Protein_Bioinformatics.md

### Planned, not yet written

From the starter outline. Numbers come when a chapter is written; where a
topic overlaps a written chapter, that is noted.

- Introduction (include the AI-use statement)
- Foundations: Python for Biologists; Reproducible Environments; File
  Formats (FASTA, FASTQ, SAM/BAM, VCF, GFF, BED)
- Sequences: Strings and Alphabets (overlaps 09's opening); Searching
  Databases (overlaps 08 and 09's BLAST section; network calls stay in
  `tools/fetch/`); Phylogenetics (overlaps 10's tree section)
- Genomes: Reads and Mapping (aligner runs likely go in `norun.txt`);
  Variant Calling; Annotation and Coordinates (0- vs 1-based); Population
  Genetics (public, consented data only)
- Expression: Bulk RNA-seq; Differential Expression (name test, correction,
  effect size); Single-Cell (fix seeds for UMAP and clustering); Pathways
  and Enrichment (pin gene-set release)
- Proteins and Structure: Interaction Networks (Sequences, Domains and
  Structure are covered by 11)
- Models and Machine Learning: Statistics for Biology (overlaps 04);
  Machine Learning; Biological Foundation Models (GPU listings use cached
  outputs; date every claim); Simulation
- Back matter: Conclusion; A_Appendix--Setup; B_Appendix--Data_Sources
  (generated from `data/MANIFEST.yaml`?)

---

## The status table

One row per chapter. **Listings** = all run and markers match. **Data** = every
file the chapter reads is in `data/MANIFEST.yaml` with a matching hash.
**Cites** = every `[@key]` resolves, has a DOI or PMID, and was checked for
retractions. **Review** = the file in `reviews/` and whether its `## Verdicts`
section is complete. **Lint** = `uv run tip lint NN` passes.

| Ch | File | Status | Listings | Data | Cites | Lint | Review | Notes |
|---|---|---|---|---|---|---|---|---|
| 01 | How_Biological_Knowledge_Is_Created | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | ~60 references from memory, unverified; Figure 1.1 is a PNG with no source script |
| 02 | Biological_Data_as_Evidence | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | References from memory, unverified |
| 03 | Biology_as_Information | Drafted | n/a | n/a | ⬜ | ✅ | ⬜ | References from memory, unverified |
| 04 | Quantitative_Inference | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | 53 references from memory, unverified |
| 05 | Interpreting_Biological_Data | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | References from memory, unverified |
| 06 | Figures_as_Arguments | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | References from memory, unverified |
| 07 | Digital_Biology_in_Society | Drafted | n/a | n/a | ⬜ | ⬜ | ⬜ | Uses "7.1" section numbers; others use "1." |
| 08 | Biological_Databases | Drafted | ⬜ | n/a | ⬜ | ✅ | ⬜ | Imported lecture notes, 8 modules; no citations; PubMed queries in prose |
| 09 | Pairwise_Sequence_Alignment | Drafted | ⬜ | n/a | ⬜ | ⬜ | ⬜ | Imported lecture notes, 7 modules with repeated intros |
| 10 | Multiple_Sequence_Alignment | Drafted | ⬜ | n/a | ⬜ | ✅ | ⬜ | Imported lecture notes, 4 modules |
| 11 | Protein_Bioinformatics | Drafted | ⬜ | n/a | ⬜ | ✅ | ⬜ | Imported lecture notes, 9 modules; many tool URLs are old |

Lint ⬜ for 01, 02, 04–07 and 09 is the banned-phrase list only ("simply",
"delve"); see `reviews/2026-12-21_import_notes.md`.

**Totals:** 11 Drafted · 0 Edited · 0 Reviewed · 0 Final

---

## Open editing passes

Chapters with an open `edit-start-NN` git tag. Requests that don't name a file
("fix that sentence about read depth") are looked up in these chapters first.
`/edit-start NN` adds a line with the starting commit; `/edit-done NN` removes it.

- *(none)*

## Pass history

Eckel's book went through many passes over the same chapters: his own edits,
deep reviews, readability passes, and prose passes. Record each pass here when it
closes, so a later session knows what each chapter has already had.

| # | Pass | Started | Finished | Chapters | Notes |
|---|---|---|---|---|---|
| 1 | First drafts | 2026-12-20 | | 11 drafted | Goal: everything Drafted. 2026-12-21: chapters renamed and reformatted from Google Docs |
| 2 | My edit pass | | | | Feeds `edit_log.md` |
| 3 | Review and fact-check | | | | Fresh agent per chapter; verdicts in `reviews/` |
| 4 | Apply promoted rules | | | | Rules from `edit_log.md` applied book-wide |
| 5 | Final read in rendered form | | | | Site, PDF, EPUB |

## Blocked

| Ch | What's blocking it | Since |
|---|---|---|
| | | |
