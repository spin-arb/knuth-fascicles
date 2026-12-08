# err4a: the provisional answer rows settled from the free pre-fascicle drafts

Investigation `errata-resolution--err4a-draft-upgrade` (8 December 2026). The err4a inventory
(errata-resolution--err4a) left 36 of its 98 rows `provisional`, all in the Answers (pp.514-817),
because Volume 4A's contents give only where the Answers begin, so each answer's section was inferred
from numbering. Reading the same-numbered answer in the section's free pre-fascicle draft raised 32
to `observed` and corrected one row's unit (:49 answers the Notes on the Exercises, not Section 7).
4 stay provisional, each with a reason. err4a is now 94 of 98 observed.

| product | content |
|---|---|
| `inventory/errata/err4a.textxt/p514-817.tsv` | standing of 32 rows; :49 unit, item and summary |
| `data/verdicts.tsv` | per row: the rule applied, draft and PDF page, what was read there (our words), standing, change |
| `tools/draftans.py` | prints the start of a numbered answer in a rendered draft (reading aid) |
| `tools/apply.py` | applies the verdicts to the TSVs (standing; unit/item/summary where named), nothing else |
| `tools/check.py` | re-reads every verdict against the vendored TeX and, for `reading` rows, the draft text (36/36) |

Method, frozen rule and the one logged rule extension: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).

Rebuild: fetch fasc0a, 0c, 1a, 1b, 2a, 2b, 3a, 3b, 4a, 4b (`.ps.gz`) into `sources/cache/`, check
digests against `sources/registry.tsv`, `zcat` and `gs -sDEVICE=pdfwrite` to `fasc*.pdf`, then
`pdftotext -layout` to `sources/cache/fasc*.txt`; `python3 -I research/errata/err4a-draft-upgrade/tools/apply.py research/errata/err4a-draft-upgrade/data/verdicts.tsv inventory/errata/err4a.textxt`
is idempotent; `python3 -I research/errata/err4a-draft-upgrade/tools/check.py` from the repository root.
