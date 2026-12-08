# err3-1e-resolution: log

> Investigation research/errata/err3-1e-resolution/ of the knuth-fascicles inventory: 5 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/errata/err3-1e-resolution/

Investigation `research/errata/err3-1e-resolution/`.

# err3-1e-resolution: log

- **Record**: [`research/errata/err3-1e-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err3-1e-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err3-1e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err3-1e-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err3-1e.ps.gz is resolved row by row: 705 of 705 entries (171 bug, 515 amendment, 19 plan) have a row in inventory/errata/err3-1e.ps.gz/ in Volume 3 1st-edition units, all observed: 6 in the section their own text names, 145 in Chapter 5 (v3e1:5) between anchors of different Chapter 5 sections, 290 text rows and 12 front/back-matter rows at work level v3e1 (section unknown), 251 answers in v3e1:answers, 1 in v3e1:index; 44 rows link existing concepts. | [`inventory/errata/err3-1e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3-1e.ps.gz/*.tsv); [`research/errata/err3-1e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/LOG.md); tools/check.py output 0 problems — Assumes: Knuth's list is in page and line order (checked on the heads, except ords 389-390, below) |
| [2](#finding-2) | observation | Only 8 entries of err3-1e name their own section (anchors): ord 76 (5.1.4, p.72), 75 and 100 (5.2.1, p.105), 223 (5.4, p.267), 351 (6.2.4 begins on p.471), and in the answers 503/518 (answers of 5.2.1 on p.605) and 611 (answer 5.5-3, p.665). Far more entries cite other sections, but as cross-references. Without a free contents of the 1st edition, section placement inside Chapter 6 and before p.72 is not recoverable from the list alone. | [`research/errata/err3-1e-resolution/data/anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/data/anchors.tsv); LOG.md 08:01Z rule A1-A3, 08:03Z A4-A5 |
| [3](#finding-3) | observation | Ords 389 and 390 (bugs of 30 Jan 1998) print pages 585 and 586 but stand between p.534 and p.537 in the list and concern hashing Tables 3 and 4; the printed pages are probably misprints for 535 and 536 (not verifiable without the 1st edition). Rows keep the printed page. | sources/cache/err3-1e.layout.txt (rendering of the pinned err3-1e.ps.gz); [`research/errata/err3-1e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/LOG.md) — Assumes: that the list is otherwise in page order |
| [4](#finding-4) | observation | Three plans in err3-1e were not carried out in Volume 3's 2nd edition: a Section 6.2.5 on randomized data structures (ords 7, 343) and a Section 6.6 on persistent data structures (ords 7, 446); the 2nd-edition contents end Chapter 6 at 6.5. Their rows record that in incorporated; every other row is unknown. | [`research/errata/v1-v3-contents-units/data/contents-v3.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/data/contents-v3.tsv) (v3-contents-scan) |
| [5](#finding-5) | observation | err3-1e contains much of Volume 3's 2nd edition in draft: the switch of Eulerian-number notation from runs to descents (pp.35-48), the Shellsort increment notation h_(t-1)..h_0 with Incerpi-Sedgewick, Sedgewick and Pratt sequences and Theorem I (pp.85-105), oracle renamed adversary (pp.200-220, 633-637), universal hashing (new exercises 71-76 and their answers), Robin Hood and last-come-first-served hashing, associative block designs, and new history (Hebrew Book of Formation, Li Shan-Lan, Zuse's Plankalkul insertion sort, Lehmer's 1960 binary search, Thue's 1910-1912 trees and tries, Pareto and Gini). | [`inventory/errata/err3-1e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3-1e.ps.gz/*.tsv) summaries |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/tools/build_rows.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err3-1e-resolution/tools/check.py)
