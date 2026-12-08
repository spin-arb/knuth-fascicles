# err2-2e-answer-pairing: log

> Investigation research/errata/err2-2e-answer-pairing/ of the knuth-fascicles inventory: 5 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/errata/err2-2e-answer-pairing/

Investigation `research/errata/err2-2e-answer-pairing/`.

# err2-2e-answer-pairing: log

- **Record**: [`research/errata/err2-2e-answer-pairing/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err2-2e-answer-pairing/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err2-2e-answer-pairing/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err2-2e-answer-pairing/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 171 of the 250 answer-page rows of err2-2e.ps.gz are placed in the Volume 2 2nd-edition sections whose exercises they answer: 129 observed (85 rows paired with their exercise's change by number and date or topic, 44 strictly between two anchors of one section) and 42 provisional by subject; 79 stay in v2e2:answers. | [`inventory/errata/err2-2e.ps.gz/p516-658.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz/p516-658.tsv); [`research/errata/err2-2e-answer-pairing/data/{pairs`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/data/{pairs),provisional,changes}.tsv; tools/check.py 0 problems — Assumes: a section's answers are contiguous in the Answers block, in contents order |
| [2](#finding-2) | observation | The 87 answer anchors of err2-2e are monotone in page against the 2nd-edition contents order (0 violations), and placed answer numbers never decrease across pages within a section (0 inversions). | [`research/errata/err2-2e-answer-pairing/data/anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/data/anchors.tsv); tools/check.py output |
| [3](#finding-3) | observation | Two of Knuth's plans in err2-2e reached the 3rd edition and one did not: Algorithm 4.3.3C became T and Theorem 4.3.3C became B (3rd-edition Appendix C lists 4.3.3T and Theorems 4.3.3A, B only), but Section 4.2.3 (double precision), planned for elimination, remains (3rd-edition contents p.246; Appendix C Programs 4.2.3A, D, M). | 2-appc.ps.gz pp.735-736; [`research/errata/v1-v3-contents-units/data/contents-v2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/data/contents-v2.tsv); [`inventory/errata/err2-2e.ps.gz`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz) rows 216, 252, 253 — Assumes: Appendix C of the 3rd edition lists every algorithm and theorem |
| [4](#finding-4) | observation | err2-2e's new exercises 3.1-21 and 4.5.4-43 and the algorithmic answer 4.7-8 are in the 3rd edition (all2-prepre rerates 3.1-21 from its err2-2e rating 42 and corrects 4.5.4-43's S_m; Appendix C lists Algorithm 4.7G on answer page 720). | all2-prepre.ps.gz heads 'Page 9 the rating of exercise 21', 'Page 416 line 3 of exercise 43'; 2-appc.ps.gz p.736 |
| [5](#finding-5) | counterexample | Exercise numbers did not always survive from the 2nd to the 3rd edition of Volume 2: the 3rd edition's 4.5.4-41 has an f(1000;10) in line 11, absent from err2-2e's seven-line new exercise 41, and 3rd-edition 4.6.4-68 is rated M45 where err2-2e's new 68 is HM30. Joining v2e2:<s>:ex-N to v2:<s>:ex-N by number alone is unsafe. | all2-prepre.ps.gz head 'Page 416 line 11 of exercise 41'; all2-pre.ps.gz head 'Page 523 rating of exercise 68'; err2-2e.ps.gz pp.398, 505 new exercises |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/tools/check.py)
- [`tools/pairs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/tools/pairs.py)
- [`tools/place.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/tools/place.py)
- [`tools/third_refs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-answer-pairing/tools/third_refs.py)
