# LOG: fascicle-inventory--v4a-printed-units

> Investigation research/inventory/v4a-printed-units/ of the knuth-fascicles inventory: 7 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/research/inventory/v4a-printed-units/

Investigation `research/inventory/v4a-printed-units/`.

# LOG: fascicle-inventory--v4a-printed-units

- **Record**: [`research/inventory/v4a-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4a-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4a-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/LOG.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.1.1/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.1.2/), v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.1.3/), v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.1.4/), v4a [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2/), v4a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.1/), v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.2/), v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.3/), v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.4/), v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.5/), v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.6/), v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-132/works/v4a/7.2.1.7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4a-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Volume 4A keeps each draft section's text page breaks: one offset per section (7.1.1 +46, 7.1.2 +96, 7.1.3 +132, 7.1.4 +202, 7.2.1.1 +280, 7.2.1.2 +318, 7.2.1.3 +354, 7.2.1.4-5 +390, 7.2.1.6 +440, 7.2.1.7 +486) carries all 114 text anchors with a draft counterpart but one (7.2.1.6, +441) | data/segments.tsv; data/anchors.tsv |
| [2](#finding-2) | observation | 4A's answers drift by one page in alternation against the 7.1.x and 7.2.1.1 drafts (for example 7.1.1 +483/+484) and keep one offset in 7.2.1.2-7.2.1.7 | data/segments.tsv |
| [3](#finding-3) | observation | All 167 answer anchors on errata rows whose section was assigned only provisionally (numbering restarts) fall in draft order on their section's offsets, corroborating those assignments | data/anchors.tsv (row_standing provisional, verdict in-span) |
| [4](#finding-4) | observation | Printed 4A pages 2-16 of Chapter 7 are pf0a folios 2-16 page for page (publisher sample) | data/section7-pages.tsv |
| [5](#finding-5) | observation | Print-only in 4A: 7.1.3 exercise 219 and answers 218-219, 7.2.1.3 exercise 111, 7.2.1.4 answer 73, 7.2.1.5 Algorithm P (2023) | data/anchors.tsv (no-draft-item) |
| [6](#finding-6) | observation | 4A's Algorithm I (7.1.1) is pf0b's Subroutine I of Algorithm H; 4A's Algorithm W (7.2.1.1, steps on p.291) is an unlettered pf2a procedure on folio 11 that the pf2a record does not list | data/anchors.tsv; sources/cache/fasc0b.txt folio 24, fasc2a.txt folio 11 |
| [7](#finding-7) | observation | Figure numbers run chapter-wide and were renumbered between the 7.2.1.x drafts and 4A (7.2.1.6: 61-62 against pf4a's 36-42); printed figure numbers are not assigned | data/anchors.tsv (fig-not-identity) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/tools/check20.py)
- [`tools/section7_pages.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4a-printed-units/tools/section7_pages.py)
