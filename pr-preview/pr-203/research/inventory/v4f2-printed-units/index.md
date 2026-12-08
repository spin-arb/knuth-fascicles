# LOG: fascicle-inventory--v4f2-printed-units

> Investigation research/inventory/v4f2-printed-units/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v4f2-printed-units/

Investigation `research/inventory/v4f2-printed-units/`.

# LOG: fascicle-inventory--v4f2-printed-units

- **Record**: [`research/inventory/v4f2-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4f2-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4f2-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/), pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/), v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4f2-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Printed v4f2 tiles as page 0 (Chapter 7 note), 7.2.1.1 1-38/39, 7.2.1.2 39-75, answers 76-100 and 101-121, index 122-; all four offsets observed | data/page-zones.tsv; data/errata-anchors.tsv |
| [2](#finding-2) | observation | All 127 comparable err4f2 item anchors agree with the draft numbering (114 exact, 13 within span); the earlier off-by-one/two verdicts in prefascicles-2a-2b were algorithm step spans and G2.1, now resolved | data/errata-anchors.tsv; [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv) |
| [3](#finding-3) | observation | pf2a records no Table 1, but the rendered draft names Table 1 on folio 23, where err4f2.textxt:27 puts it in print | sources/cache/fasc2a.txt; fasc2a.ps.gz |
| [4](#finding-4) | conjecture | Printed p.39 holds both the end of 7.2.1.1 (draft folio 39 has only ten lines) and the opening of 7.2.1.2 | err4f2.textxt:44, :45; sources/cache/fasc2a.txt folio 39 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/tools/check20.py)
