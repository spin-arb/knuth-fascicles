# v4a-printed-units-second-reader: second reading of the Volume 4A printed unit records

> Investigation research/verify/v4a-printed-units-second-reader/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/verify/v4a-printed-units-second-reader/

Investigation `research/verify/v4a-printed-units-second-reader/`.

# v4a-printed-units-second-reader: second reading of the Volume 4A printed unit records

- **Record**: [`research/verify/v4a-printed-units-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v4a-printed-units-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v4a-printed-units-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4a-printed-units-second-reader/README.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.2.1.4/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v4a-printed-units-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4a-printed-units-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 128 OEIS citations of Volume 4A pages (123 entries), independent of the errata anchors, agree with the v4a records' section spans in 142 of 145 page tests and with 16 of the 19 item placements they name (of the others: one citation error, one record gap now filled, one unresolved); the 3 span misses are citation errors (A014552 p.2; A035614/A139764 p.82) | data/results.tsv; README.md (Result) |
| [2](#finding-2) | correction | v4a 7.2.1.4 exercise 73 (print-only) is on p.415: exercise 72 is on 415 and 7.2.1.5 starts on 415; OEIS A066633/A322762/A322763 cite pp.415, 761 for "7.2.1.5 Problem 73(b)", which fits 7.2.1.4 exercise 73 and not 7.2.1.5's (439/779) | [`inventory/units/v4a/7.2.1.4.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4a/7.2.1.4.exercises.tsv); data/results.tsv |
| [3](#finding-3) | observation | OEIS A367951 cites 7.2.1.6 exercise 76's answer on p.800; the record has 799 (draft folio 64, +735, with answers 71-75 named on 799); unresolved, one secondary witness | data/results.tsv; [`inventory/units/v4a/7.2.1.6.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4a/7.2.1.6.exercises.tsv) |
| [4](#finding-4) | observation | 15 OEIS entries cite "Vol. 4A, Table A-1, page 778"; the records put Appendix A on 818-821 (publisher contents) and p.778 in 7.2.1.5's answers 64-72, with no table recorded there | data/citations.tsv; [`inventory/units/v4a/appendix-a.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4a/appendix-a.toml); [`inventory/units/v4a/7.2.1.5.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4a/7.2.1.5.exercises.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4a-printed-units-second-reader/tools/compare.py)
- [`tools/extract.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4a-printed-units-second-reader/tools/extract.py)
- [`tools/fetch.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4a-printed-units-second-reader/tools/fetch.py)
