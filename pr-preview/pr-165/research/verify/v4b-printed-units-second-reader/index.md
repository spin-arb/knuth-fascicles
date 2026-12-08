# v4b-printed-units-second-reader: second reading of the printed Volume 4B alignment

> Investigation research/verify/v4b-printed-units-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/verify/v4b-printed-units-second-reader/

Investigation `research/verify/v4b-printed-units-second-reader/`.

# v4b-printed-units-second-reader: second reading of the printed Volume 4B alignment

- **Record**: [`research/verify/v4b-printed-units-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v4b-printed-units-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v4b-printed-units-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-printed-units-second-reader/README.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v4b-printed-units-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-printed-units-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reader's parser reproduces all 173 err4b anchor rows of the Volume 4B alignment (#84): same printed page, section and item; three further err4b heads (Table 2 p.43, Table 1 p.68, Theorem J p.266) are anchors the first reader left unanchored, and agree with its offsets | data/anchors-recheck.tsv; tools/heads.py |
| [2](#finding-2) | observation | In Volume 4B each answer region is page for page with its draft (7.2.2 18, 7.2.2.1 133, 7.2.2.2 107 pages), while each text region of 7.2.2, 7.2.2.1 and 7.2.2.2 is one page longer than its draft after the last err4b anchor | README.md (part D, finding); draft folios read in the rendering |
| [3](#finding-3) | observation | 93 v4b item rows state a single printed page under the basis 'exact page unknown' where the frozen rule asked for a range (71 text tails, 22 MPR rows); 22 others are forced by the page counts | data/items-sample.tsv; [`research/inventory/v4b-printed-units/tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4b-printed-units/tools/align.py) (place: one-sided bracket collapses) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/compose.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-printed-units-second-reader/tools/compose.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-printed-units-second-reader/tools/heads.py)
- [`tools/sample_items.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-printed-units-second-reader/tools/sample_items.py)
