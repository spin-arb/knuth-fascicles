# all2-pre-resolution: log

> Investigation research/errata/all2-pre-resolution/ of the knuth-fascicles inventory: 4 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/errata/all2-pre-resolution/

Investigation `research/errata/all2-pre-resolution/`.

# all2-pre-resolution: log

- **Record**: [`research/errata/all2-pre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all2-pre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all2-pre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all2-pre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all2-pre resolves completely: 165 of 165 entries (35 bugs, 108 amendments, 22 improvements), 128 observed and 37 provisional, every head re-derived by an independent extraction (169 of 169 agree). | [`inventory/errata/all2-pre.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all2-pre.ps.gz/*.tsv); [`research/errata/all2-pre-resolution/tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/tools/check_heads.py) — Assumes: the pinned contents spans describe the printings the list covers |
| [2](#finding-2) | oracle | Volume 2 answer-page anchors: 54 (page, section) pairs for 17 answer sections, monotone in contents order with 0 violations. | [`research/errata/all2-pre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/data/answer-anchors.tsv); tools/answer_sections.py — Assumes: an Appendix C label on an answer page names the exercise's section (corroborated by the 0-violation order test) |
| [3](#finding-3) | operation | Seven exercise-answer pairs (same exercise number, same date) place answers in 3.2.2, 4.2.2 (2), 4.4, 4.5.2, 4.5.3 and 4.5.4 without any answer-page source. | [`research/errata/all2-pre-resolution/data/pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/data/pairs.tsv) — Assumes: errata lists record exercise and answer changes made together |
| [4](#finding-4) | observation | The p.7 head (exercise 3.1-1) is printed out of page order between pp.xi and xiii; its page agrees with the exercise it changes. | all2-pre.ps.gz rendered p.3 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/tools/answer_sections.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-pre-resolution/tools/heads.py)
