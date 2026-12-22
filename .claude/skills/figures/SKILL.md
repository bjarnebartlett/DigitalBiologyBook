---
name: figures
description: Rules for making or changing a figure in the book, covering file location, generator scripts, labels, captions, color, and checking the result. Use before creating or editing any image in resources/images/ or script in tools/figures/.
---

# Figures

**Files.** A figure is `resources/images/NN_short_name.svg`, linked from a chapter
as `![Figure N.M: Caption](../resources/images/NN_short_name.svg)`. A plot or any
generated figure has a script, `tools/figures/NN_short_name.py`, that writes the
SVG. Change the script and rerun it; never edit its output. Create
`tools/figures/` with the first script. `Figure 1.1` is an older PNG with no
source, waiting to be redrawn.

**Who says what.** Labels name the parts. The caption says in one or two
sentences what the figure shows. The prose explains it. Don't draw the caption
inside the image, where it would appear twice.

**Placement.** Put a figure beside the text that prepares the reader for it, not
at the top of the chapter. The text must refer to every figure.

**Data figures**

- Follow chapter 06, *Figures as Arguments*. The book's own figures have to
  practise what that chapter teaches.
- Show the data points when there are few. State n, and what the error bars are.
- Label axes with units. Say when an axis is logarithmic or doesn't start at 0.
- Read from files in `data/`, set the seed, and record the source in the
  manifest. If the data are made up to illustrate a point, the caption says so.
- Never use color alone to carry meaning, and avoid pairing red with green.

**Diagrams**

- Mark 5'/3' and N/C ends, strand, and direction. Say "not to scale" if it isn't.
- Use one arrow style per meaning, and explain it (activates, inhibits, becomes).
- Give the SVG a `viewBox` and a `<title>` that describes it for screen readers.

**Other people's figures.** Don't copy one from a paper or website unless its
license allows it, and then credit it in the caption. Redrawing the idea from
the data, with a citation, is usually better.

**Check.** Convert the SVG to PNG at page width and look at it: overlapping text,
cut-off labels, print too small to read. Then run `uv run tip lint NN`, which
fails on a missing image.
