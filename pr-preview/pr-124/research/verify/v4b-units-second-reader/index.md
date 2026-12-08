# v4b-units-second-reader: second reading of the printed Volume 4B unit records

> Investigation research/verify/v4b-units-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/verify/v4b-units-second-reader/

Investigation `research/verify/v4b-units-second-reader/`.

# v4b-units-second-reader: second reading of the printed Volume 4B unit records

- **Record**: [`research/verify/v4b-units-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v4b-units-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v4b-units-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/README.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v4b-units-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reading of the printed Volume 4B unit records (#84) re-derived 145 err4b exercise and answer anchors from its own rendering of pf5a-c/pf6a. 144 land where the merged region offsets put them (MPR +0/+343, 7.2.2 +28/+362, 7.2.2.1 +64/+296, 7.2.2.2 +184/+364; MPR answers on draft folio 41 at +344). A seeded sample of 60 sidecar rows reproduces exactly. | [`research/verify/v4b-units-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/README.md); data/anchors.tsv; data/sample60.tsv — Assumes: err4b.textxt heads locate the named item; draft and print share exercise numbering where err4b names the item |
| [2](#finding-2) | observation | 4B's MPR answers drift from pf5a by lines, not whole pages. err4b puts line 3 of answer 51 (wholly on pf5a folio 34, lines 47-52 of 55) on p.378, an offset of +344, while answers 1 and 18 (folios 27, 29) are +343. Answers opening on pf5a folios 30-35 therefore lie on folio+343 or folio+344; neither is established. | [`research/verify/v4b-units-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/README.md) (test 2); err4b.textxt:683; pf5a rendered folio 34 — Assumes: pdftotext line order matches the page; answer numbering of pf5a equals 4B's through answer 104 |
| [3](#finding-3) | observation | The running-head folio of every readable page of the rendered pf5a, pf5b, pf5c and pf6a drafts is PDF page minus 6, 5, 6 and 8 respectively (478 of 522 pages read). | [`research/verify/v4b-units-second-reader/data/folios.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/data/folios.tsv) — Assumes: Ghostscript 10.02.1 pdfwrite rendering of the registry-pinned ps.gz files |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/allrows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/tools/allrows.py)
- [`tools/anchors.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/tools/anchors.py)
- [`tools/locate.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/tools/locate.py)
- [`tools/sample.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v4b-units-second-reader/tools/sample.py)
