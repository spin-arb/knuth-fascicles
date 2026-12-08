# err4b: the hardcover page-line rows read on the free pf5/pf6 drafts

Investigation `errata-resolution--err4b-draft-lines` (8 December 2026). The err4b inventory
(errata-resolution--err4b-resolution) recorded one obstruction: 66 rows are located only by a
printed Volume 4B page and line (`err4b-resolution/data/hardcover-check.tsv`), and with no copy
of 4B those lines could not be tied to a numbered item or checked. fascicle-inventory--v4b-printed-units
has since shown that 4B keeps each draft section's page breaks (one offset per section and region,
`v4b-printed-units/data/segments.tsv`). So each 4B page maps to one folio of the free pre-fascicles
pf5a (MPR), pf5b (7.2.2), pf5c (7.2.2.1) and pf6a (7.2.2.2), and the stated line can be read there.

## Result

| verdict | rows | meaning |
|---|---|---|
| confirmed | 43 | the reading the entry replaces or attaches to is on the mapped folio, at or near the stated line |
| page | 3 | found on the counterpart page, but the head gives no absolute line (:21 counts from Table 2, :78 names Theorem J) or the page is front matter (:8) |
| absent | 4 | the draft has the page but not the reading (:5, :6 preface; :7 running head; :122 a reference added after the draft) |
| no-draft | 16 | no draft counterpart: :9 contents, :104 MPR answers past the draft's 131, Appendices B, D, E (:231-:242), index (:243, :244) |

**Line for line.** Of the 43 confirmed rows, 38 sit on exactly the line Knuth names (counted in
text lines, without the running head, the draft's footer date and margin-only index lines; relative
heads such as "line 2 after Table 1" counted from their anchor), 3 are one line off (:70, :77,
:171), 1 is two lines off (:123), and :199 was read on the page image (the bottom line holds the
answer's five illustrations). The hardcover therefore keeps the drafts' line breaks as well as their
page breaks on these pages, as err4f7-pf7a-upgrade found for v4f7 and pf7a.

**Items.** 21 rows now name the numbered item the line lies in, in place of a page and line:
answers 7.2.2-58 and 66; 7.2.2.1 answers 109, 113 (two rows), 143, 147 (two), 156, 172 (three),
262, 266, 294, 309, 323 and 445; 7.2.2.2 answer 367; and 7.2.2.1 exercises 141 and 429 (both
continuing from the previous draft page). Each lies inside the 4B page extent that the v4b sidecar
gives for that item. Text lines outside a numbered item keep their page-line item; so do :77 (step
C9 of Algorithm C) and :78 (Theorem J), which the frozen rule does not move to `alg-`/`thm-` items.

**Standing.** :8 rises from `provisional` to `observed`: pf5a prints the Digges epigraph as a
front page of its own (folio vi) with both replaced spellings, so 4B page xiv is that epigraph
page, ahead of the contents on xv (:9). :7, on the same page, stays `provisional`: the draft page
has no running head to compare. Every other in-range row was already `observed` for its unit and
stays so.

**Drafts differ, as expected.** :123's replaced "20 G&mu;" reads 29 G&mu; in pf5c, so the hardcover
had already changed that number once; the row stays confirmed on the phrase. :122's Stong
reference and :104's "Theorem 10" are in no draft.

| product | content |
|---|---|
| `inventory/errata/err4b.textxt/*.tsv` | item of 21 rows, standing of 1 row; nothing else |
| `data/verdicts.tsv` | per row: draft, folio, draft line, cue, verdict, item and standing before/after, what was read |
| `tools/workbench.py` | reading aid: an entry with its mapped draft page, lines counted top and bottom |
| `tools/apply.py` | applies the verdicts' item and standing (refuses unexpected values; idempotent) |
| `tools/check.py` | independent re-check: vendored digest; every head's page and location; every cue on its folio within 3 lines; every changed item inside its sidecar extent (66/66) |

**Rebuild hazard.** `research/errata/err4b-resolution/tools/build_rows.py` regenerates the err4b
TSVs from its annotations and would undo these 22 field changes; after any rebuild, rerun
`tools/apply.py`.

Rebuild: fetch fasc5a/5b/5c/6a.ps.gz, check digests against `sources/registry.tsv`, `zcat`, repair
glyph names with `research/errata/err4f7-resolution/tools/fix_glyph_names.py`,
`gs -sDEVICE=pdfwrite`, `pdftotext -layout` into `/tmp/drafts` (folio = PDF page minus 6, 5, 6, 8).
Then `python3 -I research/errata/err4b-draft-lines/tools/apply.py research/errata/err4b-draft-lines/data/verdicts.tsv inventory/errata/err4b.textxt`
and `python3 -I research/errata/err4b-draft-lines/tools/check.py`.

Method, rule and accounting: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).
