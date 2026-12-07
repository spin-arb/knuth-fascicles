# draft-errata-align-4f0-4a

> Investigation research/inventory/draft-errata-align-4f0-4a/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/research/inventory/draft-errata-align-4f0-4a/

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
| [1](#finding-1) | observation | All 60 err4f0 rows in 7.1.1 and 7.1.2 align with pf0b/pf0c under constant zone offsets (printed = pf0b + 46 text, + 103 answers; pf0c + 96 text and exercises, + 143 answers): 55 exact (43 by item, 10 by the replaced reading on the mapped draft page, 2 by an item continuing onto it), 5 page-only, none misaligned; 28 of 28 distinctive replaced readings are on the mapped draft page. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv) (tools/align.py) — Assumes: offsets from research/errata/err4f0/README.md except pf0c text, refit in attempt 2 |
| [2](#finding-2) | observation | The err4f0 README's + 97 offset for 7.1.2's text holds only for the opening page: eq. (43), named by the p.113 erratum, is on pf0c p.17, so pp.98-124 are draft + 96, like the exercises. | [`research/inventory/draft-errata-align-4f0-4a/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/LOG.md) attempt 2; data/errata-align-4f0.tsv row err4f0.textxt:49 — Assumes: pagetext extraction of the pinned fasc0c.ps.gz |
| [3](#finding-3) | counterexample | The err4f0 README says the Chapter 7 introduction has no pre-fascicle; fasc0a.ps.gz (Pre-Fascicle 0a, a draft of Section 7) is pinned in sources/registry.tsv, and 8 of the 9 distinctive replaced readings of the introduction's err4f0 rows are on its mapped pages (text and exercises at offset 0, answers at + 87, the latter fitted). | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-91/sources/#src-fasc0a-ps-gz); [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0.tsv) — Assumes: pf0a has no unit records, so only page readings are tested |
| [4](#finding-4) | observation | Volume 4A (2011) keeps pf4a's (2005) pagination for 7.2.1.6: 38 err4a and all4a-pre rows, 28 exact at + 440 (text, a priori from the 4A contents) and + 735 (answers, fitted), 3 off-by-1 at page feet or continuing answers, 4 page-only. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv) — Assumes: all4a-pre has no vendored TeX, so its rows get the item test alone |
| [5](#finding-5) | observation | Volume 4A numbers 7.2.1.6's figures 21 higher than pf4a: the errata's Figs. 57, 61 and 62 are the draft's Figs. 36, 40 and 41, each the only figure on the mapped draft page. | [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv) rows err4a.textxt:40, all4a-pre.ps.gz:210-211; [`inventory/units/pf4a/7.2.1.6.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4a/7.2.1.6.toml) figures — Assumes: the + 440 text offset |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/accuracy_check.py)
- [`tools/align.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/align.py)
- [`tools/texnorm.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/tools/texnorm.py)
