# Digital Biology: working in this repo

Claude Code loads this file in every session. It records how the book is built and
checked, the rules every chapter follows, and the traps that cost time to find.
Keep it to operational facts. Write a long record (a review's findings, a sweep's
counts) in its own file and point to it from here.

Write a new entry here whenever a session learns something that a future session
would otherwise rediscover the hard way. Date each entry (YYYY-MM-DD).

> Adapted from the working method behind Bruce Eckel's *Thinking in Python*
> (github.com/BruceEckel/ThinkingInPython). Sections marked **TODO: build**
> describe tooling that does not exist yet: ask Claude to build it the first
> time it is needed. Every task runs through `uv run tip <task>`;
> `uv run tip help` lists them.

---

## The book

- **Title:** Digital Biology
- **Reader:** biologists, microbiologists, bioinformaticians, and anyone who uses information to understand and create biology models
- **What the reader can already do:** knows undergraduate molecular biology, computational biology, etc
- **What the reader can do after the book:** [three or four concrete abilities]
- **The book's argument:** [one paragraph: the way of thinking the book teaches,
  not just its list of topics]
- **Languages and versions:** Python [3.13+]; [R 4.4+ for chapters N–M, if any]
- **License:** [e.g. CC BY-NC-ND 4.0 for the text, MIT for the code]

## Book layout

- **Part I, Why** (chapters 01–07): the way of thinking. Essays, no listings yet.
- **Part II, Bioinformatics** (chapters 08–11): hands-on chapters, imported
  from lecture notes. Each still reads as several lecture modules joined
  together (one `##` per module); merging them is an editing decision.
- Later parts follow the planned list in `STATUS.md`.

File names follow Eckel's `NN_Part--Topic.md` pattern, so they sort in
reading order and show their part: `09_Bioinformatics--Pairwise_Sequence_Alignment.md`.
Appendices are `A_Appendix--Setup.md`. The chapter's title is its one `#`
heading; the number lives in the file name, never in the heading. Section
numbers inside a chapter ("2.1") stay only where the prose refers to them.

| Path | What it holds |
|---|---|
| `Chapters/` | the book, one Markdown file per chapter |
| `Examples/NN_slug/` | listings extracted from the chapters (generated) |
| `Examples/utils/` | hand-written helpers the listings import |
| `resources/images/` | figures; a generated one has its script in `tools/figures/` |
| `source_material/` | my talks, papers, notes |
| `source_material/drafting/` | seed prompts and Claude's replies cut from chapter tops |
| `tools/` | the task runner and checks; `tools/data/` holds their lists |
| `templates/chapter.md` | the shape of a new chapter |
| `.claude/` | skills (`/edit-start`, `/review-chapter`, ...) and hooks; see its `README.md` |

## Bringing in a chapter from Google Docs or a chat

I draft in Google Docs. Its "Download as Markdown" escapes most punctuation,
bolds headings, and embeds images as base64; chat exports add "CopyEdit"
labels and emoji headings. To bring a chapter in:

1. Save the export as `Chapters/NN_Part--Topic.md`.
2. `uv run tip normalize Chapters/NN_Part--Topic.md`. It fixes headings,
   escapes, equations (`$$` blocks), FASTA records (fenced `text` blocks),
   lists, and images, and moves a seed-prompt preamble (set off by `***`
   lines) to `source_material/drafting/`. Running it twice changes nothing.
3. `uv run tip lint NN` and fix what it reports by hand: chat leftovers,
   alignments written as prose, garbled equations pasted from a web page.
4. Add the chapter to `STATUS.md`.

## My role and Claude's role

I am the author and the director. Claude drafts, revises, checks, and builds
tooling. I decide what the book claims.

- Never present a draft as finished. Every chapter goes through my own edit pass
  before it can be marked Edited (see "Chapter status").
- Ask before changing a chapter's argument, its order of ideas, or a claim I have
  already ruled on. Make line-level fixes without asking.
- When my existing material covers a topic ([talks, papers, lecture notes, blog
  posts] in `source_material/`), build from it before writing anything new. The
  book should sound like me, not like a generic textbook.

---

## Source of truth: Chapters/, not Examples/

`Chapters/NN_slug.md` is the book: one Markdown file per chapter.

Every fenced code block whose first line is a path comment (`# name.py`, or
`# name.R` for R) is a **listing**. `Examples/NN_slug/` is **generated** from
those blocks. Therefore:

