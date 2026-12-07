# err4f0-draft-align: err4f0 aligned with the pre-fascicle 0a, 0b and 0c drafts

> Investigation research/errata/err4f0-draft-align/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/research/errata/err4f0-draft-align/

Investigation `research/errata/err4f0-draft-align/`.

# err4f0-draft-align: err4f0 aligned with the pre-fascicle 0a, 0b and 0c drafts

- **Record**: [`research/errata/err4f0-draft-align/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f0-draft-align/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f0-draft-align/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/README.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f0-draft-align/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | The printed Volume 4 Fascicle 0 (2008) is its three drafts' pages shifted by one constant per zone: Section 7 text and exercises pf0a +0, 7.1.1 text and exercises pf0b +46, 7.1.2 exercises pf0c +96, answers pf0a +87, pf0b +103, pf0c +143. 63 of 65 checkable err4f0 locators (exercise, answer, step, algorithm, equation and table heads) are exact and the other 2 name the continuation of an answer begun on the previous page | [`research/errata/err4f0-draft-align/data/errata-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/data/errata-align-4f0.tsv); [`research/errata/err4f0-draft-align/data/errata-align-4f0-pages.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/data/errata-align-4f0-pages.tsv) — Assumes: the 21 page-only rows are computed, not checked |
| [2](#finding-2) | observation | The 7.1.2 text offset is +96 at printed p.113 (eq. (43) on pf0c p.17), refining the +97 inferred from p.102 alone in research/errata/err4f0/README.md | [`research/errata/err4f0-draft-align/data/errata-align-4f0-pages.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/data/errata-align-4f0-pages.tsv) (err4f0.textxt:49) — Assumes: text start of 7.1.2 between printed pp.96-97 still unestablished |
| [3](#finding-3) | operation | draft_items.py: exercise, answer, step and algorithm head pages of a pre-fascicle from repaired page text, in errata_align.py's JSON shape; reproduces all 221 exercise and 220 answer pages of the pf0b and pf0c sidecars; --index-offset repairs drafts whose odd running heads put the section number where pagetext.py expects the folio (pf0a) | [`research/errata/err4f0-draft-align/tools/draft_items.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/tools/draft_items.py) — Assumes: works where exercise numbering has no gaps |
| [4](#finding-4) | observation | pf0a (fasc0a.ps.gz, Section 7 draft) has 145 exercises (pp.36-46) and answer heads for 137 of them (pp.47-66); it has no unit records or surface row yet | [`research/errata/err4f0-draft-align/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/README.md) — Assumes: extractor counts, not a unit record |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/draft_items.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/tools/draft_items.py)
- [`tools/extra_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/tools/extra_rows.py)
- [`tools/page_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/tools/page_rows.py)
