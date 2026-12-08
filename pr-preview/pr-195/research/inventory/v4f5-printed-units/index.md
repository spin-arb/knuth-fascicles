# LOG: fascicle-inventory--v4f5-printed-units

> Investigation research/inventory/v4f5-printed-units/ of the knuth-fascicles inventory: 6 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/v4f5-printed-units/

Investigation `research/inventory/v4f5-printed-units/`.

# LOG: fascicle-inventory--v4f5-printed-units

- **Record**: [`research/inventory/v4f5-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4f5-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4f5-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/LOG.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/mpr/), v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/7.2.2/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/7.2.2.1/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4f5-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Printed v4f5 tiles as MPR 1-27, 7.2.2 28-61, 7.2.2.1 63-181, answers 182-359 (MPR 182-205, 7.2.2 206-223, 7.2.2.1 224-359), index 361-; all six draft-to-print offsets observed (6-70 exact errata anchors each) | data/page-zones.tsv; data/errata-anchors.tsv |
| [2](#finding-2) | observation | 152 of 153 comparable err4f5 item anchors land on the page the draft numbering predicts (135 exact, 17 within span); 1 divergence (err4f5.textxt:213, answer-416 pictures on p.359) | data/errata-anchors.tsv |
| [3](#finding-3) | observation | The printed MPR had 133 or 134 exercises against pf5a 131 (answer 133 on p.205; 135-136 added as new on p.27); 132-134 have no draft counterpart | err4f5.textxt:17,18,96; [`inventory/units/v4f5/mpr.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f5/mpr.toml) |
| [4](#finding-4) | counterexample | inventory/units/pf5b/7.2.2.toml gives 7.2.2 pages 1-27, but pf5b folio 1 is an MPR stub page; 7.2.2 opens on folio 2 | sources/cache/fasc5b.txt PDF p.6-7 (fasc5b.ps.gz) |
| [5](#finding-5) | observation | Equation numbers in the pf5 drafts render as () under pdftotext -layout, so equation-keyed errata (8 in err4f5) cannot be matched by number | sources/cache/fasc5b.txt line ~1063 |
| [6](#finding-6) | observation | The same offset method should give v4b (Volume 4B) section-to-draft alignment once err4b rows exist, and the v4f6 printed units under the concurrent investigation | this README |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/tools/check20.py)
