# §7.2.1.4 Generating all partitions · pf3b

> Section 7.2.1.4, Generating all partitions, in Pre-fascicle 3b (pf3b) of The Art of Computer Programming: 2 algorithms, 5 theorems, 5 figures, 3 tables, 72 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 3b (draft), §7.2.1.4, pp. 0-25. Inventory record pf3b:7.2.1.4: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/

- **Record**: `pf3b:7.2.1.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.4.toml))
- **Pages**: pp. 0–25 (draft pagination)
- **Exercises**: pp. 17–25 (draft pagination)
- **Answers**: pp. 51–65 (draft pagination)
- **Edition**: pf3b zeroth printing (revision 15), 31 Mar 2005
- **Parent**: `pf3b:7.2.1` (no unit record yet); same section number recorded in [pf2a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/), [v4a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1/), [v4f2 §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f3:7.2.1.4 names this draft as draft_predecessor (research/inventory/v4f3-printed-units); was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz); [`research/inventory/prefascicles-3a-3b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/LOG.md)

Integer partitions: generation in reverse lexicographic order (Algorithm P) and into a fixed number of parts (Algorithm H), other representations, counting partitions and parts, analysis of the algorithms, and a Gray code for partitions. Tables 1-3; Figs. 28-31, and Fig. 32 inside the exercises. No answer head for exercises 51, 61 and 63. Pages are this draft's; the printed Fascicle 3 carries the text and exercises 36 pages later and the answers 59 pages later (data/errata-align-4f3.tsv).

Same section number in other works: v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/), v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 1 | Generating all partitions of an integer  | – |
| 3 | Other representations of partitions  | – |
| 5 | The number of partitions  | – |
| 9 | The number of parts  | – |
| 13 | Analysis of the algorithms  | – |
| 15 | ‡ A Gray code for partitions (starred)  | – |
| 17 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#alg-P) | Partitions in reverse lexicographic order | 2 | P1–P6 (6 steps) | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.2 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#alg-H) | Partitions into m parts | 2 | H1–H6 (6 steps) | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.2 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#thm-D) | – | 8 | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.8 |
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#thm-E) | – | 10 | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.10 |
| [Theorem C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#thm-C) | – | 13 | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.13 |
| [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#thm-H) | – | 14 | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.14 |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#thm-S) | – | 17 | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.17 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 28](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#fig-28) | – | 4 | – | – |
| [Fig. 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#fig-29) | – | 11 | – | – |
| [Fig. 30](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#fig-30) | – | 12 | – | – |
| [Fig. 31](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#fig-31) | – | 12 | – | – |
| [Fig. 32](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#fig-32) | – | 23 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#table-1) | – | 0 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#table-2) | – | 10 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/#table-3) | – | 15 | – | – |

## Exercises

- **Count**: 72
- **Ranges**: 1-72
- **Recommended (Knuth's ▸ marks)**: 21
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-51) [M46], [62](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-62) [46], [63](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-63) [47], [71](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-71) [M46]
- **Dummy exercises not counted**: []

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-4h/), [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-4p/), [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/conjugate-partition/), [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ferrers-diagram/), [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-partition/), [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-function/), [Gray codes for integer partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-gray-code/), [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-into-m-parts/), [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagonal-number-theorem/), [Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4c/), [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4d/), [Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4e/), [Theorem 7.2.1.4H (cost bound for Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4h/), [Theorem 7.2.1.4S (Savage's Gray paths for partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4s/), [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/majorization/), [Durfee square](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/durfee-square/), [Limit shape of a random partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/limit-shape/), [Optimally balanced partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimally-balanced-partition/), [Rim representation of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rim-representation/), [The Twelvefold Way](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/twelvefold-way/)
- **Uses**: [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/), [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/), [Basic hypergeometric series (Heine's identity)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/basic-hypergeometric-series/), [Binary partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-partition/), [Tree traversal order (preorder of a binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-tree-traversal/), [Bonferroni inequalities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bonferroni-inequalities/), [Bulgarian solitaire](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bulgarian-solitaire/), [Dilogarithm Li2(x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dilogarithm/), [Partition into distinct parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/distinct-part-partition/), [Durfee rectangle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/durfee-rectangle/), [Dyson's rank of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dyson-rank/), [Euler's theorem on distinct and odd parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/euler-distinct-odd-partition-theorem/), [Euler's summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/euler-summation-formula/), [Finite abelian group](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/finite-abelian-group/), [Fisher-Tippett (Gumbel) distribution](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fisher-tippett-distribution/), [Gale-Ryser theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gale-ryser-theorem/), [z-nomial (Gaussian binomial) coefficient](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gaussian-binomial-coefficient/), [Generating function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/generating-function/), [Hardy-Ramanujan-Rademacher formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hardy-ramanujan-rademacher-formula/), [Hook (of a Ferrers diagram)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hook/), [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-composition/), [Jacobi's identity for prod (1 - z^k)^3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-cube-identity/), [Jacobi symbol](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-symbol/), [Jacobi's triple product identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/jacobi-triple-product/), [Joint partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/joint-partition/), [Landau's theorem on tournament score vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/landau-tournament-theorem/), [Index (major index) of a permutation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/major-index/), [Mellin transform](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mellin-transform/), [Mixed-radix notation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mixed-radix-number-system/), [Muirhead's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/muirhead-inequality/), [P-partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/p-partition/), [Bijective proof of a partition identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-bijection/), [Perfect partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-partition/), [Poisson summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/poisson-summation-formula/), [Quasi-polynomial](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/quasi-polynomial/), [Ramanujan's 1psi1 summation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-1psi1-summation/), [Ramanujan's congruences for p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ramanujan-congruences/), [Random generation of combinatorial objects](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-generation/), [Ranking and unranking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ranking-and-unranking/), [Partition with restricted parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-partition/), [Self-conjugate partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/self-conjugate-partition/), [Stirling's approximation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-approximation/), [Sum of divisors sigma(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-of-divisors-function/), [Equal sum and product equation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sum-product-equation/), [z-nomial (q-binomial) theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/z-nomial-theorem/)

Basis of the list: concept records: fascicle-inventory--concepts-combinations-partitions

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| exercise 1.2.5-21 | not inventoried |
| exercise 5.1.1-14 | not inventoried |
| exercise 5.1.1-20 | not inventoried |
| exercise 5.1.2-16 | not inventoried |
| exercise 5.2.2-44 | not inventoried |
| section 1.2.11.2 | v1 [§1.2.11.2 Euler's summation formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.11.2/) |
| section 1.2.8 | v1 [§1.2.8 Fibonacci Numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/1.2.8/) |
| section 5.1.4 | v3 [§5.1.4 Tableaux and Involutions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.4/) |
| section 7.2.1.3 | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/), v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/), v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/) |
| section 7.2.1.5 | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/), v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/), v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | exercise 7.2.1.4-55 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | exercise 7.2.1.4-57 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | section 7.2.1.4 |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | exercise 7.2.1.4-55 |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | section 7.2.1.4 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | exercise 7.2.1.4-47 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | exercise 7.2.1.4-55 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.4H |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.4P |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.4-31 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.4 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | table 7.2.1.4-1 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | exercise 7.2.1.4-68 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.2.1.4 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.4 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.4 |

[pf3b contents](@works/pf3b/#contents) · [§7.2.1.5 Generating all set partitions](@works/pf3b/7.2.1.5/) →
