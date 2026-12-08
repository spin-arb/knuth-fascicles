# all2-prepre-resolution: log

> Investigation research/errata/all2-prepre-resolution/ of the knuth-fascicles inventory: 5 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/errata/all2-prepre-resolution/

Investigation `research/errata/all2-prepre-resolution/`.

# all2-prepre-resolution: log

- **Record**: [`research/errata/all2-prepre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all2-prepre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all2-prepre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all2-prepre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all2-prepre resolves completely: 541 of 541 entries (230 bugs, 172 amendments, 136 improvements, 3 plans), 408 observed and 133 provisional, every head re-derived by an independent extraction (545 of 545 agree). | [`inventory/errata/all2-prepre.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all2-prepre.ps.gz/*.tsv); [`research/errata/all2-prepre-resolution/tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/tools/check_heads.py) — Assumes: the pinned contents spans hold for the printings the list covers |
| [2](#finding-2) | oracle | Volume 2 answer-page anchors: 69 (page, section) pairs for 22 answer sections, monotone in contents order with 0 violations; 3.1, 3.4.2, 4.2.1, 4.3.2 and 4.5.1 are anchored for the first time. | [`research/errata/all2-prepre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/data/answer-anchors.tsv); tools/answer_sections.py — Assumes: errata lists record exercise and answer changes of one exercise on the same day |
| [3](#finding-3) | operation | 13 exercise-answer pairs of this list (14 answer rows) place answers in 3.1, 3.3.2, 3.3.3, 3.3.4, 3.4.2, 4.2.1, 4.3.1, 4.3.2, 4.4, 4.5.2, 4.6.1 and 4.6.3 without any answer-page source. | [`research/errata/all2-prepre-resolution/data/pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/data/pairs.tsv) — Assumes: as above |
| [4](#finding-4) | observation | Answer 32 on p.571 precedes 3.3.3's answer 3 on p.572, so pp.569-571 carry 3.3.2's answers; all2-pre.ps.gz:121 (p.569, provisional 3.3.3) is probably 3.3.2. | all2-prepre.ps.gz heads 'Page 571 improvement to answer 32', 'Page 572 new answer' (3.3.3-3 by its pair) — Assumes: answer 32 belongs to 3.3.2 (3.3.3's numbering has reached only 3 by p.572) |
| [5](#finding-5) | observation | With the new anchors rule S decides all2-pre.ps.gz:122 (p.579, 3.3.4), err2.textxt:103 (p.693, 4.6.3) and err2.textxt:104 (p.697, 4.6.3); not applied here. | [`research/errata/all2-prepre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/data/answer-anchors.tsv) — Assumes: rule S as frozen for all2-pre |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/tools/answer_sections.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all2-prepre-resolution/tools/heads.py)
