# Volume 4, Fascicle 6: Satisfiability

> Volume 4, Fascicle 6 of The Art of Computer Programming (v4f6): Satisfiability. 5 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/

- **Identifier**: `v4f6`
- **Kind**: Fascicle
- **Section span**: 7.2.2.2
- **Title source**: [`inventory/units/v4f6/_work.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f6/_work.toml)
- **Edition read**: printed fascicle (2015) located through err4f6.textxt page keys and the pf6a alpha draft, whose pagination it shares; the printed text itself was not read
- **Body pages**: 1-132 (7.2.2.2 text), exercises 133-184
- **Answer pages**: 185-291
- **Index pages**: 292 (algorithms and theorems), 293-310
- **Incorporated into**: v4b

xiii+310 pp. (taocp.html). Volume 4B (2022) incorporates it (taocp.html: the fascicle errata make the fascicles preceding 4B essentially consistent with its first printing).

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§front-matter](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/front-matter/) | [Front matter (title, copyright and contents pages)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/front-matter/) | i-xiii | – | – | 0 | (provisional) |
| [§index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/index/) | [Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/index/) | 293-310 | – | – | 0 | (provisional) |
| [§index-to-algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/index-to-algorithms/) | [Index to Algorithms and Theorems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/index-to-algorithms/) | 292 | – | – | 0 | (provisional) |
| [§preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/preface/) | [Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/preface/) | iii-vii | – | – | 0 | (provisional) |
| [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/7.2.2.2/) | [Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/7.2.2.2/) | 1-132 | 22 | 16 | 526 | (provisional) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4b/) | unit records' `incorporated_into` (e.g. `v4b:7.2.2.2` (no unit record yet); same section number recorded in [pf6a §7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/pf6a/7.2.2.2/), [v4f6 §7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4f6/7.2.2.2/)) | (provisional) |
| incorporates (from draft) | [pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/pf6a/) | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/pf6a/7.2.2.2/) records `incorporated_into = v4f6:7.2.2.2` | (provisional) |
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/works/v4b/) | coverage surface: “Volume 4B: combinatorial algorithms part 2 (incorporates fascicles 5-6)” ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)) | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.2.2A (Satisfiability by backtracking)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2a/)
- [Algorithm 7.2.2.2B (Satisfiability by watching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2b/)
- [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2c/)
- [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2d/)
- [Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2l/)
- [Algorithm 7.2.2.2S (survey propagation SAT solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2s/)
- [Algorithm 7.2.2.2W (WalkSAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/algorithm-7-2-2-2w/)
- [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/concepts/satisfiability-problem/)

## Errata

| Source | Title | Entries (heads counted) |
|---|---|---|
| [err4f6.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/sources/#src-err4f6-ps-gz) | [Errata for Volume 4 Fascicle 6 (final, 2022)](https://www-cs-faculty.stanford.edu/~knuth/err4f6.ps.gz) | PostScript, not counted |
| [all4f6.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/sources/#src-all4f6-ps-gz) | [Errata for Volume 4 Fascicle 6, long form](https://www-cs-faculty.stanford.edu/~knuth/all4f6.ps.gz) | PostScript, not counted |
| [err4f6.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/sources/#src-err4f6-textxt) | [Errata for Volume 4 Fascicle 6, TeX form](https://www-cs-faculty.stanford.edu/~knuth/err4f6.textxt); vendored copy [`sources/knuth/errata/err4f6.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/sources/knuth/errata/err4f6.textxt) | 203 entries (95 bugs, 79 amendments, 29 improvements, 0 plans); dated 06.03.19–22.07.21 |

207 structured errata rows are recorded for this work; see [the errata index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/errata/#v4f6).

## Declared coverage

- **Inventoried**: 100% of sections (5 of 5 units: front matter, preface, 7.2.2.2, index to algorithms, index), aligned page for page to pf6a: 149 err4f6 keys naming a numbered item agree with the draft page (141 same page, 8 continuation, 0 differ) and xiii+310 pp. matches the draft; 7.2.2.2 lists 51 subsections, 22 algorithms, 16 theorems, 23 figures, 7 tables and 526 exercises in a sidecar, observed where an errata key names the item, otherwise provisional; printed text not read
- **Errata resolved**: 100% of err4f6.textxt (207 of 207 entries; the 4 page-0.666 worked examples excluded): each located in a v4f6 unit and item (200 observed against the pf6a draft, whose pagination matches the printed fascicle at every named anchor; 7 provisional: title page, 3 preface lines, 3 text lines), classified, 54 linked to concept records and summarised; author-checked only
- **State**: provisional record set (fascicle-inventory--v4f6-v4f7-printed-units); errata column: provisional record set (errata-resolution--err4f6-resolution)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-82/coverage/).
