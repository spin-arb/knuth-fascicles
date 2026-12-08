# err1-2e-resolution: log

> Investigation research/errata/err1-2e-resolution/ of the knuth-fascicles inventory: 3 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/errata/err1-2e-resolution/

Investigation `research/errata/err1-2e-resolution/`.

# err1-2e-resolution: log

- **Record**: [`research/errata/err1-2e-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err1-2e-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err1-2e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err1-2e-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err1-2e.ps.gz is resolved row by row: 507 of 507 entries (111 bug, 379 amendment, 17 plan) have a row in inventory/errata/err1-2e.ps.gz/ in Volume 1 2nd-edition units, all observed: 7 in the section their own text names, 1 answer between two 1.2.11.2 anchors, 7 in v1e2:2.3 between the 2.3.2 and 2.3.4.2 anchors, 262 text rows and 18 front/back-matter rows at work level v1e2 (section unknown), 211 answers in v1e2:answers, 1 in v1e2:index; 19 rows link existing concepts. | [`inventory/errata/err1-2e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1-2e.ps.gz/*.tsv); [`research/errata/err1-2e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/LOG.md); tools/check.py output 0 problems — Assumes: Knuth's list is in list order by page within each zone (pages are not monotone at ords 393-394 and 434-435 in the answers, so list order is ordinal order) |
| [2](#finding-2) | observation | Only 7 entries of err1-2e name their own section: in the text ord 216 (a quotation before Section 2.3.2, p.332) and 224 (the heading of 2.3.4.2, p.371); in the answers 282 (exercise 1.1-3), 287 (exercise 1.2.2-3), 357 (Section 1.2.11.1), 358 and 360 (1.2.11.2). Ords 459-460 name Section 2.3.4.3 only as what follows them. Without a free contents of the 2nd edition, section placement of 262 text rows is not recoverable from the list alone. | [`research/errata/err1-2e-resolution/data/anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/data/anchors.tsv); LOG.md 08:24Z |
| [3](#finding-3) | observation | The heads' printed width marks err1-2e's zones exactly: 7.8 for front matter and text (ords 4-280), 7.2 for the answers (ords 281-497), 7.8 again for appendices and index (ords 498-510). | [`research/errata/archival-edition-changes/data/err1-2e.heads.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/archival-edition-changes/data/err1-2e.heads.tsv) column pwidth |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/tools/build_rows.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-resolution/tools/check.py)
