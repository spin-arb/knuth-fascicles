# err4f6-resolution: every entry of Knuth's Volume 4 Fascicle 6 errata, resolved

> Investigation research/errata/err4f6-resolution/ of the knuth-fascicles inventory: 6 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/errata/err4f6-resolution/

Investigation `research/errata/err4f6-resolution/`.

# err4f6-resolution: every entry of Knuth's Volume 4 Fascicle 6 errata, resolved

- **Record**: [`research/errata/err4f6-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f6-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f6-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f6/7.2.2.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f6-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f6.textxt has 211 entry heads: 4 worked examples on page 0.666 and 207 errata (98 bugs including one \bugoverall, 80 amendments, 29 improvements, 0 plans); all 207 are resolved in inventory/errata/err4f6.textxt/. | sources/knuth/errata/err4f6.textxt; [`research/errata/err4f6-resolution/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/entries.py) |
| [2](#finding-2) | observation | The pf6a alpha-test draft (23 Sep 2015) has the same pagination as the printed v4f6 for every anchor the errata name: 125 exercise/answer citations, 10 equations, 6 algorithm steps, Theorem F, Table 3, Figs. 39 and 48 and problem D5 all fall on the cited draft page; old exercise ratings in 7 rating changes match the pf6a sidecar. The front matter differs (draft pages i and v are not the printed ones). | [`research/errata/err4f6-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/README.md) (Pagination); [`inventory/units/pf6a/7.2.2.2.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf6a/7.2.2.2.exercises.tsv) — Assumes: assumes the pdftotext rendering is faithful; one reader |
| [3](#finding-3) | observation | Two err4f6 heads print the date (16.4.04) with a one-digit month; err4f4-resolution's entries.py merges those two entries into one; the err4f6 parser accepts one- or two-digit month and day. | sources/knuth/errata/err4f6.textxt lines 1392, 1399; [`research/errata/err4f6-resolution/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/entries.py) |
| [4](#finding-4) | observation | All 72 integrated rows of inventory/errata/err4f4.textxt/ carry work = v4f2; the errata are to v4f4 (every printed key begins 4f4.). The cause is a literal "v4f2" in research/errata/err4f4-resolution/tools/build_rows.py. Fix: change that literal to "v4f4" and rebuild. | [`inventory/errata/err4f4.textxt/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f4.textxt/*.tsv) column 5; [`research/errata/err4f4-resolution/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/build_rows.py) |
| [5](#finding-5) | observation | research/inventory/initial-research-surface/data/errata-heads.tsv maps the worked-example dates 76.07.04 and 89.07.14 to 2076 and 2089 (all files); real errata dates are unaffected. | [`research/inventory/initial-research-surface/data/errata-heads.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/errata-heads.tsv) rows *:1, *:2 |
| [6](#finding-6) | open-question | Which err4f6 changes reached Volume 4B's first printing (2022)? err4f6 states no incorporation; comparing with err4b.textxt (no entry for a corrected passage) or with a printed 4B would settle the incorporated column for 197 rows. | [`inventory/errata/err4f6.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f6.textxt/) incorporated column |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/build_rows.py)
- [`tools/draftpage.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/draftpage.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/entries.py)
- [`tools/expand.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f6-resolution/tools/expand.py)
