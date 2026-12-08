# all1-pre-resolution: log

> Investigation research/errata/all1-pre-resolution/ of the knuth-fascicles inventory: 5 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/research/errata/all1-pre-resolution/

Investigation `research/errata/all1-pre-resolution/`.

# all1-pre-resolution: log

- **Record**: [`research/errata/all1-pre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all1-pre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all1-pre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all1-pre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | oracle | Volume 1 answer-page anchors: 109 (page, section) pairs for 29 answer sections, monotone in contents order with 0 violations; any page strictly between two anchors of one section carries only that section's answers. | [`research/errata/all1-pre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/data/answer-anchors.tsv); tools/answer_sections.py — Assumes: an Appendix C label on an answer page names the exercise's section (corroborated by the 0-violation order test) |
| [2](#finding-2) | operation | Pairing an answer-page erratum with the text-page erratum of the same exercise number (same day, or the same evident change) places the answer in a section without any answer-page source; 16 pairs across all1-pre and err1. | [`research/errata/all1-pre-resolution/data/pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/data/pairs.tsv) — Assumes: errata lists record exercise and answer changes made together |
| [3](#finding-3) | observation | all1-pre.ps.gz resolved: 183 rows (34 bugs, 118 amendments, 31 improvements), 139 observed and 44 provisional (38 answers by numbering and topic, 5 bare lines on shared start pages, the Answers' epigraph page). | [`inventory/errata/all1-pre.ps.gz/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-pre.ps.gz/) — Assumes: pagination fixed across printings (as tested in v1-v3-contents-units) |
| [4](#finding-4) | observation | The 21 March 2021 Bernoulli sign change (B_1 = +1/2) touches 1.2.9, 1.2.11.2, its answers, Appendix A Table 3 and Appendix B in one sweep; err1 rows on Bernoulli material postdate it. | [`inventory/errata/all1-pre.ps.gz/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-pre.ps.gz/) rows 68, 75-86, 149-153, 182, 184 |
| [5](#finding-5) | unknown | Volume 1 answer sections with no anchor: 1.2.5, 1.2.8, 1.2.9, 1.3.1, 1.4.1, 1.4.2, 1.4.5, 2.2.1, 2.3.4.3, 2.3.4.6, 2.6; 38 all1-pre and 47 err1 answer rows stay provisional. all1-prepre.ps.gz (before 2011) is the next source of pairs. | [`research/errata/all1-pre-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/README.md) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/tools/answer_sections.py)
- [`tools/apply_err1.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/tools/apply_err1.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/tools/heads.py)
