# pf7a-concept-locators-second-reader

> Investigation research/verify/pf7a-concept-locators-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/verify/pf7a-concept-locators-second-reader/

Investigation `research/verify/pf7a-concept-locators-second-reader/`.

# pf7a-concept-locators-second-reader

- **Record**: [`research/verify/pf7a-concept-locators-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf7a-concept-locators-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf7a-concept-locators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/README.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf7a-concept-locators-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reader agrees with all 20 sampled printed Fascicle 7 locators of fascicle-inventory--printed-pf7a-concept-locators (7 item, 13 section): every item heading stands on its printed item's draft page and every section subject on at least one listed draft page, meeting the idea claim's stop test (>= 18 of 20). | [`research/verify/pf7a-concept-locators-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/data/verdicts.tsv); data/results.tsv; tools/check.py — Assumes: draft fasc7a.ps.gz (sha256 24ab2d89...) read through a ghostscript/pdftotext rendering; printed text not read |
| [2](#finding-2) | observation | err4f7 alone re-derives the pf7a = v4f7 page identity at the sampled spans: of 32 keys within one page of a sampled span, 24 find their old text on the same-numbered draft page, none only on a neighbouring page, 8 are uninformative. | [`research/verify/pf7a-concept-locators-second-reader/data/results.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/data/results.tsv) (test B) — Assumes: short old texts ('quadruple', 'element of') check against drift, not the exact line |
| [3](#finding-3) | method | The fasc7a.ps.gz rendering (gs + pdftotext -layout) replaces lowercase c and the fi/fl/ff/ffi/ffl ligatures by spaces or stray glyphs and wraps 52 head lines without folio; a letters-only skeleton dropping lowercase c and ff/fi/fl on both sides, and folio interpolation between neighbours, recover term matching and all 261 folios (folio = form-feed index - 13). | [`research/verify/pf7a-concept-locators-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/tools/check.py); README.md amendment 1 — Assumes: this rendering toolchain; uppercase C kept |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/tools/check.py)
- [`tools/control.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf7a-concept-locators-second-reader/tools/control.py)
