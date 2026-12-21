# Chapter Title in Title Case

<!-- File: Chapters/NN_Part--Topic.md. The number lives in the file name,
never in this heading. Delete these comments as you write. -->

Open with the biological question this chapter answers, before any code.

## A Section

Introduce a *term* once, in italics, with its definition. Cite a disputable
claim [@key], with the entry in references.bib carrying a DOI or PMID.
Name the genome build and database release the first time you use them.

```python
# gc_content.py
def gc_fraction(seq: str) -> float:  # [1]
    """Fraction of G and C in a DNA sequence."""
    seq = seq.upper()
    return (seq.count("G") + seq.count("C")) / len(seq)  # [2]


print(f"{gc_fraction('ATGCGC'):.2f}")
#:
```

`[1]` and `[2]` tag the lines the prose talks about. The bare `#:` is filled
by `uv run tip markers NN --update` from a real run: never type output by
hand.

```python
# gc_content.py (continued)
for seq in ["GGCC", "ATAT"]:
    print(f"{seq}: {gc_fraction(seq):.2f}")
#:
```

A `(continued)` block adds to the same file, so prose can sit between the
parts of one program.

## Exercises

1. An exercise. Its solution goes in `Solutions/NN_Part--Topic/README.md`.
