# all1-prepre-resolution: log

> Investigation research/errata/all1-prepre-resolution/ of the knuth-fascicles inventory: 4 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/all1-prepre-resolution/

Investigation `research/errata/all1-prepre-resolution/`.

# all1-prepre-resolution: log

- **Record**: [`research/errata/all1-prepre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all1-prepre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all1-prepre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all1-prepre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all1-prepre.ps.gz answer pages resolved: 225 rows (115 bugs, 49 amendments, 61 improvements), 57 observed (38 rule S, 12 pairs, 7 Answers zone) and 168 provisional by numbering and topic; 382 other entries handed off from all1-prepre.ps.gz:5. | [`inventory/errata/all1-prepre.ps.gz/p465-618.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p465-618.tsv); [`research/errata/all1-prepre-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/README.md) — Assumes: pagination fixed across printings (as tested in v1-v3-contents-units) |
| [2](#finding-2) | operation | 11 exercise/answer pairs from all1-prepre extend the Volume 1 answer anchors to 126 (T1: 0 violations), giving 1.2.9 and 2.3 their first anchors and widening 1.2.6 to pp.485-491 and 1.3.3 to pp.522-527; 7 all1-pre/err1 answer rows raised by rule S. | [`research/errata/all1-prepre-resolution/data/{pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/data/{pairs.tsv),answer-anchors.tsv,upgrades.tsv} — Assumes: errata lists record exercise and answer changes made together |
| [3](#finding-3) | observation | Appendix C's "Program C" labelled 2.3.1 on pp.572-573 is not in 2.3.1's answers: 2.3.1's answers 30-31 (p.570) and 37 (p.571) precede an answer 12 on p.572. Appendix C labels a program by the section of the algorithm it implements, so program-labelled A1 anchors can misplace a page; these two are excluded from rule S. | [`inventory/errata/all1-prepre.ps.gz/p465-618.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all1-prepre.ps.gz/p465-618.tsv) rows 550-551; [`inventory/errata/err1.textxt/p465-616.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1.textxt/p465-616.tsv) (p.570 rows); [`research/errata/all1-prepre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/LOG.md) — Assumes: answer numbers increase within a section's answers |
| [4](#finding-4) | unknown | Volume 1 answer sections still without an anchor: 1.2.5, 1.2.8, 1.3.1, 1.4.1, 1.4.2, 1.4.5, 2.2.1, 2.3.4.3, 2.3.4.6, 2.6; the other program-labelled Appendix C anchors are unchecked against answer numbering. | [`research/errata/all1-prepre-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/README.md) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/answer_sections.py)
- [`tools/apply_upgrades.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/apply_upgrades.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/heads.py)
- [`tools/pairs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-prepre-resolution/tools/pairs.py)
