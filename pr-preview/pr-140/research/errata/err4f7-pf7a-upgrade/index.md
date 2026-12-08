# err4f7-pf7a-upgrade

> Investigation research/errata/err4f7-pf7a-upgrade/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/research/errata/err4f7-pf7a-upgrade/

Investigation `research/errata/err4f7-pf7a-upgrade/`.

# err4f7-pf7a-upgrade

- **Record**: [`research/errata/err4f7-pf7a-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f7-pf7a-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f7-pf7a-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f7-pf7a-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 22 err4f7 page-line entries in 7.2.2.3's text and answers that err4f7-resolution's probe could not match find the replaced reading on the stated line of the same-numbered pf7a folio; with 5 more front-matter, puzzle and index rows, err4f7 now has 317 of 337 rows observed. | [`research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv); [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc7a-ps-gz) — Assumes: printed v4f7 page = pf7a folio (research/errata/err4f7-resolution/README.md) |
| [2](#finding-2) | observation | The page-line correspondence between printed v4f7 and pf7a holds at line level, not just page level, for every checked row in 7.2.2.3 and for preface pages vi and ix, once the draft's footer date, margin-only lines and display-fragment lines of the text layer are discounted. | [`research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv) — Assumes: line counts read by eye on pdftotext -layout output and page images |
| [3](#finding-3) | observation | pf7a prints its preface acknowledgments on folio iv, while err4f7.textxt:5 places them on printed p.v; the printed preface pages v and earlier need not match the draft, even though vi and ix match line for line. | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc7a-ps-gz) folio iv; sources/knuth/errata/err4f7.textxt |
| [4](#finding-4) | observation | pf7a's Index and Glossary occupies folios 264-281, agreeing with err4f7.textxt:325 that the printed index occupied 264-281 before the additions. | [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc7a-ps-gz) folios 264-281 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-pf7a-upgrade/tools/check.py)
