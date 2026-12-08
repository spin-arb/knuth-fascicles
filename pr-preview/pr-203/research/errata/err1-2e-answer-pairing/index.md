# err1-2e-answer-pairing: log

> Investigation research/errata/err1-2e-answer-pairing/ of the knuth-fascicles inventory: 3 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/errata/err1-2e-answer-pairing/

Investigation `research/errata/err1-2e-answer-pairing/`.

# err1-2e-answer-pairing: log

- **Record**: [`research/errata/err1-2e-answer-pairing/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err1-2e-answer-pairing/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err1-2e-answer-pairing/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/LOG.md)
- **Data files**: 7

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err1-2e-answer-pairing/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A free contents of Volume 1, 2nd edition (1973), with start pages for every section, Answers (p.465), appendices (pp.607, 613) and index (p.617), is served by the HeBIS catalogue-enrichment scans for four copies; their OCR layers agree on every parsed start page (0 conflicts). | sources/registry.tsv v1e2-contents-scan (SHA-256 c336b3fa...30c7d0); HeBIS PPNs 009840419, 130023671, 111464471, 198162766 (scan digests c336b3fa..., 6ccf0143..., ac89e1c7..., d5a651b2...); data/contents-v1e2.tsv — Assumes: pagination fixed across 2nd-edition printings (tested: T0) |
| [2](#finding-2) | observation | 410 of err1-2e's 507 rows move to a finer unit by the 2nd-edition contents and exercise-answer pairing: 264 text rows and 11 back-matter rows by contents spans (243 observed, 21 provisional), 135 answer rows (82 observed by 65 anchors and strict sandwiching, 53 provisional by subject); 76 answer rows stay in v1e2:answers. | [`inventory/errata/err1-2e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1-2e.ps.gz/*.tsv); data/changes-text.tsv; data/changes-answers.tsv; tools/check.py 0 problems — Assumes: a section's answers are contiguous in the Answers block, in contents order |
| [3](#finding-3) | observation | The 65 answer anchors of err1-2e (same exercise number with the same date or a matching topic) are monotone in page against the 2nd-edition contents order (0 violations); every row observed in a named section before this change lies in that section's 2nd-edition span (T0). | data/anchors.tsv; data/pairs.tsv; tools/check.py output |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/tools/check.py)
- [`tools/pairs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/tools/pairs.py)
- [`tools/place.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/tools/place.py)
- [`tools/place_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/tools/place_text.py)
- [`tools/spans.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1-2e-answer-pairing/tools/spans.py)
