# §7 Introduction to combinatorial searching · pf0a

> Section 7, Introduction to combinatorial searching, in Pre-fascicle 0a (pf0a) of The Art of Computer Programming: 2 algorithms, 1 program, 3 theorems, 5 figures, 145 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 0a (draft), §7, pp. 1-35. Inventory record pf0a:7: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/

- **Record**: `pf0a:7` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0a/7.toml))
- **Pages**: pp. 1–35 (draft pagination)
- **Exercises**: pp. 36–46 (draft pagination)
- **Answers**: pp. 47–66 (draft pagination)
- **Edition**: pf0a pre-fascicle 0a, zeroth printing (revision 3), 30 January 2008 (copyright page); preface dated 28 April 2007
- **Incorporated into**: v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) — provisional; basis: title page 'A draft of Section 7: Introduction to combinatorial searching', section-number and title match with v4f0:7, and the v4f0:7 printed zone pp.1-35 / 36-46 / answers at offset 0 equal to these draft folios for text and exercises (research/inventory/v4f0-published-unit-records)
- **Standing**: (observed)
- **Evidence**: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz); [`research/inventory/pf0a-combinatorial-intro/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-combinatorial-intro/LOG.md); [`research/inventory/pf0a-concepts/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/LOG.md)

Pre-fascicle 0a (2008 draft) of the opening of Chapter 7: the five basic questions (existence, construction, enumeration, generation, optimization) on Langford pairs; orthogonal latin squares from Ozanam and Euler to Parker's transversal method and its exact-cover reformulation; the 5757 SGB five-letter words and the graphs words(n,l,t,s); a primer of graph theory (subgraphs, isomorphism, automorphisms, distance, girth, diameter, components, Hamiltonian paths, k-coloring and Theorem B, digraphs, walks, adjacency matrices and their powers); the SGB data structures (vertex and arc nodes, ARCS/NEXT/TIP, utility fields); Algorithm B; SGB generators (roget, book, plane_miles, plane_lisa, raman, random_graph, subsets, parts, simplex, board, miles, econ, games, risc); graph algebra (complement, line graph, union, direct sum, join, Cartesian, direct, strong, odd and lexicographic products); graphical degree sequences (Havel's method as Algorithm H, majorization, Lemma M, Corollary H); networks; hypergraphs, incidence matrices, duals and r-uniform hypergraphs; covers and independent sets, independence, chromatic and clique numbers; the exact cover problem defined. The front matter also carries a draft Preface to Volume 4 (pp.v-ix); the back matter is an Index and Glossary (pp.67-74).

