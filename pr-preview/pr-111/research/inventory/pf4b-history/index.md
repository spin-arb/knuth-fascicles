# pf4b-history

> Investigation research/inventory/pf4b-history/ of the knuth-fascicles inventory: 9 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/inventory/pf4b-history/

Investigation `research/inventory/pf4b-history/`.

# pf4b-history

- **Record**: [`research/inventory/pf4b-history/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf4b-history/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf4b-history/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf4b/7.2.1.7/), v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/v4f4/7.2.1.7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf4b-history/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 4b (revision 7, 28 Oct 2005) prints Section 7.2.1.7 as pp.0-25 of main text with 13 run-in subsections, exercises 1-32 on pp.25-27, answers on pp.28-33 and an index on pp.34-37; printed page = PDF page - 5. | [`inventory/units/pf4b/7.2.1.7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.toml); [`research/inventory/pf4b-history/data/structure.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/structure.json) — Assumes: pages are the draft's own, not Fascicle 4's or Volume 4A's |
| [2](#finding-2) | observation | The title page names the draft 'History of combinatorial generation' while its section heading and running heads read 'History and further references'. | [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc4b-ps-gz) pp.i, 0, 1 |
| [3](#finding-3) | observation | The section states no algorithm or theorem in its main text; its one lettered algorithm (steps N1-N5) is in answer 16, generating compositions of n with parts at most q, an exercise credited to Narayana Pandita (1356). | [`inventory/units/pf4b/7.2.1.7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.toml) algorithms; [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc4b-ps-gz) pp.26, 30 — Assumes: labels are Knuth's step letters |
| [4](#finding-4) | observation | Figures are numbered 44-47 with no Fig. 43 in this draft (pf4a ends at Fig. 42). | [`research/inventory/pf4b-history/data/structure.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/structure.json) figures; [`inventory/units/pf4a/7.2.1.6.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4a/7.2.1.6.toml) — Assumes: the gap may be filled by a figure in another section's draft; not established |
| [5](#finding-5) | method | When a dvips Type 3 PDF reports no font names, bold run-in heads can be detected by comparing each leading glyph's advance with the commonest advance of the same letter on the page (bold > 6% wider); 13 heads found, two plain-text look-alikes rejected and confirmed by page image. | [`research/inventory/pf4b-history/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/LOG.md) Attempt 1 — Assumes: Computer Modern bold is wider than roman for every letter used |
| [6](#finding-6) | observation | Preface p.iv asks who deserves credit for exercises 2, 8, 10, 17, 20, 26 and 27, and says answer 6 poses two historical problems Knuth could not resolve. | [`inventory/units/pf4b/7.2.1.7.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.exercises.tsv) knuth_lists |
| [7](#finding-7) | observation | All 23 err4f4 rows located in v4f4:7.2.1.7 map onto pf4b with two constant offsets, printed Fascicle 4 pp.50-75 = draft + 48 and pp.106-111 = draft + 78: 14 exact by named item, 8 exact by a replaced reading on the mapped page, 1 page-only. | [`research/inventory/pf4b-history/data/errata-align-4f4.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/errata-align-4f4.tsv); tools/align_err4f4.py — Assumes: the err4f4 rows' item locators (provisional in inventory/errata) are as recorded |
| [8](#finding-8) | observation | The draft carries the pre-correction reading of every checked erratum (11 of 11) and none of the new readings (8 of 8), including two errors later corrected in print: exercise 17 citing exercise 15's algorithm and answer 22 citing exercise 20(c). | [`research/inventory/pf4b-history/data/errata-align-4f4.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/errata-align-4f4.tsv) columns before_in_draft, after_absent_from_draft — Assumes: keyword presence on a page stands for the reading, not a line-exact match |
| [9](#finding-9) | next | With the offsets established, the v4f4:7.2.1.7 rows' page-zone locations in inventory/errata/err4f4.textxt/ can move from provisional towards observed by citing this alignment, and a printed v4f4:7.2.1.7 unit record can be given pages 48-75 and 106-111 by provenance (campaign lead 2). | [`research/inventory/pf4b-history/data/errata-align-4f4.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/errata-align-4f4.tsv) — Assumes: the constant shift holds for lines not named by any erratum |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/accuracy_check.py)
- [`tools/align_err4f4.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/align_err4f4.py)
- [`tools/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/build.py)
- [`tools/structure.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/structure.py)
