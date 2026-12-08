# err4f5: the provisional rows settled from the free pf5a, pf5b and pf5c drafts

Investigation `errata-resolution--err4f5-pf5-upgrade` (8 December 2026). The err4f5 inventory
(errata-resolution--err4f5-resolution) left 44 of its 213 rows `provisional`: formula, picture and
wording changes keyed only to page and line, front matter, index and post-print additions. Reading
the mapped page of the pinned drafts, through the six observed draft-to-print offsets of
fascicle-inventory--v4f5-printed-units, and the page image where the text layer loses equation
numbers, raised 31 to `observed`; 13 stay provisional, each with a reason.

| product | content |
|---|---|
| `inventory/errata/err4f5.textxt/*.tsv` | 200 of 213 rows observed (was 169); :59 also links `langford-pairs` |
| `data/verdicts.tsv` | per row: the rule applied, draft and folio, what was read there, the resulting standing |
| `tools/draftpage.py` | prints the draft page a printed v4f5 page maps to (reading aid) |
| `tools/apply.py` | applies the verdicts' standing (and named concepts) to the TSVs, nothing else |
| `tools/check.py` | re-reads every verdict against the vendored TeX and the zone table (44/44) |

Method, frozen rule and per-reason accounting: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).

Rebuild: fetch fasc5a.ps.gz, fasc5b.ps.gz, fasc5c.ps.gz into `sources/cache/`, check digests, then
`zcat`, `gs -sDEVICE=pdfwrite`, `pdftotext -layout` and `-raw` to `sources/cache/fasc5{a,b,c}.txt`;
`python3 -I research/errata/err4f5-pf5-upgrade/tools/apply.py research/errata/err4f5-pf5-upgrade/data/verdicts.tsv inventory/errata/err4f5.textxt`
is idempotent; `python3 -I research/errata/err4f5-pf5-upgrade/tools/check.py` from the repository root.