- Edit code **inside the Markdown block**, never in `Examples/` directly.
- After editing, regenerate the extracted copies (`uv run tip sync`).
- A later block whose first line is `# name.py (continued)` adds to the same file,
  so prose can sit between the parts of one program.
- Any file in `Examples/` with no Markdown block behind it is an orphan. Report
  it. Do not delete it without asking.

Built: `tools/extract_examples.py`. `uv run tip extract --check` fails when
`Examples/` has drifted from `Chapters/` and lists orphans without deleting them.

## Output markers: shown output comes from real runs

A listing shows what it prints in `#:` comment lines placed **directly after the
statement that prints it**, never gathered at the end:

```python
# gc_content.py
from bio_utils import gc_fraction

print(f"{gc_fraction('ATGCGC'):.2f}")
#: 0.67
```

The build runs every listing and compares its stdout to the markers. Never type
a marker by hand as the "expected" result. Run the listing and let the tool fill
it in. A bare `#:` with nothing after it is a placeholder for the tool to fill.

Rules that keep output reproducible:

- **Set random seeds** for anything stochastic (subsampling, UMAP, t-SNE, train/test
  splits, bootstraps), and say in the prose that the seed is fixed.
- **Round floats** in printed output (`:.3f`) so platform and BLAS differences don't
  change the markers.
- **Never print wall-clock timings** as markers. Put timings in the prose, labelled
  with the machine they came from.
- A listing that cannot run unattended (it opens a GUI, needs a GPU, takes more
  than [60] seconds, needs credentials) goes in `tools/data/norun.txt` with a
  one-line reason. Its output in the book is then a **cached result**: say so in
  the prose, and keep the script that regenerates it.

Built: `tools/validate_output.py`. `uv run tip markers NN` runs each Python
listing and compares; `--update` fills the markers in the chapter. A
top-level statement that prints with no `#:` block after it fails, which is
the placement check. Markers belong to top-level statements only. R
listings are extracted but not yet run (**TODO: build**).

## Data: pinned, small, and recorded

Biology examples break when the data under them changes. Every dataset a listing
reads is recorded in `data/MANIFEST.yaml`:

```yaml
- file: data/ch05/brca1_exons.fasta
  source: Ensembl
  accession: ENSG00000012048
  release: "[Ensembl 113]"
  genome_build: GRCh38
  retrieved: 2026-12-20
  license: "[e.g. open / CC BY 4.0]"
  sha256: "<hash>"
  how_made: "tools/fetch/ch05_brca1.py"
```

- **The build never touches the network.** Listings read files from `data/`.
  Downloading happens only in `tools/fetch/` scripts, which I run deliberately.
- Keep fixture files small (target < [5] MB each). A chapter about a large dataset
  uses a documented subset and shows the code that made the subset.
- Name the genome build, database release, and annotation version in the prose
  the first time a chapter uses them. Default build: **[GRCh38 / GRCm39]**.
  Coordinates are **[1-based, inclusive]** in prose; say so when a tool (BED,
  pysam) uses 0-based, half-open coordinates.
- **No identifiable human data.** Use public, consented, de-identified datasets
  only, and record their access terms in the manifest. Controlled-access data
  (dbGaP, EGA, UK Biobank) never goes in this repo.

