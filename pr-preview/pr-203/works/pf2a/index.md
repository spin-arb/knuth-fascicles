# Pre-fascicle 2a: Generating all n-tuples

> Pre-fascicle 2a of The Art of Computer Programming (pf2a): Generating all n-tuples. 3 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/

- **Identifier**: `pf2a`
- **Kind**: Pre-fascicle
- **Section span**: 7.2–7.2.1.1
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2/) | [Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2/) | 1 | – | – | 0 | (observed) |
| [§7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/) | [Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/) | 1 | – | – | 0 | (observed) |
| [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/) | [Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/) | 1-39 | 10 | 6 | 112 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | unit records' `incorporated_into` (e.g. v4f2 [§7.2 Generating all possibilities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2/)) | (provisional) |
| draft of material printed in | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f2/): 93 of 102 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.1.1A (Almost-linear bit-shift generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1a/)
- [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1d/)
- [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1f/)
- [Algorithm 7.2.1.1G (Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1g/)
- [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1h/)
- [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1k/)
- [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1l/)
- [Algorithm 7.2.1.1M (Mixed-radix generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1m/)
- [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1r/)
- [Algorithm 7.2.1.1S (Generic shift register generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-1s/)
- [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/balanced-gray-code/)
- [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/)
- [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/focus-pointers/)
- [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-binary-code/)
- [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-cycle/)
- [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-path/)
- [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/loopless-generation/)
- [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mixed-radix-gray-code/)
- [Monotonic Gray path](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotonic-gray-code/)
- [Prime string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prime-string/)
- [Walsh functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/walsh-function/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2a-ps-gz) | text | [Pre-Fascicle 2a: a draft of Section 7.2.1.1, Generating all n-tuples (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc2a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (3 of 3: 7.2, 7.2.1, 7.2.1.1 unit records; 10 algorithms, 6 theorems/corollaries/definitions, Table 1, Figs. 10-17, 112 exercises in a sidecar; defines/uses pending)
- **Errata resolved**: unknown (errata are keyed to the printed v4f2; data/errata-align-4f2.tsv maps 93 of 102 testable err4f2 locators exactly onto these drafts)
- **State**: provisional record set (fascicle-inventory--prefascicles-2a-2b)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
