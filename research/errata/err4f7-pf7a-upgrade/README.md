# err4f7: the provisional rows settled from the free pf7a draft

Investigation `errata-resolution--err4f7-pf7a-upgrade` (8 December 2026). The err4f7 inventory
(errata-resolution--err4f7-resolution) left 47 of its 337 rows `provisional`. Printed v4f7 and the
December 2024 alpha draft pf7a share pagination, so each page/line head was read on the same pf7a
folio and line, using page images where the text layer drops symbols. 27 rows rose to `observed`;
20 stay provisional because pf7a has nothing they replace or attach to.

| product | content |
|---|---|
| `inventory/errata/err4f7.textxt/*.tsv` | 317 of 337 rows observed (was 290); standing column only |
| `data/verdicts.tsv` | per row: rule applied, draft folio, what was read there, resulting standing |
| `tools/apply.py` | applies the verdicts' standing to the TSVs, nothing else (idempotent) |
| `tools/check.py` | re-reads every verdict against the vendored TeX and the inventory (47/47) |

Remaining provisional: err4f7.textxt:5 (printed preface p.v; draft acknowledgments on folio iv),
:321, :323, :324 (new answers to puzzles), :326-:341 (Breaking News, printed pp.283-289). They need
the printed 2025 fascicle or a later draft; no free copy is known.

Method, rule and accounting: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).

Rebuild: fetch fasc7a.ps.gz, check its digest against `sources/registry.tsv`, `zcat`, repair glyph
names with `research/errata/err4f7-resolution/tools/fix_glyph_names.py`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout` (PDF page = folio + 14). Then from the repository root
`python3 -I research/errata/err4f7-pf7a-upgrade/tools/apply.py research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv inventory/errata/err4f7.textxt`
and `python3 research/errata/err4f7-pf7a-upgrade/tools/check.py`.
