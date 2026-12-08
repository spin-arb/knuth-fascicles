# v3e1-contents-units: LOG (append-only)

> Investigation research/errata/v3e1-contents-units/ of the knuth-fascicles inventory: 3 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/v3e1-contents-units/

Investigation `research/errata/v3e1-contents-units/`.

# v3e1-contents-units: LOG (append-only)

- **Record**: [`research/errata/v3e1-contents-units/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/v3e1-contents-units/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/v3e1-contents-units/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/LOG.md)
- **Data files**: 8

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/v3e1-contents-units/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A free contents of Volume 3, 1st edition (imprint 1973), with start pages for every section, Answers (p.571), Appendix A (p.701), Appendix B (p.705) and the index (p.710), is served by HeBIS as a catalogue-enrichment scan of the TH Darmstadt copy; K10plus/GBV has none for this edition. | sources/registry.tsv v3e1-contents-scan (SHA-256 430b5775...e5dcb9); HeBIS PPN 009840443; data/contents-v3e1.tsv — Assumes: pagination fixed across 1st-edition printings (tested by T0 against the 8 anchors and the answer zone) |
| [2](#finding-2) | resolution | err3-1e.ps.gz: 611 of 705 rows now in a named Volume 3 1st-edition section (550 observed, 61 provisional), from 6; 436 text rows placed by contents spans and 188 answer rows by 83 exercise-answer pairs, strict sandwiching and subject; 63 answers stay in v3e1:answers. | [`inventory/errata/err3-1e.ps.gz/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3-1e.ps.gz/); data/changes.tsv; data/changes-answers.tsv; tools/check.py 0 problems — Assumes: provisional rows rest on subject (data/shared.tsv, data/provisional.tsv); author check only |
| [3](#finding-3) | correction | Row 503 (p.594) holds the moved answer 40 and new answers 41-43 to Section 5.1.4 exercises; it was counted as a 5.2.1 anchor, though only the page-605 fact it records concerns 5.2.1. | data/pairs.tsv (503/75); LOG.md 11:59Z |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/tools/check.py)
- [`tools/pairs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/tools/pairs.py)
- [`tools/place.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/tools/place.py)
- [`tools/place_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/tools/place_text.py)
- [`tools/spans.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v3e1-contents-units/tools/spans.py)