Same section number in other works: v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/), v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/), v4f2 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7/), v4f3 [§7 Chapter 7 opening page (page 0)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7/), v4f4 [§7 Chapter 7 note (page 1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 1 | Chapter 7. Combinatorial searching (chapter opening, with its four epigraphs; Langford pairs and the five basic questions) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.1 |
| 3 | Orthogonal latin squares  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.3 (bold run-in heading) |
| 7 | Puzzles versus the real world  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.7 (bold run-in heading) |
| 9 | The five-letter words of English  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.9 (bold run-in heading) |
| 11 | Graphs from words  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.11 (bold run-in heading) |
| 13 | Graph theory: The basics  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.13 (bold run-in heading) |
| 15 | Paths and cycles  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.15 (bold run-in heading) |
| 17 | Coloring  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17 (bold run-in heading) |
| 18 | Directed graphs  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.18 (bold run-in heading) |
| 19 | Representation of graphs and digraphs  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.19 (bold run-in heading) |
| 22 | A simple graph algorithm  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.22 (bold run-in heading) |
| 23 | Examples of graphs  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.23 (bold run-in heading) |
| 26 | Graph algebra  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.26 (bold run-in heading) |
| 29 | ‡ Graphical degree sequences  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.29 (bold run-in heading) |
| 31 | Beyond graphs  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.31 (bold run-in heading) |
| 32 | Hypergraphs  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.32 (bold run-in heading) |
| 34 | Covering and independence  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.34 (bold run-in heading) |
| 36 | Exercises  | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.36 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#alg-B) | Bipartiteness testing | 22–23 | B1–B8 (8 steps) | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.22-23 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#alg-H) | Graph generator for specified degrees | 30 | H1–H4 (4 steps) | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.30 |

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Unknown ](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#unknown) | MMIX program for Algorithm B (unlettered) (in the answers; MMIXAL code in the answer to exercise 71, its lines commented with the step names B1-B8; implements pf0a:7:alg-B) | 56–57 | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.56-57 (answer 71) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#thm-B) | – | 17 | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17 |
| [Lemma M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#lemma-M) | – | 30 | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.30 |
| [Corollary H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#cor-H) | – | 30 | (observed) | [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.30 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#fig-1) | – (in the main; the sixteen court cards arranged with no agreement in any line of four (Ozanam's puzzle)) | 4 | – | – |
| [Fig. 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#fig-2) | – (in the main; six example graphs: P5, C5, K5, the 3-cube, the Petersen graph, Chvatal's graph) | 14 | – | – |
| [Fig. 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#fig-3) | – (in the main; a digraph of order 17 and size 18 from a detective novel's berth alibis) | 19 | – | – |
| [Fig. 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#fig-4) | – (in the main; a digital rendition of the Mona Lisa (SGB plane_lisa data)) | 24 | – | – |
| [Fig. 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/#fig-5) | – (in the main; samples of SGB board and simplex graphs) | 25 | – | – |

## Exercises

- **Count**: 145
- **Ranges**: 1-145
- **Recommended (Knuth's ▸ marks)**: 41
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/exercises/#ex-15) [50], [16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/exercises/#ex-16) [48], [67](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/exercises/#ex-67) [M48], [125](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/exercises/#ex-125) [M48]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/exercises/).

## Concepts

- **Defines**: [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-pairs/), [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/exact-cover-problem/), [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/hamiltonian-cycle-problem/), [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/majorization/), [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph/), [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/directed-graph/), [Orthogonal latin squares](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/orthogonal-latin-squares/), [SGB five-letter words and the graphs words(n,l,t,s)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/sgb-word-graph/), [Stanford GraphBase (SGB) representation and generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/stanford-graphbase/), [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring/), [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-graph/), [Theorem 7B (a graph is bipartite iff it has no odd cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7b/), [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7b/), [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-algebra/), [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graphical-degree-sequence/), [Algorithm 7H (Graph generator for specified degrees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7h/), [Lemma 7M (majorized degree sequences stay graphical)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7m/), [Corollary 7H (Algorithm H succeeds on every graphical sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/corollary-7h/), [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/hypergraph/), [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/independent-set/)
- **Uses**: [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/dancing-links/), [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/depth-first-search/), [Cayley graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cayley-graph/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| chapter 5 | not inventoried |
| section 2.2.5 | v1 [§2.2.5 Doubly Linked Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/2.2.5/) |
| section 2.2.6 | v1 [§2.2.6 Arrays and Orthogonal Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/2.2.6/) |
| section 2.3.4.1 | v1 [§2.3.4.1 Free trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/2.3.4.1/) |
| section 2.3.4.2 | v1 [§2.3.4.2 Oriented trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/2.3.4.2/) |
| section 6.5 | v3 [§6.5 Retrieval on Secondary Keys](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v3/6.5/) |
| section 7.1.2 | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0c/7.1.2/), v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.1.2/), v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7.1.2/) |
| section 7.2.1.4 | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/), v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/), v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| section 7.2.2.1 | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.1/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/7.2.2.1/) |
| section 7.2.2.2 | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.2/), v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |
| section 7.2.3 | not inventoried |
| section 7.3.3 | not inventoried |
| section 7.4.1 | pf12a [§7.4.1 Components and traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf12a/7.4.1/) |
| section 7.5.1 | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf14a/7.5.1/), pf7a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.5.1/), v4f7 [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/7.5.1/) |
| section 7.5.5 | not inventoried |
| section 7.9 | not inventoried |
| algorithm 7.2.1.1L | pf2a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/#alg-L) in §7.2.1.1, v4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.1/#alg-L) in §7.2.1.1, v4f2 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7.2.1.1/#alg-L) in §7.2.1.1 |
| theorem 2.3.4.1A | v1 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1/2.3.4.1/#thm-A) in §2.3.4.1 |
| exercise 1.2.8-36 | not inventoried |
| exercise 2.3.4.2-18 | not inventoried |
| exercise 5-21 | not inventoried |
| exercise 7.2.1.4-55 | pf3b [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4a [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4f3 [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/exercises/#ex-55) in §7.2.1.4 |
| exercise 7.2.1.4-57 | pf3b [Exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-57) in §7.2.1.4, v4a [Exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/exercises/#ex-57) in §7.2.1.4, v4f3 [Exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/exercises/#ex-57) in §7.2.1.4 |
| exercise 7.2.1.6-124 | pf4a [Exercise 124](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4a/7.2.1.6/exercises/#ex-124) in §7.2.1.6, v4a [Exercise 124](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.6/exercises/#ex-124) in §7.2.1.6, v4f4 [Exercise 124](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.6/exercises/#ex-124) in §7.2.1.6 |
| exercise 7.2.2.1-00 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v1f1/1.3.2-prime/) | chapter 7 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1a/7.1.3/) | section 7 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/) | section 7 |

[pf0a contents](@works/pf0a/#contents)
