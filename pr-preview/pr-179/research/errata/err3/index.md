# err3: every entry of Knuth's Volume 3 errata

> Investigation research/errata/err3/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/errata/err3/

Investigation `research/errata/err3/`.

# err3: every entry of Knuth's Volume 3 errata

- **Record**: [`research/errata/err3/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err3/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err3/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err3/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err3.textxt has 59 entry heads: 4 page-0.666 worked examples and 55 errata (24 bugs, 19 amendments, 12 improvements, 0 plans); all 55 resolved in inventory/errata/err3.textxt/. | sources/knuth/errata/err3.textxt; [`research/errata/err3/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3/tools/entries.py) |
| [2](#finding-2) | observation | The err4f2 counterexample holds: err3 also has four page-0.666 examples, so skip by page 0.666, not by first entry. | err3.textxt:1-4 |
| [3](#finding-3) | observation | Entry 27 (p.493-494, 'Program P') coincides in pages with Program 6.3T on the Appendix C sheet; the head's program letter and the sheet disagree. | err3.textxt:27; [`inventory/units/v3/6.3.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/6.3.toml) prog-T — Assumes: assumes the sheet's pages are right |
| [4](#finding-4) | observation | 34 of 55 rows cannot be placed in a section from the sheet's item spans alone; a free Volume 3 page-to-section table is the lever. | [`inventory/errata/err3.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3.textxt/) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3/tools/entries.py)
