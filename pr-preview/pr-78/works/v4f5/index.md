# Volume 4, Fascicle 5: Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links

> Volume 4, Fascicle 5 of The Art of Computer Programming (v4f5): Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links. 6 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/

- **Identifier**: `v4f5`
- **Kind**: Fascicle
- **Section span**: 7.2.2–7.2.2.1
- **Title source**: [`inventory/units/v4f5/_work.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f5/_work.toml)
- **Edition read**: printed fascicle (2019) located through err4f5.textxt page keys and the pf5a/pf5b/pf5c alpha-test drafts with measured page offsets; the printed text itself is not freely available and was not read
- **Body pages**: 1-181 (MPR 1-27, 7.2.2 28-61, p.62 unknown, 7.2.2.1 63-181; provisional zones)
- **Answer pages**: 182-359 (MPR 182-205, 7.2.2 206-223, 7.2.2.1 224-359; provisional zones; p.360 carries a later-added answer)
- **Index pages**: 361-383 (start from the err4f5 head; end provisional)
- **Incorporated into**: v4b — provisional; Fascicles 5 and 6 became Volume 4B (2022)

The six draft zones, shifted by their measured offsets, tile the printed body and answers with no overlap; 135 errata anchors fall exactly on the predicted page, 17 within the named item's span, 1 outside it (research/inventory/v4f5-printed-units/data/errata-anchors.tsv).

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§front-matter](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/front-matter/) | [Front matter (title, copyright and contents pages)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/front-matter/) | ii-viii (span provisional) | – | – | 0 | (provisional) |
| [§index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/index/) | [Index and Glossary](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/index/) | 361-383 (start observed from the err4f5 head 'and following'; end provisional: p.384 holds a section added after the index in a later printing) | – | – | 0 | (provisional) |
| [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/mpr/) | [Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/mpr/) | 1-27 | – | – | unknown | (provisional) |
| [§preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/preface/) | [Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/preface/) | iv (only page established) | – | – | 0 | (provisional) |
| [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/7.2.2/) | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/7.2.2/) | 28-61 | 8 | 2 | unknown | (provisional) |
| [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/7.2.2.1/) | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/7.2.2.1/) | 63-181 | 12 | 3 | unknown | (provisional) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4b/) | unit records' `incorporated_into` (e.g. `v4b:mpr` (no unit record yet); same section number recorded in [pf5a §mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5a/mpr/), [v4f5 §mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4f5/mpr/)) | (provisional) |
| incorporates (from draft) | [pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5a/) | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5a/mpr/) records `incorporated_into = v4f5:mpr` | (provisional) |
| incorporates (from draft) | [pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5b/) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5b/7.2.2/) records `incorporated_into = v4f5:7.2.2` | (provisional) |
| incorporates (from draft) | [pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5c/) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/pf5c/7.2.2.1/) records `incorporated_into = v4f5:7.2.2.1` | (provisional) |
| incorporated into | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/works/v4b/) | coverage surface: “Volume 4B: combinatorial algorithms part 2 (incorporates fascicles 5-6)” ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)) | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/concepts/algorithm-7-2-2b/)
- [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/concepts/backtracking/)
- [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/concepts/dancing-links/)

## Errata

| Source | Title | Entries (heads counted) |
|---|---|---|
| [err4f5.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/sources/#src-err4f5-ps-gz) | [Errata for Volume 4 Fascicle 5 (final, 2022)](https://www-cs-faculty.stanford.edu/~knuth/err4f5.ps.gz) | PostScript, not counted |
| [all4f5.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/sources/#src-all4f5-ps-gz) | [Errata for Volume 4 Fascicle 5, long form](https://www-cs-faculty.stanford.edu/~knuth/all4f5.ps.gz) | PostScript, not counted |
| [err4f5.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/sources/#src-err4f5-textxt) | [Errata for Volume 4 Fascicle 5, TeX form](https://www-cs-faculty.stanford.edu/~knuth/err4f5.textxt); vendored copy [`sources/knuth/errata/err4f5.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/sources/knuth/errata/err4f5.textxt) | 212 entries (94 bugs, 93 amendments, 25 improvements, 0 plans); dated 19.09.17–22.07.25 |

213 structured errata rows are recorded for this work; see [the errata index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/errata/#v4f5).

## Declared coverage

- **Inventoried**: 100% of sections, provisional (6 of 6 units: front matter, preface, MPR, 7.2.2, 7.2.2.1, index; printed pages from six draft-to-print zones with observed offsets, 152 of 153 errata item anchors agreeing; 1,391 draft items aligned, 126 observed by a naming erratum, 1 divergence; exercise sidecars; counts unknown)
- **Errata resolved**: 100% of err4f5.textxt (213 of 213 entries; the 4 page-0.666 worked examples excluded): each located in a v4f5 unit and item (169 observed against the pf5a/pf5b/pf5c drafts by old wording or aligned numbered item, 44 provisional page-zone locations), classified, 69 linked to concept records and summarised; author-checked only
- **State**: provisional record sets: errata (errata-resolution--err4f5-resolution), units (fascicle-inventory--v4f5-printed-units)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-78/coverage/).
