# errata-resolution--all1-prepre-chapter1: the front-matter and Chapter 1 entries of Knuth's earliest Volume 1 errata

**Question.** Resolve the roman-page and Chapter 1 text-page entries (pp.1-231) of the archival
list `all1-prepre.ps.gz` ("Earliest errata to Volume 1 (3rd edition)": the changes Knuth kept from
the first printing of 1997 to January 2011; all made in later printings) into
`inventory/errata/all1-prepre.ps.gz/p0-xix.tsv` and `p1-231.tsv`. This is the first part of the
382-entry handoff of [all1-prepre-resolution](../all1-prepre-resolution/README.md).

**Frozen rule and budget:** [LOG.md](LOG.md) (frozen at 05:53Z before any in-scope entry body was
read).

## Method

Source: `sources/registry.tsv` row `all1-prepre.ps.gz`, fetched into the gitignored
`sources/cache/`, digest match, rendered with `gs -q -sDEVICE=pdfwrite`. Heads are the committed
`research/errata/all1-prepre-resolution/data/heads.tsv`; re-running that investigation's
`tools/heads.py` on the fresh rendering gives an identical table. Bodies were read first in a
`pdftotext -layout` dump, then every list page holding an in-scope entry (pdf pages 3-18) was read
again on 150 dpi Ghostscript page images, which corrected 37 summaries whose mathematics the
text dump had garbled (signs, subscripts, exponents, accents). `data/annotations.psv` holds
`ord|spec|nature|concepts|summary` for each entry; `tools/build_rows.py` (the all1-prepre builder
with the answer-zone logic removed, zone widened to pp.0-231) joins them with the heads and decides
standing from the printed contents spans (`research/errata/v1-v3-contents-units`).

One extension of the shared-page rule: a page where several units start (p.107: 1.2.11 and
1.2.11.1; p.202: 1.4.3 and 1.4.3.1 after 1.4.3's opening) admits any of them or the unit before;
p.1, where nothing precedes Chapter 1, is not shared.

## Result

217 rows, dated 24 April 1997 to 7 January 2011: front matter 10 (6 amendments, 2 bugs, 2
improvements), pp.1-231 207 (75 bugs, 40 amendments, 92 improvements).

| standing | basis | rows |
|---|---|---|
| observed | front matter (work-level unit, page item) | 10 |
| observed | page inside one contents span | 187 |
| observed | shared start page, side decided by a named item (exercises close a section; a named section line or equation) | 12 |
| provisional | shared start page, bare page | 8 |

209 observed, 8 provisional (pp.75, 87 (two), 107, 186, 202 (three)). Ten rows link existing
concept records: `combinatorial-number-system` (exercise 56 of 1.2.6), `perfect-shuffle` (exercise
29 of 1.3.3, where the doubling permutation becomes the perfect shuffle), `subroutine` (3),
`coroutine` (2), `interpretive-routine` (3).

## Checks

- Heads re-extracted from the digest-checked source: identical to the committed table on all
  columns compared (ord, pdf page, kind, page, location, date, width, printed key).
- Every in-scope list page read on page images (not only a sample); the seeded sample of 20
  (seed 20261208: ords 13, 35, 47, 64, 72, 86, 98, 119, 135, 137, 140, 142, 151, 158, 162, 163, 170,
  172, 177, 219) agrees on kind (bug mark, slanted or upright head), page and location for all 20.
- `python3 software/validate/validate.py`: 0 problems. Author check only; no second reader.

## Findings for others

- Three entries are printing-specific in the list's own words: p.53 (12th to 14th printings only),
  p.139 line -4 (one entry for the 1st-2nd printings, one for the 3rd-5th) and p.211 line -5 (3rd-5th
  printings). They are recorded like the others; the schema has no printing-range field, so the
  restriction lives in `location` and the summary.
- Several entries are typographic instructions rather than text substitutions (p.54 Fig. 8 caption
  point size, p.166 formula spacing, p.195 group spacing in (3), p.167 Table 1's first line).

## Handoff

Still unresolved in all1-prepre: entries 222-379 (Chapter 2 text pages, pp.232-464; next row
`all1-prepre.ps.gz:222`, p.233) and 605-611 (Appendices A-C and the index). The same builder
applies with its zone filter widened; Chapter 2 start pages shared with a previous section need the
same named-item check. No second reader yet for either all1-prepre take.

## Rebuild

From the repository root, with the source in `sources/cache/` as above:
`python3 -I research/errata/all1-prepre-chapter1/tools/build_rows.py`.
