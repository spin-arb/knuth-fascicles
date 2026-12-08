# v1-v3-contents-units: log

> Investigation research/errata/v1-v3-contents-units/ of the knuth-fascicles inventory: 5 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/errata/v1-v3-contents-units/

Investigation `research/errata/v1-v3-contents-units/`.

# v1-v3-contents-units: log

- **Record**: [`research/errata/v1-v3-contents-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/v1-v3-contents-units/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/v1-v3-contents-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/v1-v3-contents-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | oracle | Printed section start pages of TAOCP Volumes 1 (3rd ed.), 2 (3rd ed.) and 3 (2nd ed.), every contents entry, checked on page images: a page-to-section table for any Volume 1-3 locator. | [`research/errata/v1-v3-contents-units/data/contents-v1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/data/contents-v1.tsv), contents-v2.tsv, contents-v3.tsv; sources/registry.tsv v1/v2/v3-contents-scan — Assumes: pagination of an edition is fixed across printings (67 of 67 independently observed errata rows agree) |
| [2](#finding-2) | operation | Free page-faithful contents for a printed book that publishers do not sample: query the K10plus SRU (sru.k10plus.de, pica.isb=ISBN, marcxml) and follow 856 links to gbv.de/dms/<library>/toc/*.PDF; the Bowker lists there have titles without pages, the library scans have pages. | sources/registry.tsv v1-contents-scan — Assumes: works where a GBV library scanned the contents; check every number on the image, not the OCR |
| [3](#finding-3) | observation | TAOCP sections begin mid-page: exercises of a section sit on the start page of the next (v1 pp.107, 116, 212; v2 p.485; v3 p.197), so a start page is shared and a page alone does not decide its section there. | [`inventory/errata/err1.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1.textxt/) rows 57, 58, 64, 65, 82; err2.textxt 71, 72; err3.textxt 13 |
| [4](#finding-4) | counterexample | err1.textxt:91 had been placed as exercise 8 of 2.2.6 by topic; 2.2.6 starts on p.298, so the p.297 exercise is 2.2.5's. | [`research/errata/v1-v3-contents-units/data/changes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/data/changes.tsv) |
| [5](#finding-5) | unknown | The Answers of Volumes 1-3 are one block in the contents: 74 answer rows (v1 52, v2 16, v3 6) still rest on numbering and topic; an answer-page-to-section table is the next lever. | [`research/errata/v1-v3-contents-units/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/README.md) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/tools/check.py)
- [`tools/spans.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/tools/spans.py)
- [`tools/survey.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v1-v3-contents-units/tools/survey.py)
