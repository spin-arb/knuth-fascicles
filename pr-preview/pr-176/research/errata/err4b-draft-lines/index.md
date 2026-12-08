# err4b-draft-lines

> Investigation research/errata/err4b-draft-lines/ of the knuth-fascicles inventory: 6 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/errata/err4b-draft-lines/

Investigation `research/errata/err4b-draft-lines/`.

# err4b-draft-lines

- **Record**: [`research/errata/err4b-draft-lines/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4b-draft-lines/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4b-draft-lines/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4b-draft-lines/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Of the 66 err4b rows located only by Volume 4B page and line, 46 are read on their mapped pf5a/pf5b/pf5c/pf6a draft folio (43 at or near the stated line, 3 by page); 20 have no counterpart reading (16 pages with no draft counterpart, 4 readings absent). | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv); [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc5a-ps-gz),fasc5b.ps.gz,fasc5c.ps.gz,fasc6a.ps.gz — Assumes: 4B page = draft folio + section/region offset (research/inventory/v4b-printed-units/data/segments.tsv) |
| [2](#finding-2) | observation | Volume 4B keeps the drafts' line breaks on the checked pages: 38 of 43 confirmed readings are on exactly the stated line, 3 one line off, 1 two lines off, 1 read on the page image. | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv) — Assumes: line counts discount the running head, draft footer date and margin-only lines of pdftotext -layout |
| [3](#finding-3) | observation | 21 err4b page-line rows lie inside a numbered answer or exercise (7.2.2 answers 58, 66; 7.2.2.1 answers 109-445 and exercises 141, 429; 7.2.2.2 answer 367); their item now names it, and each lies within that item's v4b sidecar page extent. | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv); [`inventory/units/v4b/*.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4b/*.exercises.tsv) — Assumes: the draft's item numbering equals 4B's in these sections (v4b-printed-units) |
| [4](#finding-4) | observation | Volume 4B page xiv is the Digges/Kode Vicious epigraph page: pf5a prints that epigraph as its own front page (folio vi) with the readings err4b :8 replaces; err4b :8 rises to observed. | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv) — Assumes: the hardcover's epigraph is the pf5a epigraph (same quotations) |
| [5](#finding-5) | obstruction | err4b :5-:7, :9, :104, :122 and :231-:244 cannot be checked against any free draft: 4B's preface, contents, MPR answers 132-144, Appendices B-E and index have no draft counterpart, and :122's reference postdates pf5c. | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv) |
| [6](#finding-6) | idea | err4b :77 (step C9 of Algorithm C) and :78 (Theorem J) could carry alg-C and thm-J items, which this investigation's frozen rule did not allow. | [`research/errata/err4b-draft-lines/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/data/verdicts.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/tools/check.py)
- [`tools/workbench.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-draft-lines/tools/workbench.py)
