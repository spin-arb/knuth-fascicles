# all3-pre-resolution: log

> Investigation research/errata/all3-pre-resolution/ of the knuth-fascicles inventory: 4 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/errata/all3-pre-resolution/

Investigation `research/errata/all3-pre-resolution/`.

# all3-pre-resolution: log

- **Record**: [`research/errata/all3-pre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all3-pre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all3-pre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all3-pre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all3-pre resolves completely: 136 of 136 entries (36 bugs, 66 amendments, 34 improvements), 104 observed and 32 provisional, every head re-derived by an independent extraction (140 of 140 agree). | [`inventory/errata/all3-pre.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all3-pre.ps.gz/*.tsv); [`research/errata/all3-pre-resolution/tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/tools/check_heads.py) — Assumes: the pinned contents spans describe the printings the list covers |
| [2](#finding-2) | oracle | Volume 3 answer-page anchors: 47 (page, section) pairs for 17 answer sections, monotone in contents order with 0 violations. | [`research/errata/all3-pre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/data/answer-anchors.tsv); tools/answer_sections.py — Assumes: an Appendix C label on an answer page names the exercise's section (corroborated by the 0-violation order test) |
| [3](#finding-3) | operation | Four exercise-answer pairs place answers in 5.1.2, 5.1.4, 5.3.4 and 6.2.2 without any answer-page source; the 5.3.4 pair ties the answer to a same-day text change that cites it. | [`research/errata/all3-pre-resolution/data/pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/data/pairs.tsv) — Assumes: errata lists record exercise and answer changes made together |
| [4](#finding-4) | observation | The p.458 head (new exercise 50 of 6.2.2) is printed out of page order after p.486; p.426's exercise 28 and p.458's exercise 50 sit on shared start pages and are decided by the rule that exercises close a section. | all3-pre.ps.gz rendered p.8 — Assumes: the Volume 3 contents spans pinned at research/errata/v1-v3-contents-units/data/contents-v3.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/tools/answer_sections.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-pre-resolution/tools/heads.py)