**TODO: build** a manifest check (each file in `data/` listed, hashes match, each
listing's data files appear in the manifest).

## Facts and citations

Biology changes, and AI drafts are least reliable on references. Therefore:

- **Every factual claim about biology that a reader could dispute gets a citation**:
  mechanisms, numbers (genome sizes, mutation rates, expression levels), history
  ("first shown by…"), and the current state of a field. Textbook basics
  (DNA is double-stranded) need none.
- Citations live in `references.bib`, each entry with a **DOI or PMID**. Cite in
  Markdown as `[@key]`. Never write a reference from memory: look it up and verify
  that the DOI resolves to the paper with that title, authors, and year.
- Check for retractions and corrections before a chapter is marked Reviewed.
- Quote papers sparingly and briefly. Paraphrase instead.
- Claims that can go out of date (a database's size, a tool's recommended default,
  "the standard method is…") carry a date in the prose ("as of 2026, …").
- **Claims about the code must match the code.** Each sentence that says what a
  listing does, prints, or returns is checked against the listing and its run.
  Most errors the checkers miss are of this kind.
- **Claims about other chapters must match those chapters.** "As we saw in
  Chapter 4" must be true of Chapter 4.

Built: `uv run tip lint` fails on a `[@key]` missing from `references.bib`.
**TODO: build** the rest of `tools/check_citations.py`: every entry has a DOI
or PMID that resolves. Until then the Part I chapters keep their reference
lists as plain text; those were written from memory when drafted and are
unverified.

## Biology conventions

- Gene symbols follow [HGNC (human) / MGI (mouse)] and are *italic* (*BRCA1*,
  *Brca1*). Protein names are roman (BRCA1). In code, symbols are plain strings.
- Species names are *italic* binomials, written in full on first use per chapter
  (*Escherichia coli*), abbreviated after (*E. coli*).
- SI units, with a space between number and unit (`5 µM`, `37 °C`). Give read
  depth, fold change, and p-values with what they are relative to.
- Statistics: name the test, the correction for multiple testing, and the effect
  size, not just a p-value. Don't say "significant" without the threshold.
- [Add your field's conventions here: e.g. HGVS variant notation, cell-type names
  from the Cell Ontology, sequence alphabets.]

## Code style

- Modern, typed Python: type annotations on every function, `dataclass(frozen=True)`
  for records, `pathlib` for paths, f-strings.
- Every listing passes `ruff` and `pyright`, and runs under
  `uv run`. Always run code through `uv run`, never a bare `python`, because the
  PATH interpreter can be a different version.
- Listings are at most **70** columns so they fit the PDF and e-readers
  (`uv run tip lint` checks).
- **A listing serves its chapter.** Separate the lines that show the subject from
  the lines that only make the demo run (file parsing, setup, formatting). When
  the incidental code outgrows the subject code, move it into a helper in
  `Examples/utils/`.
- **A demo makes its point once.** Print the result that matters, not every
  intermediate step, unless the steps are the point.
- When several listings compare approaches (three ways to count k-mers), keep
  everything else identical so the reader compares only the approach.
- Use the libraries the field uses ([Biopython, pysam, pandas, scanpy, …]), pinned
  in `pyproject.toml` / `uv.lock`. Introduce each one when it is first used.
- Tests go beside the code in `test_*.py` files, one behaviour per test.

## Writing style

My voice, which drafts must match:

> [Paste two or three paragraphs of your own writing here. This is the most
> useful thing in the file.]

Rules:

- Explain the biological question before the code that answers it.
- Introduce a term once, in *italics*, with a definition. After that, plain text.
- Prefer the active voice and concrete subjects ("the aligner discards reads
  with…"), not vague abstractions ("this approach handles the situation").
- When prose walks through a listing line by line, tag the lines (`# [1]`,
  `# [2]`) and refer to the tags as `` `[1]` ``. Don't use "the third line".
- Each exercise sits at the end of its chapter, and its solution is in
  `Solutions/NN_slug/README.md`.
- Banned phrases: the list in `tools/data/banned_phrases.txt` (starter list:
  "it's worth noting", "simply", "obviously", "delve"); `uv run tip lint` flags them.

---

## Chapter status

`STATUS.md` tracks every chapter through these passes:

| Status | Meaning |
|---|---|
| Outline | Headings and the point of each section, approved by me |
| Drafted | Claude's full draft, all listings running, markers filled |
| Edited | My own line-by-line edit pass is complete |
| Reviewed | Claude's review (and any outside review) applied, facts and citations checked |
| Final | Builds clean in every format; I have read the rendered page |

A chapter moves forward only when its gate passes. Only I mark a chapter Edited
or Final.

## Editing passes and learning from my edits

**Every edit I make is a lesson.** When I change a sentence, flag one, or ask for
a rewrite, in the same turn:

1. Name the fault in one line.
2. Decide whether it is **local** (a fact fixed, a name changed: say "local"
   and stop) or **general** (a habit of the draft that recurs).
3. Record a general one in `edit_log.md` as a *candidate*, with the before and after.
4. Search the other chapters for the same fault and list the sites.
5. Say in your reply what you learned and where you recorded it.

A candidate seen a **second time in a different chapter** becomes a *rule*:
move it into "Writing style" above (or "Code style"), then apply it across the
book on request. Rules I reject go to the "Retired" section of `edit_log.md`
and are never proposed again.

When I say I'm starting to edit a chapter, run `/edit-start NN`. When I say I'm
done, run `/edit-done NN`. The start is recorded as a local tag
(`edit-start-NN`) and as a commit hash in `STATUS.md`, because a tag doesn't
reach a new clone or a cloud session. `/apply-edit-rules` applies the rules.

## Reviews

`/review-chapter NN` writes the review and `/apply-review NN` applies what I
accepted. Both follow these rules:

- A **review** reads a chapter as the target reader would, knowing only what the
  earlier chapters said, and lists each place where that reader would stop: an
  undefined term, a jump in logic, a claim without support, a listing that doesn't
  show what the prose says. Save it to `reviews/NN_slug.md`.
- **Treat every review finding as a hypothesis.** Reviewers, Claude included,
  invent faults. Test each finding against the chapter and a real run before
  editing, then add a `## Verdicts` section to the review file, one line per item:
  applied or rejected, with the evidence.
- For fact-checking, use a fresh agent that hasn't seen the drafting, so the work
  doesn't grade itself.

## The verify loop

After editing a chapter, run `uv run tip verify-ch NN`. It does:

1. Extract listings into `build/examples/`.
2. Run `ruff` and the type checker against `build/examples/` (not a scratch file:
   its config differs).
3. Run every listing, update `#:` markers, and fail on an unexpected exception.
4. Run the tests.
5. Lint the chapter (`tools/check_chapters.py`): headings, leftovers, listing
   widths, citation keys, image links, banned phrases
   (`tools/data/banned_phrases.txt`).
   **TODO: build** the data-manifest and cross-reference checks.
6. **TODO: build** the prose linter (`vale`).

Then check `git diff Chapters/`: marker updates can change a chapter's text.
Before committing a change that other chapters depend on (a renamed listing, a
helper in `utils/`, a moved heading), run the whole-book `uv run tip verify`.
`uv run tip check` is the fast gate (extract check, lint, markers).

Built: `tools/tip.py`, the task runner (`uv run tip help`). The tools' own
tests are in `tools/tests/` (`uv run tip test`).

## Building the book

- Site: static HTML from the Markdown ([pandoc / MkDocs / Quarto]), deployed to
  [GitHub Pages].
- PDF via [pandoc + Typst]. EPUB via pandoc.
- Figures are SVG files in `resources/images/`. A generated figure has a script
  in `tools/figures/`: edit the script, never the SVG.
- The introduction includes an honest statement of how Claude was used.

## Traps (learned the hard way)

Add one entry each time something costs real time. Date each entry.

- [2026-12-21] Google Docs' Markdown export escapes `= - + . : ( ) _` and
  more with backslashes, and writes equations as bare lines of LaTeX with
  every backslash doubled. Don't fix these by hand or with ad hoc `sed`: run
  `uv run tip normalize`, which knows which escapes Markdown still needs
  (start of line, `\|` in tables, `\*`, `\[` before `(`).
- [2026-12-21] The Bioinformatics chapters came from chat-generated lecture
  notes. Look for chat leftovers ("Would you like me to...", "CopyEdit",
  "Suggested Emojis") and for equations pasted as garbled MathML text
  (`max⁡{0F(i−1,…`). `uv run tip lint` finds the first kind; read the second.
- [2026-12-22] Eckel's repository is CC BY-NC-ND 4.0: changed versions of his
  files can't be shared, and this repository is public. Use his methods, but
  write our own text, and don't paste his files in.
- [2026-12-21] Rename a chapter with `git mv` in a commit of its own, before
  any edit, so git follows the file's history across the rename.

## Pointers

- `.claude/README.md`: the skills, what each is for, and where they came from.
- `STATUS.md`: chapter status.
- `edit_log.md`: candidates, rules, and retired rules from my edits.
- `reviews/`: review files with verdicts.
- `data/MANIFEST.yaml`: every dataset's provenance.
- `references.bib`: every citation, each with a DOI or PMID.
- `source_material/`: my talks, papers, and notes to draw from.
- `source_material/drafting/`: seed prompts cut from chapter tops.
- `tools/data/`: `norun.txt`, `banned_phrases.txt`, `lint_skips.txt`.
- `reviews/2026-12-21_import_notes.md`: what the reformat changed and what it left.
