# §7.2.1.3 Generating all combinations · pf3a

> Section 7.2.1.3, Generating all combinations, in Pre-fascicle 3a (pf3a) of The Art of Computer Programming: 5 algorithms, 8 theorems, 2 figures, 3 tables, 110 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 3a (draft), §7.2.1.3, pp. 1-35. Inventory record pf3a:7.2.1.3: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/

- **Record**: `pf3a:7.2.1.3` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3a/7.2.1.3.toml))
- **Pages**: pp. 1–35 (draft pagination)
- **Exercises**: pp. 25–35 (draft pagination)
- **Answers**: pp. 36–58 (draft pagination)
- **Edition**: pf3a zeroth printing (revision 11), 31 Mar 2005
- **Parent**: `pf3a:7.2.1` (no unit record yet); same section number recorded in [pf2a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/), [v4a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1/), [v4f2 §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f3:7.2.1.3 names this draft as draft_predecessor (research/inventory/v4f3-printed-units); was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz); [`research/inventory/prefascicles-3a-3b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/LOG.md)

Lexicographic generation of combinations (Algorithms L and T, both titled lexicographic combinations), filling a rucksack (Algorithm F), binomial trees, revolving-door Gray codes (Algorithm R), near-perfect and perfect schemes with Chase's sequence (Algorithm C), multiset combinations and shadows. Tables 1-3; Figs. 26-27. Every exercise has an answer head. Pages are this 2005 draft's; they coincide with the printed Fascicle 3 (2005) for 7.2.1.3's text and exercises and are 51 pages earlier for its answers (research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv).

Same section number in other works: v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/), v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 4 | Lexicographic generation  | – |
| 6 | Binomial trees  | – |
| 8 | Gray codes for combinations  | – |
| 11 | Near-perfect schemes  | – |
| 13 | ‡ Analysis of Chase's sequence (starred)  | – |
| 14 | ‡ Near-perfect multiset permutations (starred)  | – |
| 15 | ‡ Perfect schemes (starred)  | – |
| 16 | ‡ Combinations of a multiset (starred)  | – |
| 18 | ‡ Shadows (starred)  | – |
| 25 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-L) | Lexicographic combinations | 4 | L1–L5 (5 steps) | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.4 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-T) | Lexicographic combinations | 5 | T1–T6 (6 steps) | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.5 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-F) | Filling a rucksack | 7 | F1–F5 (5 steps) | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.7 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-R) | Revolving-door combinations | 9 | R1–R5 (5 steps) | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.9 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-C) | Chase's sequence | 13 | C1–C7 (7 steps) | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.13 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-L) | – | 6 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.6 |
| [Theorem N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-N) | – | 11 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.11 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-P) | – | 15 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.15 |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-K) | – | 18 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.18 |
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-M) | – | 19 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.19 |
| [Theorem W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#thm-W) | – | 22 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.22 |
| [Lemma S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#lemma-S) | – | 23 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.23 |
| [Corollary C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#cor-C) | – | 25 | (observed) | [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz) p.25 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 26](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#fig-26) | – | 17 | – | – |
| [Fig. 27](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#fig-27) | – | 21 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#table-1) | – | 3 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#table-2) | – | 12 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#table-3) | – | 21 | – | – |

## Exercises

- **Count**: 110
- **Ranges**: 1-110
- **Recommended (Knuth's ▸ marks)**: 27
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/#ex-53) [M46], [56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/#ex-56) [M49], [67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/#ex-67) [46], [83](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/#ex-83) [HM46]
- **Dummy exercises not counted**: []

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.3C (Chase's sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3c/), [Algorithm 7.2.1.3F (Filling a rucksack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3f/), [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3l/), [Algorithm 7.2.1.3R (Revolving-door combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3r/), [Algorithm 7.2.1.3T (Lexicographic combinations, tuned)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3t/), [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binomial-tree/), [Chase's sequence C_st](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/chases-sequence/), [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/), [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combinatorial-number-system/), [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-combination/), [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/near-perfect-combination-scheme/), [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/revolving-door-gray-code/), [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/shadow/), [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3k/), [Theorem 7.2.1.3L (rank of a combination in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3l/), [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3m/), [Theorem 7.2.1.3N (near-perfect genlex listings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3n/), [Theorem 7.2.1.3P (perfect schemes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3p/), [Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3w/), [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-composition/)
- **Uses**: [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/), [Algorithm 7.2.1.2L (Lexicographic permutation generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2l/), [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-binary-code/), [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/)

Basis of the list: concept records: fascicle-inventory--concepts-combinations-partitions

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 7.2.1.2C | pf2b [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-C) in §7.2.1.2, v4a [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/#alg-C) in §7.2.1.2, v4f2 [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-C) in §7.2.1.2 |
| algorithm 7.2.1.2L | pf2b [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-L) in §7.2.1.2, v4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/#alg-L) in §7.2.1.2, v4f2 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-L) in §7.2.1.2 |
| algorithm 7.2.1.2P | pf2b [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/#alg-P) in §7.2.1.2, v4a [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/#alg-P) in §7.2.1.2, v4f2 [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-P) in §7.2.1.2 |
| exercise 1.2.6-60 | not inventoried |
| exercise 2.3.2-5 | not inventoried |
| exercise 5.1.2-16 | not inventoried |
| exercise 6.1-18 | not inventoried |
| exercise 7.1-00 | not inventoried |
| section 3.4.2 | v2 [§3.4.2 Random Sampling and Shuffling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/) |
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.3/) |
| section 7.2.1.1 | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | section 7.2.1.3 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | algorithm 7.2.1.3L |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | section 7.2.1.3 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.3R |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.3-106 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.3 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | theorem 7.2.1.3L |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | theorem 7.2.1.3L |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | algorithm 7.2.1.3R |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | algorithm 7.2.1.3R |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.3-106 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | algorithm 7.2.1.3L |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | algorithm 7.2.1.3T |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | section 7.2.1.3 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | theorem 7.2.1.3L |

[pf3a contents](@works/pf3a/#contents)
