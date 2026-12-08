# LOG: fascicle-inventory--v4f3-printed-units

> Investigation research/inventory/v4f3-printed-units/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/research/inventory/v4f3-printed-units/

Investigation `research/inventory/v4f3-printed-units/`.

# LOG: fascicle-inventory--v4f3-printed-units

- **Record**: [`research/inventory/v4f3-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4f3-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4f3-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/v4f3/7.2.1.3/), v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/v4f3/7.2.1.4/), v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/v4f3/7.2.1.5/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4f3-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Printed v4f3 tiles as page 0 (Chapter 7 note), 7.2.1.3 1-35, 7.2.1.4 36-61, 7.2.1.5 61-86, answers 87-109, 110-124 and 124-143, index 144-; text offsets +0/+36 and pf3b answer offset +59 observed per section | data/page-zones.tsv; data/errata-anchors.tsv |
| [2](#finding-2) | observation | The 7.2.1.3 answers are not one zone: answers 70 and 77 (draft folios 49-50) are at +52, answers 2-62 and 107 at +51 | data/errata-anchors.tsv (err4f3.textxt:130-132); data/errata-anchors.attempt1.tsv |
| [3](#finding-3) | observation | Two err4f3 heads name an item number that the draft gives to a different item on the same page: 'exercise 34' on p.35 is draft exercise 104; 'answer 9' step V4 on p.89 is draft answer 12 | data/errata-anchors.tsv hand_reading; sources/cache/fasc3a.txt folios 35, 38 |
| [4](#finding-4) | conjecture | err4f3.textxt:67 keys exercise 19 to p.54 though its neighbours 18 and 21 are keyed to p.55 and the draft has it on folio 19 (= p.55); unexplained | data/errata-anchors.tsv |
| [5](#finding-5) | observation | pf3b records one Fig. 35 (folio 37) but the rendered draft captions a second illustration 'Fig. 35' in exercise 28 (folios 44-45); err4f3 renames it Fig. 56 and it falls at pp.80-81 | sources/cache/fasc3b.txt folios 44-45; err4f3.textxt:99-101, :178 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/tools/check20.py)
