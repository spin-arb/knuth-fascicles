# all1-prepre-chapter1: log

> Investigation research/errata/all1-prepre-chapter1/ of the knuth-fascicles inventory: 2 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/errata/all1-prepre-chapter1/

Investigation `research/errata/all1-prepre-chapter1/`.

# all1-prepre-chapter1: log

- **Record**: [`research/errata/all1-prepre-chapter1/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all1-prepre-chapter1/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all1-prepre-chapter1/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter1/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all1-prepre-chapter1/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter1/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all1-prepre.ps.gz front matter and Chapter 1 resolved: 217 rows (10 front matter, 207 on pp.1-231; 77 bugs, 46 amendments, 94 improvements), 209 observed and 8 provisional on shared section-start pages; handoff from all1-prepre.ps.gz:222. | [`inventory/errata/all1-prepre.ps.gz/p0-xix.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p0-xix.tsv); [`inventory/errata/all1-prepre.ps.gz/p1-231.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p1-231.tsv); [`research/errata/all1-prepre-chapter1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter1/README.md) — Assumes: pagination fixed across printings (as tested in v1-v3-contents-units) |
| [2](#finding-2) | operation | Reading the list's mathematics in a pdftotext dump garbles signs, subscripts, exponents and accents; re-reading on 150 dpi page images corrected 37 of 217 summaries before rows were built. Summaries of formula changes need the page image, not the text layer. | [`research/errata/all1-prepre-chapter1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter1/README.md) (Method) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-chapter1/tools/build_rows.py)
