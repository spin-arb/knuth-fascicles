# pf4b-history

> Investigation research/inventory/pf4b-history/ of the knuth-fascicles inventory: 7 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-75/research/inventory/pf4b-history/

Investigation `research/inventory/pf4b-history/`.

# pf4b-history

- **Record**: [`research/inventory/pf4b-history/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf4b-history/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf4b-history/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-75/works/pf4b/7.2.1.7/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf4b-history/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 4b (revision 7, 28 Oct 2005) prints Section 7.2.1.7 as pp.0-25 of main text with 13 run-in subsections, exercises 1-32 on pp.25-27, answers on pp.28-33 and an index on pp.34-37; printed page = PDF page - 5. | [`inventory/units/pf4b/7.2.1.7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.toml); [`research/inventory/pf4b-history/data/structure.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/structure.json) — Assumes: pages are the draft's own, not Fascicle 4's or Volume 4A's |
| [2](#finding-2) | observation | The title page names the draft 'History of combinatorial generation' while its section heading and running heads read 'History and further references'. | [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-75/sources/#src-fasc4b-ps-gz) pp.i, 0, 1 |
| [3](#finding-3) | observation | The section states no algorithm or theorem in its main text; its one lettered algorithm (steps N1-N5) is in answer 16, generating compositions of n with parts at most q, an exercise credited to Narayana Pandita (1356). | [`inventory/units/pf4b/7.2.1.7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.toml) algorithms; [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-75/sources/#src-fasc4b-ps-gz) pp.26, 30 — Assumes: labels are Knuth's step letters |
| [4](#finding-4) | observation | Figures are numbered 44-47 with no Fig. 43 in this draft (pf4a ends at Fig. 42). | [`research/inventory/pf4b-history/data/structure.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/data/structure.json) figures; [`inventory/units/pf4a/7.2.1.6.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4a/7.2.1.6.toml) — Assumes: the gap may be filled by a figure in another section's draft; not established |
| [5](#finding-5) | method | When a dvips Type 3 PDF reports no font names, bold run-in heads can be detected by comparing each leading glyph's advance with the commonest advance of the same letter on the page (bold > 6% wider); 13 heads found, two plain-text look-alikes rejected and confirmed by page image. | [`research/inventory/pf4b-history/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/LOG.md) Attempt 1 — Assumes: Computer Modern bold is wider than roman for every letter used |
| [6](#finding-6) | observation | Preface p.iv asks who deserves credit for exercises 2, 8, 10, 17, 20, 26 and 27, and says answer 6 poses two historical problems Knuth could not resolve. | [`inventory/units/pf4b/7.2.1.7.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4b/7.2.1.7.exercises.tsv) knuth_lists |
| [7](#finding-7) | next | Align err4f4's 7.2.1.7 rows (located by page zone) with this draft's items and update the pf4b and v4f4 surface rows' errata columns. | [`research/errata/err4f4-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/README.md); [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv) rows v4f4, pf4b — Assumes: err4f4 entries keyed to Fascicle 4 pages can be matched to draft items by exercise, equation and figure numbers |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/accuracy_check.py)
- [`tools/build.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/build.py)
- [`tools/structure.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history/tools/structure.py)
