# Pre-fascicle 3b: Generating all partitions and set partitions

> Pre-fascicle 3b of The Art of Computer Programming (pf3b): Generating all partitions and set partitions. 2 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/pf3b/

- **Identifier**: `pf3b`
- **Kind**: Pre-fascicle
- **Section span**: 7.2.1.4–7.2.1.5
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/pf3b/7.2.1.4/) | [Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/pf3b/7.2.1.4/) | 0-25 | 2 | 5 | 72 | (observed) |
| [§7.2.1.5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/pf3b/7.2.1.5/) | [Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/pf3b/7.2.1.5/) | 25-50 | 2 | – | 82 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| draft of material printed in | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/works/v4f3/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/lineage/v4f3/): 91 of 102 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/algorithm-7-2-1-4h/)
- [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/algorithm-7-2-1-4p/)
- [Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/algorithm-7-2-1-5h/)
- [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/algorithm-7-2-1-5m/)
- [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/bell-number/)
- [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/combination/)
- [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/conjugate-partition/)
- [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/ferrers-diagram/)
- [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/integer-partition/)
- [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/majorization/)
- [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/multiset-partition/)
- `multiset-permutation` (no concept record yet)
- [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/partition-function/)
- [Gray codes for integer partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/partition-gray-code/)
- [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/partition-into-m-parts/)
- [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/pentagonal-number-theorem/)
- [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/random-set-partition/)
- [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/restricted-growth-string/)
- [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/set-partition/)
- [Gray codes for set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/set-partition-gray-code/)
- [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/stirling-subset-number/)
- [Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/theorem-7-2-1-4c/)
- [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/theorem-7-2-1-4d/)
- [Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/theorem-7-2-1-4e/)
- [Theorem 7.2.1.4H (cost bound for Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/theorem-7-2-1-4h/)
- [Theorem 7.2.1.4S (Savage's Gray paths for partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/concepts/theorem-7-2-1-4s/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/sources/#src-fasc3b-ps-gz) | text | [Pre-Fascicle 3b: a draft of Sections 7.2.1.4-5, Generating all partitions (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc3b.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (2 of 2: 7.2.1.4, 7.2.1.5 unit records; 4 algorithms, 5 theorems, 4 tables, Figs. 28-35, 154 exercises in sidecars; defines/uses filled: 14 + 9 concept records (fascicle-inventory--concepts-combinations-partitions))
- **Errata resolved**: unknown (errata are keyed to the printed v4f3; data/errata-align-4f3.tsv maps 91 of 102 testable err4f3 locators exactly onto these drafts)
- **State**: provisional record set (fascicle-inventory--prefascicles-3a-3b)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-126/coverage/).
