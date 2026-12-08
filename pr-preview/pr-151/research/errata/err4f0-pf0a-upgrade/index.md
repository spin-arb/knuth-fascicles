# err4f0-pf0a-upgrade

> Investigation research/errata/err4f0-pf0a-upgrade/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/research/errata/err4f0-pf0a-upgrade/

Investigation `research/errata/err4f0-pf0a-upgrade/`.

# err4f0-pf0a-upgrade

- **Record**: [`research/errata/err4f0-pf0a-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f0-pf0a-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f0-pf0a-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f0-pf0a-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Reading each provisional err4f0 entry on the zone-mapped page of the free 2008 drafts raises 28 of 30 rows to observed (16 by the replaced reading, 11 by the named item, 1 by its anchor); err4f0 is now 93 of 95 observed. | [`research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv); [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-151/sources/#src-fasc0a-ps-gz),fasc0c.ps.gz — Assumes: zone offsets of research/errata/err4f0-draft-align |
| [2](#finding-2) | observation | Printed v4f0 and pre-fascicle 0a agree line for line, not only page for page, in the Chapter 7 introduction (pp.3-44 = folios 3-44), its answers (pp.135-150 = folios 48-63) and front-matter page ix (= draft folio ix, the end of the draft Preface to Volume 4); pf0c folio 6 matches printed p.102 at line -17, consistent with the +96 text offset. | [`research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv) — Assumes: line counts read by eye on pdftotext -layout output, discounting margin-index-only lines and display fragments |
| [3](#finding-3) | observation | Two err4f0 rows have no draft counterpart: printed x line 4 (Harary, Graph Theory, 1968; the draft has no folio x and prints that citation only as the fascicle-preface epigraph on folio iv) and printed 8 line 20 (Annals of Math.; absent from draft folios 7-9). | [`research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv) rows :12, :14 |
| [4](#finding-4) | observation | The earlier automated page readings of err4f0 (draft-errata-align-4f0-4a) agree with every one of the 11 in-range rows they could decide (10 readings found, :14 not found); the 17 rows they left page-only are decided here by eye. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0-readings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0-readings.tsv); [`research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv) — Assumes: the comparison was made after the verdicts were written |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-pf0a-upgrade/tools/check.py)
