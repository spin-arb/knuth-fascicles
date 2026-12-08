# err4f0: the provisional rows settled from the free 2008 drafts

Investigation `errata-resolution--err4f0-pf0a-upgrade` (8 December 2026). The err4f0 inventory
(errata-resolution--err4f0) left 30 of its 95 rows `provisional`, mostly in the Chapter 7
introduction, which then had no aligned draft. err4f0-draft-align has since fixed the zone offsets
from printed v4f0 to the pre-fascicles 0a, 0b and 0c (offset 0 for the introduction's text and
exercises, +87 for its answers, +96 for 7.1.2's text). Reading each row's TeX entry on the mapped
draft page raised 28 rows to `observed`; 2 stay provisional because no corresponding draft page
holds what they replace.

| product | content |
|---|---|
| `inventory/errata/err4f0.textxt/*.tsv` | 93 of 95 rows observed (was 65); standing column, and one summary (:47) |
| `data/verdicts.tsv` | per row: rule applied, draft and folio, what was read there, resulting standing |
| `tools/apply.py` | applies the verdicts' standing (and named summary) to the TSVs, nothing else (idempotent) |
| `tools/check.py` | re-reads every verdict against the vendored TeX, the zone table and the inventory (30/30) |

Remaining provisional: err4f0.textxt:12 (printed x line 4; the draft has no folio x) and :14
(printed 8 line 20; the reference is absent from the draft). Both need the printed 2008 fascicle.

Method, rule and accounting: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).

Rebuild: fetch fasc0a.ps.gz and fasc0c.ps.gz, check their digests against `sources/registry.tsv`,
`zcat`, repair glyph names with `research/errata/err4f7-resolution/tools/fix_glyph_names.py`,
`gs -sDEVICE=pdfwrite`, `pdftotext -layout` (pf0a: PDF page = folio + 10, folios iv-ix on PDF
pages 4-9; pf0c: PDF page = folio + 6). Then from the repository root
`python3 -I research/errata/err4f0-pf0a-upgrade/tools/apply.py research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv inventory/errata/err4f0.textxt`
and `python3 research/errata/err4f0-pf0a-upgrade/tools/check.py`.
