# Section 7.2.1.7 (History and further references), located from pre-fascicle 4b

Investigation `fascicle-inventory--pf4b-history` (7 December 2026; campaign lead 4 of
docs/campaigns/2026-12-07.md). Source: Knuth's free pre-fascicle 4b, "A draft of Section 7.2.1.7:
History of combinatorial generation", zeroth printing (revision 7), 28 October 2005
(`sources/registry.tsv:fasc4b.ps.gz`).

| product | content |
|---|---|
| `inventory/units/pf4b/7.2.1.7.toml` | pp.0-25 main text, 13 run-in subsections; no algorithm in the text, Algorithm N in answer 16; Figs. 44-47; Table 1; equations (1)-(35); 38 cross-references; uses 10 recorded concepts |
| `inventory/units/pf4b/7.2.1.7.exercises.tsv` | all 32 exercises: page, rating, recommended mark (10), answer page, the preface's credit queries |
| `data/errata-align-4f4.tsv` | the 23 err4f4 rows in 7.2.1.7 aligned with the draft: printed Fascicle 4 pp.50-75 = draft + 48, pp.106-111 = draft + 78; 22 exact, 1 page-only |
| `frontier/surface.tsv` row `pf4b` | inventoried 100% of sections; errata column: err4f4 aligned |

Pages are the 2005 draft's own; `incorporated_into = "v4a:7.2.1.7"` is provisional. Method,
the glyph-advance rescue for bold run-in heads, the frozen rule and the accuracy check (130/130
locators, whole population): [`LOG.md`](LOG.md). Statements and next steps: [`findings.tsv`](findings.tsv).

Rebuild: fetch `fasc4b.ps.gz` into `sources/cache/`, check its digest, gunzip,
`../pf1a-bitwise/tools/repair_glyphs.py`, `gs -sDEVICE=pdfwrite`, `pdftotext -raw` and `-layout`;
`tools/structure.py RAW > data/structure.json`; `tools/build.py data/structure.json inventory/units/pf4b`;
`tools/accuracy_check.py LAYOUT .` re-reads every locator; `tools/align_err4f4.py RAW .` rebuilds the errata alignment.
