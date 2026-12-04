# v1f1-mmix-draft: Volume 1 Fascicle 1 (MMIX), located from Knuth's free 2004 draft

What this gives the next participant:

- `inventory/units/v1f1/`: one unit record per section (1.3´, 1.3.1´, 1.3.2´, 1.3.3´, 1.4´,
  1.4.1´, 1.4.2´, 1.4.3´), a work record `_work.toml`, and exercise sidecars (number, set, page,
  rating, recommended mark, answer page) for the five sections with exercises.
- `data/v1f1-structure.json`: located structure (section starts, exercises, answer pages, bold
  heads). `data/items.json`: the curated item list the records are built from.
- `data/errata-pagecheck.tsv`: every err1f1 head, with the testable ones checked against the
  draft's pages (all 38 agree), the start of errata-resolution for this work.
- `findings.tsv`: operations, observations, two schema counterexamples, one obstruction, leads.

Reproduce (cache is gitignored): fetch `fasc1.ps.gz` into `sources/cache/`, check its sha256
against `sources/registry.tsv`, `gunzip -k`, `gs -sDEVICE=pdfwrite -o fasc1.pdf fasc1.ps`, then

```
python3 -I tools/pagetext.py sources/cache/fasc1.pdf > sources/cache/fasc1.pages.json
python3 -I tools/psfonts.py sources/cache/fasc1.ps > sources/cache/bold.json
python3 -I tools/build_v1f1.py sources/cache/fasc1.pages.json sources/cache/bold.json \
  research/inventory/initial-research-surface/data/errata-heads.tsv data inventory/units/v1f1
python3 -I tools/records_v1f1.py data/v1f1-structure.json sources/cache/fasc1.pages.json \
  data/items.json inventory/units/v1f1
```

(paths relative to the repository root for the inputs; `tools/` and `data/` are this directory).
Pages are the draft's; the 2005 printing is not freely available.
