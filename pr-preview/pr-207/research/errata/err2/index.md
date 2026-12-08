# err2: every entry of Knuth's Volume 2 errata (after 2021), resolved

> Investigation research/errata/err2/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/err2/

Investigation `research/errata/err2/`.

# err2: every entry of Knuth's Volume 2 errata (after 2021), resolved

- **Record**: [`research/errata/err2/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err2/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err2/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err2/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err2.textxt has 115 entry heads: 4 worked examples on page 0.666 and 111 errata (30 bugs, 66 amendments, 15 improvements); all 111 are resolved in inventory/errata/err2.textxt/. | sources/knuth/errata/err2.textxt; [`inventory/errata/err2.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2.textxt/) |
| [2](#finding-2) | counterexample | Heads whose work code differs from the file: entries 53-54 ('3.327', '3.328', pages in 4.4) and 109-111 ('7.715', '7.725'). Rows keep the printed key verbatim and use the page as printed; whether these are Knuth's typos for 2. is not established (the pages fit Volume 2). | err2.textxt:53, 54, 109, 110, 111 — Assumes: assumes the page numbers, not the work codes, are right |
| [3](#finding-3) | operation | Resolving a volume's errata without a page-faithful free copy: parse heads (tools/entries.py), bracket each page by the section anchors of the pinned Appendix C index sheet (tools/build_rows.py computes the per-section page cores), assign unit by head wording and subject, and mark `observed` only inside a core or when the head names the item; the rest stay `provisional` or `unknown`. | [`research/errata/err2/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2/tools/build_rows.py) |
| [4](#finding-4) | unknown | Section page spans of Volume 2 are not established by any pinned free source, so 78 rows are provisional and 20 have unit unknown (answers pages 538-698 have anchors only at 557, 563, 573, 582, 587-589, 609-610, 623-625, 636, 646, 658-668, 676-682, 691-692, 698, 713-714, 720). A pinned Volume 2 contents list or a section-level answers index would resolve most of them. | [`inventory/errata/err2.textxt/p537-737.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2.textxt/p537-737.tsv) |
| [5](#finding-5) | observation | The index sheet lists Algorithms G and J of 4.6.4's answers on p698, the same page as answers 41 and 42 of 4.6.3 (entries 106-107, 'bottom line'); the sheet and the heads cannot both be exact about section boundaries on that page. | err2.textxt:105-107; appc-index.tsv |
| [6](#finding-6) | observation | Entries 43-49 and 89 are the May 2026 Theorem B / step D3 cluster already modelled by concepts theorem-4-3-1b and leading-digit-quotient-estimate; entry 114 moves Theorem 4.3.1B's index page from 272 to 271, matching the replacement text's own page. | err2.textxt:43-49, 89, 114 |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err2/tools/entries.py)
