# LOG: fascicle-inventory--v4f4-printed-units

> Investigation research/inventory/v4f4-printed-units/ of the knuth-fascicles inventory: 5 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/v4f4-printed-units/

Investigation `research/inventory/v4f4-printed-units/`.

# LOG: fascicle-inventory--v4f4-printed-units

- **Record**: [`research/inventory/v4f4-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4f4-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4f4-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4f4/7.2.1.6/), v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4f4/7.2.1.7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4f4-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Printed v4f4 tiles as 7.2.1.6 2-47 (pf4a +2), 7.2.1.7 48-75 (pf4b +48), answers 76-105 (+30) and 106-111 (+78), index 112-; all four offsets observed | data/page-zones.tsv; data/errata-anchors.tsv |
| [2](#finding-2) | observation | All 43 comparable err4f4 item anchors agree with the draft numbering (38 exact, 5 within an answer's span); the 11 item-less 7.2.1.6 rows page-read exactly on the predicted draft folio | data/errata-anchors.tsv; data/page-readings.tsv |
| [3](#finding-3) | observation | err4f4.textxt:66 (bottom of p.105) is a 2007 continuation of answer 45 placed after the last 7.2.1.6 answer, not a locator of answer 45 | sources/knuth/errata/err4f4.textxt:550-551 |
| [4](#finding-4) | conjecture | Printed p.1 carries the Chapter 7 note on where the opening sections are published (same-day 2006/2007 -> 2008/2009 change as err4f2's page-0 note); the err4f4 row :8 belongs to v4f4:7, not v4f4:7.2.1.6 | err4f4.textxt:8; err4f2.textxt:9; err4f3 page-0 row |
| [5](#finding-5) | observation | First-printing figure numbers equal the drafts' (Fig. 36 p.15, Fig. 44 p.57); later printings add 21 (7.2.1.6) and 20 (7.2.1.7) | err4f4.textxt:12, :32 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/tools/check20.py)
- [`tools/page_reading.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/tools/page_reading.py)
