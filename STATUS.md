# Chapter status

This file tracks where every chapter stands, for my own bookkeeping. It follows
the model of the "Edit checklist" in *Thinking in Python*: one line per chapter,
a mark per pass, and the understanding that a book goes through several passes.
An unchecked box doesn't mean a chapter has never been edited. It means the
chapter hasn't had **this** pass yet.

Claude updates the checks in "The status table" (listings, data, citations) after
each verify run. Only I mark a chapter **Edited** or **Final**.

> Placeholder outline: replace the chapter list with your own table of contents.
> File names follow Eckel's `NN_Part--Topic.md` pattern so they sort in reading
> order and show their part.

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

### Part I: Foundations
- ⬜ 01_Introduction.md
- ⬜ 02_Foundations--Biology_as_Data.md
- ⬜ 03_Foundations--Python_for_Biologists.md
- ⬜ 04_Foundations--Reproducible_Environments.md
- ⬜ 05_Foundations--File_Formats.md

### Part II: Sequences
- ⬜ 06_Sequences--Strings_and_Alphabets.md
- ⬜ 07_Sequences--Alignment.md
- ⬜ 08_Sequences--Searching_Databases.md
- ⬜ 09_Sequences--Phylogenetics.md

### Part III: Genomes
- ⬜ 10_Genomes--Reads_and_Mapping.md
- ⬜ 11_Genomes--Variant_Calling.md
- ⬜ 12_Genomes--Annotation_and_Coordinates.md
- ⬜ 13_Genomes--Population_Genetics.md

### Part IV: Expression
- ⬜ 14_Expression--Bulk_RNA-seq.md
- ⬜ 15_Expression--Differential_Expression.md
- ⬜ 16_Expression--Single-Cell.md
- ⬜ 17_Expression--Pathways_and_Enrichment.md

### Part V: Proteins and Structure
- ⬜ 18_Proteins--Sequences_and_Domains.md
- ⬜ 19_Proteins--Structure.md
- ⬜ 20_Proteins--Interaction_Networks.md

### Part VI: Models and Machine Learning
- ⬜ 21_Models--Statistics_for_Biology.md
- ⬜ 22_Models--Machine_Learning.md
- ⬜ 23_Models--Biological_Foundation_Models.md
- ⬜ 24_Models--Simulation.md

### Back matter
- ⬜ 25_Conclusion.md
- ⬜ A_Appendix--Setup.md
- ⬜ B_Appendix--Data_Sources.md

---

## The status table

One row per chapter. **Listings** = all run and markers match. **Data** = every
file the chapter reads is in `data/MANIFEST.yaml` with a matching hash.
**Cites** = every `[@key]` resolves, has a DOI or PMID, and was checked for
retractions. **Review** = the file in `reviews/` and whether its `## Verdicts`
section is complete.

| Ch | File | Status | Listings | Data | Cites | Exercises | Review | Notes |
|---|---|---|---|---|---|---|---|---|
| 01 | Introduction | Outline | n/a | n/a | ⬜ | n/a | ⬜ | Include the AI-use statement |
| 02 | Biology_as_Data | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 03 | Python_for_Biologists | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 04 | Reproducible_Environments | Outline | ⬜ | n/a | ⬜ | ⬜ | ⬜ | |
| 05 | File_Formats | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | FASTA, FASTQ, SAM/BAM, VCF, GFF, BED |
| 06 | Strings_and_Alphabets | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 07 | Alignment | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 08 | Searching_Databases | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Network calls stay in `tools/fetch/` |
| 09 | Phylogenetics | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 10 | Reads_and_Mapping | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Aligner runs likely go in `norun.txt` |
| 11 | Variant_Calling | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 12 | Annotation_and_Coordinates | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 0- vs 1-based coordinates |
| 13 | Population_Genetics | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Public, consented data only |
| 14 | Bulk_RNA-seq | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 15 | Differential_Expression | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Name test, correction, effect size |
| 16 | Single-Cell | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Fix seeds for UMAP and clustering |
| 17 | Pathways_and_Enrichment | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | Pin gene-set release |
| 18 | Sequences_and_Domains | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 19 | Structure | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 20 | Interaction_Networks | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 21 | Statistics_for_Biology | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 22 | Machine_Learning | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 23 | Biological_Foundation_Models | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | GPU listings use cached outputs; date every claim |
| 24 | Simulation | Outline | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | |
| 25 | Conclusion | Outline | n/a | n/a | ⬜ | n/a | ⬜ | |
| A | Setup | Outline | ⬜ | n/a | n/a | n/a | ⬜ | |
| B | Data_Sources | Outline | n/a | ⬜ | ⬜ | n/a | ⬜ | Generated from `data/MANIFEST.yaml`? |

**Totals:** 0 of 27 Drafted · 0 Edited · 0 Reviewed · 0 Final

---

## Open editing passes

Chapters with an open `edit-start-NN` git tag. Requests that don't name a file
("fix that sentence about read depth") are looked up in these chapters first.

- *(none)*

## Pass history

Eckel's book went through many passes over the same chapters: his own edits,
deep reviews, readability passes, and prose passes. Record each pass here when it
closes, so a later session knows what each chapter has already had.

| # | Pass | Started | Finished | Chapters | Notes |
|---|---|---|---|---|---|
| 1 | First drafts | 2026-12-20 | | 0 / 27 | Goal: everything Drafted |
| 2 | My edit pass | | | | Feeds `edit_log.md` |
| 3 | Review and fact-check | | | | Fresh agent per chapter; verdicts in `reviews/` |
| 4 | Apply promoted rules | | | | Rules from `edit_log.md` applied book-wide |
| 5 | Final read in rendered form | | | | Site, PDF, EPUB |

## Blocked

| Ch | What's blocking it | Since |
|---|---|---|
| | | |
