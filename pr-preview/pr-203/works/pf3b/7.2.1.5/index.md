# §7.2.1.5 Generating all set partitions · pf3b

> Section 7.2.1.5, Generating all set partitions, in Pre-fascicle 3b (pf3b) of The Art of Computer Programming: 2 algorithms, 3 figures, 1 table, 82 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 3b (draft), §7.2.1.5, pp. 25-50. Inventory record pf3b:7.2.1.5: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/

- **Record**: `pf3b:7.2.1.5` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.5.toml))
- **Pages**: pp. 25–50 (draft pagination)
- **Exercises**: pp. 41–50 (draft pagination)
- **Answers**: pp. 65–84 (draft pagination)
- **Edition**: pf3b zeroth printing (revision 15), 31 Mar 2005
- **Parent**: `pf3b:7.2.1` (no unit record yet); same section number recorded in [pf2a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/), [v4a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1/), [v4f2 §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f3:7.2.1.5 names this draft as draft_predecessor (research/inventory/v4f3-printed-units); was unknown before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz); [`research/inventory/prefascicles-3a-3b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/LOG.md)

Set partitions as restricted growth strings (Algorithm H, lexicographic order), Gray codes for them, the number of set partitions with starred asymptotic estimates, random set partitions, and partitions of a multiset (Algorithm M, multipartitions in decreasing lexicographic order). Table 1 (radix sorting and multipartitions, numbered within this section); Figs. 33-35. No answer head for exercises 74 and 77. Same page offsets to the printed Fascicle 3 as 7.2.1.4 (+36 text, +59 answers).

Same section number in other works: v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/), v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 27 | Gray codes for set partitions  | – |
| 28 | The number of set partitions  | – |
| 29 | ‡ Asymptotic estimates (starred)  | – |
| 36 | ‡ Random set partitions (starred)  | – |
| 38 | ‡ Partitions of a multiset (starred)  | – |
| 41 | Exercises  | – |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#alg-H) | Restricted growth strings in lexicographic order | 26 | H1–H6 (6 steps) | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.26 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#alg-M) | Multipartitions in decreasing lexicographic order | 39 | M1–M6 (6 steps) | (observed) | [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.39 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#fig-33) | – | 30 | – | – |
| [Fig. 34](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#fig-34) | – | 34 | – | – |
| [Fig. 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#fig-35) | – | 37 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/#table-1) | – | 41 | – | – |

## Exercises

- **Count**: 82
- **Ranges**: 1-82
- **Recommended (Knuth's ▸ marks)**: 19
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-18) [M46], [66](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-66) [M46], [74](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-74) [M46], [77](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-77) [HM46]
- **Dummy exercises not counted**: []

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5h/), [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5m/), [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bell-number/), [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-partition/), [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-set-partition/), [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-growth-string/), [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/), [Gray codes for set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition-gray-code/), [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-subset-number/)
- **Uses**: [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-partition/), [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-function/), [z-nomial (Gaussian binomial) coefficient](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gaussian-binomial-coefficient/), [Stirling's approximation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-approximation/)

Basis of the list: concept records: fascicle-inventory--concepts-combinations-partitions

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 4.7N | v2 [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.7/#alg-N) in §4.7 |
| algorithm 5.2.5R | v3 [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.2.5/#alg-R) in §5.2.5 |
| exercise 1.2.5-20 | not inventoried |
| exercise 1.2.5-21 | not inventoried |
| exercise 5.1.2-16 | not inventoried |
| exercise 5.1.3-25 | not inventoried |
| exercise 7.2.1.4-55 | pf3b [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4a [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4f3 [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/exercises/#ex-55) in §7.2.1.4 |
| section 2.3.3 | v1 [§2.3.3 Other Representations of Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.3/) |
| section 5.1.1 | v3 [§5.1.1 Inversions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.1/) |
| section 5.1.3 | v3 [§5.1.3 Runs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.3/) |
| section 7.2.1.2 | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/), v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/), v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) |
| section 7.2.1.4 | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/), v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| section 7.2.1.7 | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/), v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.7/), v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.7/) |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | exercise 7.2.1.5-63 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | section 7.2.1.5 |
| pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | section 7.2.1.5 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | exercise 7.2.1.5-12 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.5H |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.5M |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.5-27 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.5-35 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.5M |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.2.1.5-29 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.2.1.5 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.5 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.5 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.2.1.5 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.2.1.5 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.5-51 |

← [§7.2.1.4 Generating all partitions](@works/pf3b/7.2.1.4/) · [pf3b contents](@works/pf3b/#contents)
