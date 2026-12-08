# pf0-handoff-locators-second-reader

> Investigation research/verify/pf0-handoff-locators-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/verify/pf0-handoff-locators-second-reader/

Investigation `research/verify/pf0-handoff-locators-second-reader/`.

# pf0-handoff-locators-second-reader

- **Record**: [`research/verify/pf0-handoff-locators-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf0-handoff-locators-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf0-handoff-locators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/README.md)
- **Data files**: 7

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf0-handoff-locators-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second reader agrees with all 6 new printed Fascicle 0 and Volume 4A locators of fascicle-inventory--printed-pf0-handoff-locators (two-sat and implication-digraph at v4f0:7.1.1 and v4a:7.1.1; langford-pairs at v4f0:7 and v4a:7): each subject stands on a listed draft page, and the 4 informative errata keys within one printed page agree with the claimed offsets (+46 for pf0b, +0 for pf0a), meeting the stop test (6 of 6). | [`research/verify/pf0-handoff-locators-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/data/verdicts.tsv); data/results.tsv; data/by-eye.tsv; tools/check.py — Assumes: drafts fasc0a/0b.ps.gz (registry digests) read through a ghostscript/pdftotext rendering; printed text not read |
| [2](#finding-2) | observation | One err4a key confirms the pf0b->v4a offset +46 for section 7.1.1, which the pf0-pf1 second reading could not test locally; pf0b->v4f0 +46 has 8 agreeing keys and 0 contradicting within 10 pages. | [`research/verify/pf0-handoff-locators-second-reader/data/offsets.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/data/offsets.tsv) — Assumes: err4a and err4f0 TeX forms (vendored) |
| [3](#finding-3) | observation | In fasc0b the comedians digraph is drawn and named on p.15 (Fig. 6, "The digraph corresponding to all implications of (40) and (41)"); p.16 has the general construction for m Krom clauses and Theorem K. The author's note that the digraph is named only from p.16 is therefore too strong; implication-digraph's at = pf0b:p15 is correct as it stands. | [`research/verify/pf0-handoff-locators-second-reader/data/by-eye.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/data/by-eye.tsv) (E) — Assumes: fasc0b.ps.gz rendering |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0-handoff-locators-second-reader/tools/check.py)
