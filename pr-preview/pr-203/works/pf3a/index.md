# Pre-fascicle 3a: Generating all combinations

> Pre-fascicle 3a of The Art of Computer Programming (pf3a): Generating all combinations. 1 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/

- **Identifier**: `pf3a`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.1.3
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | [Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | 1-35 | 5 | 8 | 110 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/) | unit records' `incorporated_into` (e.g. v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/)) | (provisional) |
| draft of material printed in | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f3/): 91 of 102 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.1.2L (Lexicographic permutation generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2l/)
- [Algorithm 7.2.1.3C (Chase's sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3c/)
- [Algorithm 7.2.1.3F (Filling a rucksack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3f/)
- [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3l/)
- [Algorithm 7.2.1.3R (Revolving-door combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3r/)
- [Algorithm 7.2.1.3T (Lexicographic combinations, tuned)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3t/)
- [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binomial-tree/)
- [Chase's sequence C_st](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/chases-sequence/)
- [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/)
- [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combinatorial-number-system/)
- [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/)
- [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-binary-code/)
- [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-composition/)
- [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-combination/)
- [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/)
- [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/near-perfect-combination-scheme/)
- [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/revolving-door-gray-code/)
- [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/shadow/)
- [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3k/)
- [Theorem 7.2.1.3L (rank of a combination in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3l/)
- [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3m/)
- [Theorem 7.2.1.3N (near-perfect genlex listings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3n/)
- [Theorem 7.2.1.3P (perfect schemes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3p/)
- [Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3w/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) | text | [Pre-Fascicle 3a: a draft of Section 7.2.1.3, Generating all combinations (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc3a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.2.1.3 unit record; 5 algorithms, 8 theorems/lemmas/corollaries, Tables 1-3, Figs. 26-27, 110 exercises in a sidecar; defines/uses filled: 19 concept records (fascicle-inventory--concepts-combinations-partitions))
- **Errata resolved**: unknown (errata are keyed to the printed v4f3; data/errata-align-4f3.tsv maps 91 of 102 testable err4f3 locators exactly onto these drafts)
- **State**: provisional record set (fascicle-inventory--prefascicles-3a-3b)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
