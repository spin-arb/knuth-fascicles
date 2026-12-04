# prefascicles-8b-9c-12a-14a: four current pre-fascicles located, and the Fascicle 0-4 drafts pinned

- `inventory/units/pf8b/` (7.2.2.5 Cliques, a stub), `pf9c/` (7.2.2.9 Estimating backtrack costs),
  `pf12a/` (7.4, 7.4.1, 7.4.1.1 Union-find algorithms, 7.4.1.2 Depth-first search), `pf14a/`
  (7.5, 7.5.1 Bipartite matching): unit records with subsections, algorithms and steps,
  theorems, figures, programs and cross-references, and exercise sidecars (rating, recommended
  mark, page, answer page, Knuth's preface lists).
- `sources/registry.tsv`: 15 new pins, including free drafts of every section of Volume 4
  Fascicles 0-4 (pre-fascicles 0a-4b), not inventoried here: the obvious next range.
- `tools/prefascicle2.py` (raw-order page reader; finds heads the older bbox reader drops) and
  `tools/psheads.py` (bold heads from the PostScript); `findings.tsv`; `LOG.md`.

Reproduce: fetch each pinned file into `sources/cache/`, check sha256, `gunzip -k`, render with
`gs -sDEVICE=pdfwrite`, then `psheads.py fascNN.ps > headsNN.json`,
`prefascicle2.py fascNN.pdf headsNN.json > sNN.json` (cache names as in `records_pf.py`), and
`records_pf.py sources/cache inventory/units`. Pages are each draft's own.
