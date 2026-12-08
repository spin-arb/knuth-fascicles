# err4b-resolution: every entry of Knuth's Volume 4B errata, resolved

> Investigation research/errata/err4b-resolution/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/errata/err4b-resolution/

Investigation `research/errata/err4b-resolution/`.

# err4b-resolution: every entry of Knuth's Volume 4B errata, resolved

- **Record**: [`research/errata/err4b-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4b-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4b-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/README.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4b [§appendix-a Appendix A: Tables of Numerical Quantities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/appendix-a/), v4b [§appendix-b Appendix B: Index to Notations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/appendix-b/), v4b [§appendix-c Appendix C: Index to Algorithms and Theorems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/appendix-c/), v4b [§appendix-d Appendix D: Index to Combinatorial Problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/appendix-d/), v4b [§appendix-e Appendix E: Answers to Puzzles in the Answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/appendix-e/), v4b [§front-matter Front matter (title, copyright, contents and other roman pages)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/front-matter/), v4b [§index Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/index/), v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/mpr/), v4b [§notes-on-exercises Notes on the Exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/notes-on-exercises/), v4b [§preface Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/preface/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/7.2.2/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/7.2.2.1/), v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4b/7.2.2.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4b-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4b.textxt has 244 entry heads: 4 worked examples on page 0.666 and 240 errata (114 bugs, 104 amendments, 22 improvements, 0 plans); all 240 are resolved in inventory/errata/err4b.textxt/ (237 observed, 3 provisional). | sources/knuth/errata/err4b.textxt; [`research/errata/err4b-resolution/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/tools/build_rows.py) |
| [2](#finding-2) | observation | The publisher's Volume 4B contents give start pages: Preface v, Notes on the Exercises xi, MPR 1, 7.2.2 30, 7.2.2.1 65, 7.2.2.2 185, Answers 370, Appendices A-E 656/660/666/667/671, Index and Glossary 674; the section starts agree with pf8a's contents page, and err4b.textxt has the comment "ANSWERS BEGIN ON PAGE 370". | [`research/errata/err4b-resolution/data/sources.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/data/sources.tsv); sources/knuth/errata/err4b.textxt line 665 — Assumes: one retrieval of a dynamic page |
| [3](#finding-3) | observation | Volume 4B answer pages by section, from the restarts of err4b's own answer numbering: Notes and MPR answers on 370-397 (MPR answers up to 144), 7.2.2 on 398-411 (answers 10-69), 7.2.2.1 on 419-548 (answers 20-449), 7.2.2.2 on 549-653 (answers 5-521); the boundaries 397/398, 412-418 and 548/549 are not pinned to a line. | [`research/errata/err4b-resolution/data/sections.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/data/sections.tsv) — Assumes: answers follow the section order of the contents |
| [4](#finding-4) | observation | No err4b entry repeats an err4f5 or err4f6 entry: no change body pairs at difflib ratio 0.98, and at 0.9 only one-line rating changes pair, by template. err4b begins at the 2022 hardcover (earliest dates 2022-07-23 and 2022-08-15). | [`research/errata/err4b-resolution/tools/carryover.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/tools/carryover.py); [`research/errata/err4b-resolution/data/carryover.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/data/carryover.tsv) |
| [5](#finding-5) | observation | Two head anomalies: ordinal 186 prints work code a4b for 4b (page 532); ordinal 151 prints the date (23.3.16) with a one-digit month. After \bye the file lists 23 minor changes "not listed above" and one pending article; they are not macro entries and have no rows. | sources/knuth/errata/err4b.textxt lines 1376, 2211-2238 |
| [6](#finding-6) | obstruction | 66 err4b rows are located only by printed page and line; without a copy of Volume 4B (not freely available) those lines cannot be tied to a numbered item or checked. | [`research/errata/err4b-resolution/data/hardcover-check.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/data/hardcover-check.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/tools/build_rows.py)
- [`tools/carryover.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/tools/carryover.py)
