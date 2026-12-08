# err4b-second-reader: second reading of the err4b errata rows

> Investigation research/verify/err4b-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/verify/err4b-second-reader/

Investigation `research/verify/err4b-second-reader/`.

# err4b-second-reader: second reading of the err4b errata rows

- **Record**: [`research/verify/err4b-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/err4b-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/err4b-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/err4b-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | An independent re-parse of err4b.textxt agrees with all 240 inventory rows on printed key, kind, date, page and unit, and independently reproduces the answer-section spans (MPR 370-397, 7.2.2 398-411, 7.2.2.1 419-548, 7.2.2.2 549-653) from the answer numbers in the heads. | [`research/verify/err4b-second-reader/tools/reparse.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/tools/reparse.py); [`research/verify/err4b-second-reader/data/parta.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/data/parta.tsv) — Assumes: the publisher contents page as retrieved 2026-12-07 (same digest as the first reader's) |
| [2](#finding-2) | observation | A seeded read of 40 err4b rows (seed 20261207) against the TeX bodies found 40/40 agreeing on kind, item, nature, summary and concept links. | [`research/verify/err4b-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/README.md) |
| [3](#finding-3) | operation | Scan every errata row whose item carries a page line (:l<n>) against its location text: a locator counted from a table, footnote or equation is not a page line and must not become one. | [`research/verify/err4b-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/README.md) (rows 21, 24, 28 repaired) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/reparse.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/tools/reparse.py)
- [`tools/show.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/err4b-second-reader/tools/show.py)
