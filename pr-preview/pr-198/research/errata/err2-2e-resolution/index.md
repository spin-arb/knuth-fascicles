# err2-2e-resolution: log

> Investigation research/errata/err2-2e-resolution/ of the knuth-fascicles inventory: 3 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/errata/err2-2e-resolution/

Investigation `research/errata/err2-2e-resolution/`.

# err2-2e-resolution: log

- **Record**: [`research/errata/err2-2e-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err2-2e-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err2-2e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err2-2e-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err2-2e.ps.gz is resolved row by row: 725 of 725 entries (215 bug, 492 amendment, 18 plan) have a row in inventory/errata/err2-2e.ps.gz/, located in Volume 2 2nd-edition units v2e2:<section> by the printed contents spans: 720 observed, 5 provisional on shared start pages; 250 answer-page rows sit in v2e2:answers (two name their section: 3.6-7, 4.2.1-1); 26 rows link existing concepts. | [`inventory/errata/err2-2e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz/*.tsv); [`research/errata/err2-2e-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/LOG.md) 09:10Z; tools/check.py output 0 problems — Assumes: pagination fixed across 2nd-edition printings since January 1981 (the archival decision's D2a test) |
| [2](#finding-2) | observation | The printed contents of Volume 2, 2nd edition, give Section 4.4 (Radix Conversion) the start page 300; Knuth's own bug of 12 Apr 1981 (err2-2e.ps.gz:8, p.xii line -6) corrects it to 302, and the entries on p.301 are Section 4.3.3's exercises. Anyone using research/errata/archival-edition-changes/data/contents-v2e2.tsv as a span source must apply this override. | [`research/errata/err2-2e-resolution/data/overrides.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/data/overrides.tsv); sources/registry.tsv row v2e2-contents-scan (text layer, p.xii) |
| [3](#finding-3) | observation | About 60 entries add new exercises and about 197 rows touch answers; most new answers match new exercises by number and topic (e.g. 3.1 exercises 20-23 and answers 20-23 on p.520), so a pairing pass like all1-pre-resolution's pairs.tsv could place most v2e2:answers rows in sections; not done here (the frozen rule places answers by explicit section names only). | [`inventory/errata/err2-2e.ps.gz/p516-658.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz/p516-658.tsv); [`research/errata/all1-pre-resolution/data/pairs.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all1-pre-resolution/data/pairs.tsv) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/tools/build_rows.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2-2e-resolution/tools/check.py)
