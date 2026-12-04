# Pre-fascicles 5a, 5b, 5c, 6a, 7a: drafts of 7.2.2-7.2.2.3, located

Investigation `fascicle-inventory--prefascicles-5-7` (4 December 2026). Knuth still serves the
alpha-test drafts of Volume 4 Fascicles 0-7 on his site; this investigation pins five of them
(`sources/registry.tsv`) and records their structure in `inventory/units/pf5a` ... `pf7a`.

| work | unit | draft date | main text | items (algorithms / theorem-like) | exercises |
|---|---|---|---|---|---|
| pf5a | `mpr` Mathematical Preliminaries Redux (unnumbered) | 2019-09-11 | pp.1-12, 5 run-in subsections | 0 / 0 | 131 |
| pf5b | 7.2.2 Backtrack programming | 2019-09-11 | pp.1-27, 14 run-in subsections | 8 / 2 | 79 |
| pf5c | 7.2.2.1 Dancing links | 2019-09-11 | pp.1-60, 19 run-in subsections | 12 / 3 | 450 |
| pf6a | 7.2.2.2 Satisfiability | 2015-09-23 | pp.1-132, 17 contents parts + 33 run-in | 22 / 16 (+ Program P′) | 526 |
| pf7a | 7.2.2.3 Constraint satisfaction | 2024-12-05 | pp.1-112, 34 subsections | 20 / 14 | 486 |
| pf7a | 7.4.1.2, 7.5.1 (preface foretastes) | 2024-12-05 | pp.vi-xi | 2 / 5 | - |

Pages are the drafts' own; the published fascicles (v4f5-v4f7) and Volume 4B paginate
differently, so `incorporated_into` is provisional. Each unit has an exercise sidecar
(page, rating, recommended mark, answer page, Knuth's preface lists).

Method, failures and the 30/30 accuracy check: [`LOG.md`](LOG.md). Located statements and next
steps: [`findings.tsv`](findings.tsv). Rebuild: fetch the five pinned files into `sources/cache/`,
check digests, apply the glyph-name repair to 6a/7a (LOG.md), `gs -sDEVICE=pdfwrite`, then
`pdftotext -raw` and `-layout`, `../initial-research-surface/tools/prefascicle.py`, and
`tools/psbold.py`, `subheads.py`, `stepblocks.py`, `ex_heads.py`, `build_units.py SCRATCH .`.
