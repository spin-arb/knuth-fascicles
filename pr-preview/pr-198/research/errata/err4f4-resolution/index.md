# err4f4-resolution: every entry of Knuth's Volume 4 Fascicle 4 errata, resolved

> Investigation research/errata/err4f4-resolution/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/errata/err4f4-resolution/

Investigation `research/errata/err4f4-resolution/`.

# err4f4-resolution: every entry of Knuth's Volume 4 Fascicle 4 errata, resolved

- **Record**: [`research/errata/err4f4-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f4-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f4-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f4-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f4.textxt has 76 entry heads: 4 worked examples on page 0.666 and 72 errata (35 bugs, 26 amendments, 11 improvements, 0 plans); all 72 are resolved in inventory/errata/err4f4.textxt/. | sources/knuth/errata/err4f4.textxt; [`research/errata/err4f4-resolution/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/entries.py) |
| [2](#finding-2) | observation | In 22 of the 45 7.2.1.6 rows (those whose summaries cite a draft page) the pre-correction wording or number was found in pf4a at draft page + 3 (text), + 30/31 (answers); some Volume 4A corrections therefore are visible against a free 2005 draft. | [`research/errata/err4f4-resolution/data/annotations.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/data/annotations.tsv) (standing=observed, summaries citing draft pages) — Assumes: assumes the draft text extraction is faithful; one reader |
| [3](#finding-3) | open-question | Section 7.2.1.7 (history of combinatorial generation) has no free draft in the registry, so its 23 rows are located only by page zone; a printed copy or Volume 4A text would settle them. | [`inventory/errata/err4f4.textxt/p49-75.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f4.textxt/p49-75.tsv), p106-112.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/entries.py)
- [`tools/make_annotations.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/make_annotations.py)
