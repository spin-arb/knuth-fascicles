# LOG: fascicle-inventory--v4b-printed-units

> Investigation research/inventory/v4b-printed-units/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/inventory/v4b-printed-units/

Investigation `research/inventory/v4b-printed-units/`.

# LOG: fascicle-inventory--v4b-printed-units

- **Record**: [`research/inventory/v4b-printed-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/v4b-printed-units/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/v4b-printed-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/LOG.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4b/mpr/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4b/7.2.2/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4b/7.2.2.1/), v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/v4b/7.2.2.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/v4b-printed-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Volume 4B keeps each draft section's page breaks: one offset per section and region (MPR +0, 7.2.2 +28, 7.2.2.1 +64, 7.2.2.2 +184; answers +343, +362, +296, +364) carries all 158 err4b anchors with a draft counterpart (145 first page, 13 continuation) | data/segments.tsv; data/anchors.tsv |
| [2](#finding-2) | observation | The carried regions tile 4B with its contents: 7.2.2 answers 398-415, 7.2.2.1 answers 416-548, 7.2.2.2 answers 549-655 before Appendix A at 656 | data/segments.tsv; [`research/errata/err4b-resolution/data/sections.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4b-resolution/data/sections.tsv) |
| [3](#finding-3) | observation | 4B's MPR has at least 144 exercises (pf5a 131): exercise 135 on p.27, answers 133-144 on 394-397 have no draft counterpart | data/anchors.tsv (no-draft-item rows) |
| [4](#finding-4) | conjecture | MPR answers on draft folios 41-42 both reach p.385 (answer 100 at +344, answer 104 at +343): a one-page reflow or local compression | data/anchors.tsv rows err4b.textxt:98, :99 |
| [5](#finding-5) | observation | pf5c sidecar answers 30, 69, 202, 238, 252 are on folios 125, 135, 175, 182, 184, not 'none found' | data/draft-sidecar-repairs.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/tools/align.py)
- [`tools/build_units.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/tools/build_units.py)
- [`tools/check20.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/tools/check20.py)
