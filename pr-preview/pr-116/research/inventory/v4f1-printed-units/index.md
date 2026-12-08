# v4f1-printed-units

> Investigation research/inventory/v4f1-printed-units/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/research/inventory/v4f1-printed-units/

Investigation `research/inventory/v4f1-printed-units/`.

# v4f1-printed-units

- **Record**: [`research/inventory/v4f1-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4f1-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4f1-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/v4f1/7.1.3/), v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/works/v4f1/7.1.4/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4f1-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | The 2008 drafts pf1a and pf1b map onto the printed Fascicle 1 (2009) with one constant offset per zone: 7.1.3 text and exercises +0, 7.1.4 text and exercises +70, 7.1.3 answers +78, 7.1.4 answers +108; 63 of 68 testable err4f1 locators (exercises, answers, a step, a figure, 8 equations) land exactly, 4 one page later where the draft item continues over a page break | [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv); data/draft-equation-pages.tsv — Assumes: agreement on tested items; untested pages can differ |
| [2](#finding-2) | observation | Answer 58 of 7.1.3 drifts by one page: the draft answer ends on p.81 (answer 59 opens p.82) but err4f1 keys the end of answer 58 to printed p.160 = 82 + 78 | [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv) (err4f1.textxt:73); [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1a-ps-gz) pp.81-82 — Assumes: the printed layout of answer 58 is longer than the draft's |
| [3](#finding-3) | observation | Every exercise and answer number the errata name agrees with the drafts' numbering; the errata add exercise 218 (7.1.3, p.70) and 265 (7.1.4, p.148), so the first printing had 217 and 264 | [`inventory/units/v4f1/7.1.3.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f1/7.1.3.exercises.tsv); [`inventory/units/v4f1/7.1.4.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f1/7.1.4.exercises.tsv); err4f1.textxt:31, :62 — Assumes: no other renumbering between draft and print (none is visible in the 70 tested locators) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align_4f1.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/tools/align_4f1.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/tools/build_units.py)
- [`tools/eq_pages.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/tools/eq_pages.py)
