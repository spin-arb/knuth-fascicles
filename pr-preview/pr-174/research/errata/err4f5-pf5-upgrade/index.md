# err4f5-pf5-upgrade

> Investigation research/errata/err4f5-pf5-upgrade/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/errata/err4f5-pf5-upgrade/

Investigation `research/errata/err4f5-pf5-upgrade/`.

# err4f5-pf5-upgrade

- **Record**: [`research/errata/err4f5-pf5-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f5-pf5-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f5-pf5-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f5-pf5-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 31 of the 44 provisional err4f5 rows find their replaced reading or named item on the pf5a/pf5b/pf5c page predicted by the observed zone offsets (29 on the mapped folio, 2 one folio away, 1 on the pair of folios a two-page entry names); err4f5 now has 200 of 213 rows observed. | [`research/errata/err4f5-pf5-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/data/verdicts.tsv); [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc5a-ps-gz),fasc5b.ps.gz,fasc5c.ps.gz — Assumes: offsets from research/inventory/v4f5-printed-units/data/page-zones.tsv |
| [2](#finding-2) | observation | The pdftotext layer of the pf5 drafts prints every equation number as "()" and keeps fi/fl ligatures as single glyphs, so a plain-phrase search misses replaced readings that are present (e.g. "Further simplifications now arise", pf5c folio 45; "find a subset", pf5c folio 2); page images settle equation numbers. | sources/cache/fasc5c.txt (derived, not committed); [`research/errata/err4f5-resolution/tools/draftfind.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/draftfind.py) |
| [3](#finding-3) | observation | pf5a's MPR exercises and answers stop at 131; printed v4f5 exercises and answers 132-134 have no free draft, so err4f5.textxt:16 and :96 cannot be settled from drafts. | [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc5a-ps-gz) folios 26 and 50 |
| [4](#finding-4) | observation | pf5c's puzzles-in-the-answers pages (folios 253-255) carry no picture for answer 431, consistent with err4f5.textxt:214 ("include a missing answer ... see answer 431"); printed p.360 maps to the draft index, so the row's page stays provisional. | [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc5c-ps-gz) folios 253-256 |
| [5](#finding-5) | open-question | The remaining 13 provisional err4f5 rows need the printed 2019 fascicle (front matter, index, p.26, p.205, p.253, p.360) or are post-print additions with no draft; no free source is known to settle them. | [`research/errata/err4f5-pf5-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/data/verdicts.tsv) standing=provisional |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/tools/check.py)
- [`tools/draftpage.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-pf5-upgrade/tools/draftpage.py)
