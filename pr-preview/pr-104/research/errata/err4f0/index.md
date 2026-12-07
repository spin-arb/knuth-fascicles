# err4f0: every entry of Knuth's Volume 4 Fascicle 0 errata, resolved

> Investigation research/errata/err4f0/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/research/errata/err4f0/

Investigation `research/errata/err4f0/`.

# err4f0: every entry of Knuth's Volume 4 Fascicle 0 errata, resolved

- **Record**: [`research/errata/err4f0/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f0/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f0/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f0/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f0.textxt has 99 entry heads: 4 worked examples on page 0.666 and 95 errata (30 bugs, 44 amendments, 21 improvements, 0 plans); all 95 resolved in inventory/errata/err4f0.textxt/. | sources/knuth/errata/err4f0.textxt; [`research/errata/err4f0/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/tools/entries.py) |
| [2](#finding-2) | operation | Printed v4f0 page = pf0b draft page + 46 for 7.1.1 text and exercises, + 103 for its answers; = pf0c draft page + 97 for 7.1.2 text, + 96 for its exercises, + 143 for its answers. Checked against the rating of exercise 83 and 20 more answer or exercise heads. | [`research/errata/err4f0/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/README.md) page map; [`inventory/units/pf0b/7.1.1.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0b/7.1.1.exercises.tsv); [`inventory/units/pf0c/7.1.2.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0c/7.1.2.exercises.tsv) — Assumes: assumes constant offsets inside each region; page breaks near region boundaries may shift by one |
| [3](#finding-3) | observation | err4f0's own index lines bound Section 7.1.1 to printed pages 47-96 and place Harvard's Computation Laboratory at pages 104, 126 and 184, matching the offsets. | sources/knuth/errata/err4f0.textxt index lines |
| [4](#finding-4) | counterexample | A resolver that treats Algorithm H as the median-label algorithm of 7.1.1 would mislink entry 19: the fascicle's Algorithm H on page 30 realises degree sequences and belongs to the Chapter 7 introduction. | err4f0.textxt:19; [`inventory/concepts/algorithm-7-1-1h.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-1h.toml) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/tools/entries.py)
