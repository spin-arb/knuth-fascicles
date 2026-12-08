# pf5-pf6-concept-locators-second-reader

> Investigation research/verify/pf5-pf6-concept-locators-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/verify/pf5-pf6-concept-locators-second-reader/

Investigation `research/verify/pf5-pf6-concept-locators-second-reader/`.

# pf5-pf6-concept-locators-second-reader

- **Record**: [`research/verify/pf5-pf6-concept-locators-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf5-pf6-concept-locators-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf5-pf6-concept-locators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/README.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf5-pf6-concept-locators-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reader agrees with all 20 sampled printed Fascicle 5, Fascicle 6 and Volume 4B locators of fascicle-inventory--printed-pf5-pf6-concept-locators (2 item, 18 section): each item heading stands on its aligned draft page and each section subject on at least one listed draft page, meeting the stop test (>= 18 of 20) for concept-locators:pf5-pf6-printed. | [`research/verify/pf5-pf6-concept-locators-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/data/verdicts.tsv); data/results.tsv; tools/check.py — Assumes: drafts fasc5a/5b/5c/6a.ps.gz (registry digests) read through a ghostscript/pdftotext rendering; printed text not read |
| [2](#finding-2) | observation | err4f5, err4f6 and err4b old texts alone re-derive all seven draft-to-print offsets in the sample (v4f5 MPR +0, 7.2.2 +26, 7.2.2.1 +62; v4b MPR +0, 7.2.2.1 +64, 7.2.2.2 +184; pf6a = v4f6): of 53 row-key comparisons within one page of a sampled span, 32 find the old text on the predicted draft page, none only on a neighbour, 21 are uninformative. | [`research/verify/pf5-pf6-concept-locators-second-reader/data/results.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/data/results.tsv) (test B) — Assumes: short old texts check against drift, not the exact line; ten rows have no local key |
| [3](#finding-3) | method | Unlike fasc7a, the fasc5a/5b/5c/6a renderings (gs + pdftotext -layout) carry a folio on every head line except two pf6a pages; the folio is the leading or trailing integer of the first non-blank line, at form-feed shifts 5, 4, 5, 7. | [`research/verify/pf5-pf6-concept-locators-second-reader/data/folios.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/data/folios.tsv) — Assumes: this rendering toolchain |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf5-pf6-concept-locators-second-reader/tools/check.py)
