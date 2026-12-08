# err4f5-resolution: every entry of Knuth's Volume 4 Fascicle 5 errata, resolved

> Investigation research/errata/err4f5-resolution/ of the knuth-fascicles inventory: 4 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/research/errata/err4f5-resolution/

Investigation `research/errata/err4f5-resolution/`.

# err4f5-resolution: every entry of Knuth's Volume 4 Fascicle 5 errata, resolved

- **Record**: [`research/errata/err4f5-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f5-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f5-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/README.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f5-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 213 err4f5 errata resolved into rows; 169 observed against the pf5a-c drafts, 44 provisional | [`inventory/errata/err4f5.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f5.textxt/); data/standing.tsv |
| [2](#finding-2) | observation | Printed v4f5 = draft + 0 (MPR text/exercises), +155 (MPR answers), +26 (7.2.2 text/exercises), +170 (7.2.2 answers), +62 (7.2.2.1 text/exercises), +104 (7.2.2.1 answers) | README anchors via tools/draftfind.py |
| [3](#finding-3) | observation | err4f5 ordinal 79 head names exercise 139 on page 161; the content is exercise 319 (pf5c draft p.99) | sources/knuth/errata/err4f5.textxt line ~617; sources/cache/fasc5c.txt |
| [4](#finding-4) | observation | inventory/errata/err4f4.textxt rows carry work = v4f2 although the file is the Fascicle 4 errata (build_rows.py hard-codes it) | [`research/errata/err4f4-resolution/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/build_rows.py) work field |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_at.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/answer_at.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/build_rows.py)
- [`tools/draftfind.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/draftfind.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/entries.py)
- [`tools/make_annotations.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f5-resolution/tools/make_annotations.py)
