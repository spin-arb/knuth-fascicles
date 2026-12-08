# draft-errata-align-4f0-4a

> Investigation research/inventory/draft-errata-align-4f0-4a/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/research/inventory/draft-errata-align-4f0-4a/

Investigation `research/inventory/draft-errata-align-4f0-4a/`.

# draft-errata-align-4f0-4a

- **Record**: [`research/inventory/draft-errata-align-4f0-4a/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/draft-errata-align-4f0-4a/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/draft-errata-align-4f0-4a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/LOG.md)
- **Data files**: 5

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/draft-errata-align-4f0-4a/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Replaced readings confirm the err4f0 page map: every distinctive OLD reading of the err4f0 rows in 7.1.1 and 7.1.2, 28 of 28, is on the draft page the zone offsets predict (pf0b + 46 / + 103, pf0c + 96 / + 143), confirming 10 of the 15 rows that research/errata/err4f0-draft-align leaves page-only and both of its off-by-1 rows as answers continuing onto the mapped page. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0-readings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0-readings.tsv) (tools/align.py); LOG.md attempt 4 — Assumes: pagetext extraction of the pinned drafts; readings compared in memory |
| [2](#finding-2) | observation | Two independent derivations give the same v4f0 page map, including 7.1.2 text at + 96 from eq. (43) and the Chapter 7 introduction at pf0a + 0 / + 87; 8 of 9 distinctive readings of the introduction's rows are on the mapped pf0a page, the exception (p.8 line 20, a journal citation) being absent from the draft. | [`research/inventory/draft-errata-align-4f0-4a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/LOG.md) attempts 1-4; [`research/errata/err4f0-draft-align/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/findings.tsv) — Assumes: the + 87 answer offset is fitted, here and in #85 |
| [3](#finding-3) | observation | Volume 4A (2011) keeps pf4a's (2005) pagination for 7.2.1.6: of 38 err4a and all4a-pre rows, 28 are exact at + 440 (text, a priori from the 4A contents) and + 735 (answers, fitted), 3 off-by-1 at page feet or continuing answers, 4 page-only. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv) — Assumes: all4a-pre has no vendored TeX, so its rows get the item test alone |
| [4](#finding-4) | observation | Volume 4A numbers 7.2.1.6's figures 21 higher than pf4a: the errata's Figs. 57, 61 and 62 are the draft's Figs. 36, 40 and 41, each the only figure on the mapped draft page. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv) rows err4a.textxt:40, all4a-pre.ps.gz:210-211; [`inventory/units/pf4a/7.2.1.6.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4a/7.2.1.6.toml) figures — Assumes: the + 440 text offset |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/accuracy_check.py)
- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/align.py)
- [`tools/texnorm.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/texnorm.py)
