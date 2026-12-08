# err1f1: every entry of Knuth's Volume 1 Fascicle 1 (MMIX) errata, resolved

> Investigation research/errata/err1f1/ of the knuth-fascicles inventory: 7 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/research/errata/err1f1/

Investigation `research/errata/err1f1/`.

# err1f1: every entry of Knuth's Volume 1 Fascicle 1 (MMIX) errata, resolved

- **Record**: [`research/errata/err1f1/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err1f1/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err1f1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1/README.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err1f1/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err1f1.textxt has 114 entry heads: 4 worked examples on page 0.666 and 110 errata (30 bugs, 54 amendments, 26 improvements, 0 plans); all 110 now resolved in inventory/errata/err1f1.textxt | [`inventory/errata/err1f1.textxt/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1f1.textxt/*.tsv) |
| [2](#finding-2) | observation | 11 of 110 entries replace the bitwise AND/OR symbols by dedicated symbols (rows 21, 22, 24, 29, 32, 37, 71, 72, 74, 78, 113), the largest single change theme; the clock register rC became a continuation register (rows 33, 35, 53, 66-68, 76, 80, 81, 85) | [`inventory/errata/err1f1.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1f1.textxt/) — Assumes: grouping by reading the entries |
| [3](#finding-3) | counterexample | Schema: heads in front matter, page 1, the index and unheaded text have no unit record, so unit is the work id 'v1f1' and item a page locator (v1f1:pii:l-15); the validator accepts it, but a front-matter unit would give stable ids | [`inventory/errata/err1f1.textxt/pii-51.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1f1.textxt/pii-51.tsv) |
| [4](#finding-4) | counterexample | Schema: MMIX program-line locators (program line 062) and the unlettered simulator listing have no item id form; rows use the page (v1f1:p80) and keep the line in location. A form <unit>:prog-p<page>:l<line> would carry it | [`inventory/errata/err1f1.textxt/p52-93.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err1f1.textxt/p52-93.tsv) |
| [5](#finding-5) | observation | Entries 86-87 record the 2022 ronna-/quetta- SI prefixes and Knuth's deliberate omission of binary prefixes; entry 105 replaces the traffic-signal answer by a program using rI | rows 86, 87, 105 |
| [6](#finding-6) | operation | Resolving an errata file whose fascicle has a free draft: parse heads (tools/entries.py), read each entry's body from the TeX, assign unit by the draft page map, pick item (exercise/answer/algorithm/equation id, else page:line), probe the draft page for a string from the entry's old text, annotate nature and concepts, build rows (tools/build_rows.py) | [`research/errata/err1f1/tools/`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1/tools/) |
| [7](#finding-7) | lead | Concept records for MMIX, MMIXAL, the register stack, interrupts and special registers would link most of the 97 unlinked rows; the page-1 and front-matter entries are about the 2017 printing and need the printed book | findings |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1/tools/entries.py)
