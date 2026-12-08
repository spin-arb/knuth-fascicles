# pf0-pf1-concept-locators-second-reader

> Investigation research/verify/pf0-pf1-concept-locators-second-reader/ of the knuth-fascicles inventory: 4 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/verify/pf0-pf1-concept-locators-second-reader/

Investigation `research/verify/pf0-pf1-concept-locators-second-reader/`.

# pf0-pf1-concept-locators-second-reader

- **Record**: [`research/verify/pf0-pf1-concept-locators-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf0-pf1-concept-locators-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf0-pf1-concept-locators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/README.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf0-pf1-concept-locators-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reader agrees with all 20 sampled printed Fascicle 0, Fascicle 1 and Volume 4A locators of fascicle-inventory--printed-pf0-pf1-concept-locators (7 item, 13 section): each item heading stands on its aligned draft page and each section subject on at least one listed draft page, meeting the stop test (>= 18 of 20) for concept-locators:pf0-pf1-printed. | [`research/verify/pf0-pf1-concept-locators-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/data/verdicts.tsv); data/results.tsv; tools/check.py — Assumes: drafts fasc0a/0b/0c/1a/1b.ps.gz (registry digests) read through a ghostscript/pdftotext rendering; printed text not read |
| [2](#finding-2) | observation | err4f0, err4f1 and err4a old texts re-derive eight of the sample's ten draft-to-print offsets (pf0b->v4f0 +46, +103; pf0c->v4f0 +96, +143; pf0c->v4a +96; pf1a->v4a +132; pf1a->v4f1 +0; pf1b->v4f1 +70; pf0a->v4f0 +0 by eye): 36 of 77 key comparisons within 10 pages agree, none only on a neighbouring page. pf0b->v4a +46 and pf1b->v4a +202 have no informative key; they equal the confirmed v4f0 offset and the composition +70 +132. | [`research/verify/pf0-pf1-concept-locators-second-reader/data/offsets.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/data/offsets.tsv) — Assumes: err4a holds only post-2021 corrections and all4a-pre has no vendored old texts, so Volume 4A keys are sparse |
| [3](#finding-3) | counterexample | inventory/concepts/cyclic-redundancy-check.toml keys its eight-bytes-at-a-time MXOR method at pf1a:p2, but pf1a p.2 is the section opening and definitions (1)-(3); the method, equations (182)-(183), is on p.51, which the entry's own evidence also names. The printed page 134 the pf0-pf1 locator rule derived from p.2 is therefore spurious; the locator v4a:7.1.3 stands through p.51 -> 183. | [`research/verify/pf0-pf1-concept-locators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/README.md) (Result, A); data/results.tsv — Assumes: fasc1a.ps.gz rendering; the at key is a typo for p51, inferred from the entry's evidence |
| [4](#finding-4) | method | In the fasc0a-fasc1b renderings the odd-page head is "section TITLE folio" and the even head "folio TITLE section", and answer and index heads drop "COMBINATORIAL ALGORITHMS"; stripping the draft's own section number from either end of the head locates every folio at one constant form-feed shift (pf0a 9, pf0b 3, pf0c 5, pf1a 4, pf1b 7). | [`research/verify/pf0-pf1-concept-locators-second-reader/data/folios.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/data/folios.tsv); tools/check.py — Assumes: this rendering toolchain |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-pf1-concept-locators-second-reader/tools/check.py)
