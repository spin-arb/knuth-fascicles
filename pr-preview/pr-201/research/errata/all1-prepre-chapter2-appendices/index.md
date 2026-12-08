# all1-prepre-chapter2-appendices: log

> Investigation research/errata/all1-prepre-chapter2-appendices/ of the knuth-fascicles inventory: 2 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/errata/all1-prepre-chapter2-appendices/

Investigation `research/errata/all1-prepre-chapter2-appendices/`.

# all1-prepre-chapter2-appendices: log

- **Record**: [`research/errata/all1-prepre-chapter2-appendices/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all1-prepre-chapter2-appendices/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all1-prepre-chapter2-appendices/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter2-appendices/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all1-prepre-chapter2-appendices/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter2-appendices/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all1-prepre.ps.gz Chapter 2, appendices and index resolved: 165 rows (158 on pp.233-457, 7 on pp.620-629; 72 bugs, 20 amendments, 72 improvements, 1 plan), 159 observed and 6 provisional on shared section-start pages; the list is now resolved in full (607 of 607 entries). | [`inventory/errata/all1-prepre.ps.gz/p232-464.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p232-464.tsv); [`inventory/errata/all1-prepre.ps.gz/p619-630.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p619-630.tsv); [`research/errata/all1-prepre-chapter2-appendices/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter2-appendices/README.md) — Assumes: pagination fixed across printings (as tested in v1-v3-contents-units), except the index start page moved by the 27th printing (ord 609) |
| [2](#finding-2) | observation | Volume 1 gained its Appendix C (Index to Algorithms and Theorems, pp.628-629) in the 27th printing (list entry dated 6 January 2011), moving the index from p.628 to p.630; index-page errata keyed before then use the older page. | all1-prepre.ps.gz:609; all1-prepre.ps.gz:611; [`research/errata/all1-prepre-chapter2-appendices/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter2-appendices/README.md) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter2-appendices/tools/build_rows.py)
