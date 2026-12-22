---
name: apply-edit-rules
description: Apply the rules promoted from the author's own edits (edit_log.md) to other chapters, counting how often each rule fires. Use when asked to apply the edit log, the learned rules, or "my edits" to a chapter or the whole book.
---

# Apply the learned rules

Use only the entries under "Promoted to rules" in `edit_log.md`. Candidates have
been seen once, and Retired rules were rejected. If nothing is promoted yet, say
so and stop.

**Scope.** Edit directly for up to three named chapters. For more, first report
how many places each rule would change, with three real before-and-after
examples per rule, and wait for a go-ahead. Then work one chapter at a time.

**At each place:**

1. Read the rule's original before-and-after pair, not just its one-line form.
   The pair shows what the author meant.
2. Change the sentence only if it has the same fault. When it is unclear, leave
   it and count it as skipped.
3. Keep the claim the same. A smoother sentence that says something stronger
   than the evidence is a new error. Watch "may", "associated with", and "in
   mice".

Leave alone: code blocks, `#:` markers, equations, sequences, quotations,
citations, headings, and any chapter with an open editing pass.

**Stop and report** if one rule fires more than about 40 times in a chapter or
makes up most of the edits. It is probably stated too broadly, and the author
should narrow it.

Finish with `uv run tip verify-ch NN` for each chapter. Report, per chapter,
how often each rule fired, what was skipped, and any rule to narrow or retire.
