# Pre-fascicle 3b: Generating all partitions and set partitions

> Pre-fascicle 3b of The Art of Computer Programming (pf3b): Generating all partitions and set partitions. 2 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/

- **Identifier**: `pf3b`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.1.4–7.2.1.5
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | [Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | 0-25 | 2 | 5 | 72 | (observed) |
| [§7.2.1.5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | [Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | 25-50 | 2 | – | 82 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/) | unit records' `incorporated_into` (e.g. v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/)) | (provisional) |
| draft of material printed in | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f3/): 91 of 102 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-4h/)
- [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-4p/)
- [Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5h/)
- [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5m/)
- [Basic hypergeometric series (Heine's identity)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/basic-hypergeometric-series/)
- [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bell-number/)
- [Binary partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-partition/)
- [Tree traversal order (preorder of a binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-tree-traversal/)
- [Bonferroni inequalities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bonferroni-inequalities/)
- [Bulgarian solitaire](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bulgarian-solitaire/)
- [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/)
- [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conjugate-partition/)
- [Dilogarithm Li2(x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dilogarithm/)
- [Partition into distinct parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/distinct-part-partition/)
- [Durfee rectangle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/durfee-rectangle/)
- [Durfee square](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/durfee-square/)
- [Dyson's rank of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dyson-rank/)
- [Euler's theorem on distinct and odd parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/euler-distinct-odd-partition-theorem/)
- [Euler's summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/euler-summation-formula/)
- [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ferrers-diagram/)
- [Finite abelian group](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/finite-abelian-group/)
- [Fisher-Tippett (Gumbel) distribution](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fisher-tippett-distribution/)
- [Gale-Ryser theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gale-ryser-theorem/)
- [z-nomial (Gaussian binomial) coefficient](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gaussian-binomial-coefficient/)
- [Generating function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/generating-function/)
- [Hardy-Ramanujan-Rademacher formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hardy-ramanujan-rademacher-formula/)
- [Hook (of a Ferrers diagram)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hook/)
- [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-composition/)
- [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-partition/)
- [Jacobi's identity for prod (1 - z^k)^3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-cube-identity/)
- [Jacobi symbol](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-symbol/)
- [Jacobi's triple product identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-triple-product/)
- [Joint partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/joint-partition/)
- [Landau's theorem on tournament score vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/landau-tournament-theorem/)
- [Limit shape of a random partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/limit-shape/)
- [Index (major index) of a permutation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/major-index/)
- [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/majorization/)
- [Mellin transform](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mellin-transform/)
- [Mixed-radix notation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mixed-radix-number-system/)
- [Muirhead's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/muirhead-inequality/)
- [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-partition/)
- [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/)
- [Optimally balanced partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimally-balanced-partition/)
- [P-partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/p-partition/)
- [Bijective proof of a partition identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-bijection/)
- [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-function/)
- [Gray codes for integer partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-gray-code/)
- [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-into-m-parts/)
- [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagonal-number-theorem/)
- [Perfect partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-partition/)
- [Poisson summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/poisson-summation-formula/)
- [Quasi-polynomial](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/quasi-polynomial/)
- [Ramanujan's 1psi1 summation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-1psi1-summation/)
- [Ramanujan's congruences for p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-congruences/)
- [Random generation of combinatorial objects](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-generation/)
- [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-set-partition/)
- [Ranking and unranking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ranking-and-unranking/)
- [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-growth-string/)
- [Partition with restricted parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-partition/)
- [Rim representation of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rim-representation/)
- [Self-conjugate partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/self-conjugate-partition/)
- [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/)
- [Gray codes for set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition-gray-code/)
- [Stirling's approximation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-approximation/)
- [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-subset-number/)
- [Sum of divisors sigma(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-of-divisors-function/)
- [Equal sum and product equation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-product-equation/)
- [Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4c/)
- [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4d/)
- [Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4e/)
- [Theorem 7.2.1.4H (cost bound for Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4h/)
- [Theorem 7.2.1.4S (Savage's Gray paths for partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4s/)
- [The Twelvefold Way](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/twelvefold-way/)
- [z-nomial (q-binomial) theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/z-nomial-theorem/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) | text | [Pre-Fascicle 3b: a draft of Sections 7.2.1.4-5, Generating all partitions (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc3b.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (2 of 2: 7.2.1.4, 7.2.1.5 unit records; 4 algorithms, 5 theorems, 4 tables, Figs. 28-35, 154 exercises in sidecars; defines/uses filled: 14 + 9 concept records (fascicle-inventory--concepts-combinations-partitions))
- **Errata resolved**: unknown (errata are keyed to the printed v4f3; data/errata-align-4f3.tsv maps 91 of 102 testable err4f3 locators exactly onto these drafts)
- **State**: provisional record set (fascicle-inventory--prefascicles-3a-3b)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
