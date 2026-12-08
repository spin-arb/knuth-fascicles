# LOG: errata-resolution--v1-v3-answer-numbering

> Investigation research/errata/v1-v3-answer-numbering/ of the knuth-fascicles inventory: 3 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/v1-v3-answer-numbering/

Investigation `research/errata/v1-v3-answer-numbering/`.

# LOG: errata-resolution--v1-v3-answer-numbering

- **Record**: [`research/errata/v1-v3-answer-numbering/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/v1-v3-answer-numbering/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/v1-v3-answer-numbering/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/v1-v3-answer-numbering/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | operation | Pooling the observed answer rows and anchors of all three current-edition errata lists of a volume, plus within-section answer order (rule N), iterated to a fixed point, decides 217 answer-page rows of Volumes 1-3 to one section (205 raised to observed, 12 placed or corrected), with order and numbering pre-checks at 0 violations. | [`research/errata/v1-v3-answer-numbering/tools/place.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/tools/place.py); data/decisions.tsv; data/precheck.tsv — Assumes: answers follow contents order and, within a section, exercise order; the three lists of an edition share pagination (corroborated by 0 violations) |
| [2](#finding-2) | counterexample | err3.textxt:40 (p.615, answer 45) is 5.1.4's new answer 45, not 5.2's: a page anchor on a shared page placed it wrongly; the anchor table's row "615 5.2 A3 err3.textxt:40" rests on that placement. | [`research/errata/v1-v3-answer-numbering/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/README.md); [`inventory/errata/all3-pre.ps.gz/p584-747.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all3-pre.ps.gz/p584-747.tsv) (all3-pre:103-105) — Assumes: none beyond rule N |
| [3](#finding-3) | conjecture | Appendix C names a program by its algorithm's section, so an answer-page "Program 2.3.1C, 572-573" can sit in a later section's answers; all1-prepre:551 (p.572, answer 12) contradicts the 2.3.1 anchor otherwise. Anchors from Appendix C programs should not decide answer sections alone. | [`research/errata/v1-v3-answer-numbering/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/LOG.md) (14:25Z, 14:40Z); [1-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-1-appc-ps-gz) — Assumes: the head's page and answer number are right as printed |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/place.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-answer-numbering/tools/place.py)
