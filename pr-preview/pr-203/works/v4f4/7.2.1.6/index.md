# §7.2.1.6 Generating all trees · v4f4

> Section 7.2.1.6, Generating all trees, in Volume 4, Fascicle 4 (v4f4) of The Art of Computer Programming: 20 algorithms, 1 theorem, 7 figures, 5 tables, 124 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 4, §7.2.1.6, pp. 2-47. Inventory record v4f4:7.2.1.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/

- **Record**: `v4f4:7.2.1.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f4/7.2.1.6.toml))
- **Pages**: pp. 2–47
- **Exercises**: pp. 33–47
- **Answers**: pp. 76–105
- **Edition**: v4f4 printed fascicle 2006 (err4f4 page keys; errata to 2010)
- **Incorporated into**: v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f4 rows mark changes 'v4a 1st printing (file note)'
- **Drafted in**: pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f4.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f4-textxt); [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz); [`research/inventory/v4f4-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/data/page-zones.tsv); [`research/inventory/v4f4-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f4-printed-units/data/item-alignment.tsv)

Printed v4f4 Generating all trees: located through the pf4a draft (pf4a pre-fascicle 4a, zeroth printing (revision 15), 28 October 2005 (title verso; copyright 2004)) with page offsets measured by err4f4 anchors (text +2, answers +30; 11+13 exact anchors, 0 divergence). 45 err4f4 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. Opening page: draft folio 0 + 2 = p.2 is provisional; the first item anchor is Algorithm P on p.5 (err4f4.textxt:9) and the first page-reading anchor p.6 (:10). Printed p.1 holds matter the draft lacks (err4f4.textxt:8 changes years on its line 4; see v4f4:7), so pp.0-1 precede the draft's folio 0 by conjecture. Figure numbers: err4f4.textxt:12 renumbers Fig. 36 (p.15) and every figure of the section by +21 in later printings; the first printing's Fig. 36 on p.15 matches the draft's Fig. 36 on folio 13 (observed), the others are the draft's numbers (provisional). Exercise 121's first-printing rating [M32] (err4f4.textxt:27, raised to M34) equals the draft's. Answer 45 gains a continuation (Skarbek's Algorithm B*) at the foot of p.105 by err4f4.textxt:66, an amendment of 2007, not a first-printing locator.

Same section number in other works: pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/), v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | 7.2.1.6. Generating all trees  | draft pf4a p.0; zone offset +2 (observed zone 7.2.1.6:text) |
| 8 | ‡ Gray codes for trees  | draft pf4a p.6; zone offset +2 (observed zone 7.2.1.6:text) |
| 12 | The number of trees  | draft pf4a p.10; zone offset +2 (observed zone 7.2.1.6:text) |
| 14 | Random trees  | draft pf4a p.12; zone offset +2 (observed zone 7.2.1.6:text) |
| 19 | ‡ Chains of subsets  | draft pf4a p.17; zone offset +2 (observed zone 7.2.1.6:text) |
| 23 | Oriented trees and forests  | draft pf4a p.21; zone offset +2 (observed zone 7.2.1.6:text) |
| 24 | Spanning trees  | draft pf4a p.22; zone offset +2 (observed zone 7.2.1.6:text) |
| 27 | ‡ Series-parallel graphs  | draft pf4a p.25; zone offset +2 (observed zone 7.2.1.6:text) |
| 29 | ‡ Refinements of Algorithm S  | draft pf4a p.27; zone offset +2 (observed zone 7.2.1.6:text) |
| 31 | A general quasi-Gray code  | draft pf4a p.29; zone offset +2 (observed zone 7.2.1.6:text) |
| 33 | Exercises  | draft pf4a p.31; zone offset +2 (observed zone 7.2.1.6:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-P) | Nested parentheses in lexicographic order | 5 | P1–P5 (5 steps) | (observed) | draft pf4a:7.2.1.6:alg-P p.3; errata err4f4.textxt:9 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-B) | Binary trees | 6 | B1–B5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-B p.4; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-N) | Near-perfect nested parentheses | 8 | N1–N5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-N p.6; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-L) | Linked binary trees by rotations | 10 | L1–L5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-L p.8; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-U) | Unrank a string of nested parentheses | 14 | U1–U4 (4 steps) | (provisional) | draft pf4a:7.2.1.6:alg-U p.12; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-W) | Uniformly random strings of nested parentheses | 15 | W1–W4 (4 steps) | (provisional) | draft pf4a:7.2.1.6:alg-W p.13; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-R) | Growing a random binary tree | 19 | R1–R3 (3 steps) | (provisional) | draft pf4a:7.2.1.6:alg-R p.17; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-H) | Learning a monotone Boolean function | 22 | H1–H4 (4 steps) | (provisional) | draft pf4a:7.2.1.6:alg-H p.20; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-O) | Oriented forests | 24 | O1–O5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-O p.22; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-S) | All spanning trees | 26–27 | S1–S9 (9 steps) | (provisional) | draft pf4a:7.2.1.6:alg-S p.24-25; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-Q) | Prepostorder successor in a triply linked forest | 32–33 | Q1–Q7 (7 steps) | (provisional) | draft pf4a:7.2.1.6:alg-Q p.30-31; zone offset +2 (observed zone 7.2.1.6:text) |
| [Algorithm Z](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-Z) | – (in the answers) | 76 | Z1–Z5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-Z p.46; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-T) | – (in the answers) | 79 | T1–T5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-T p.49; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-G) | – (in the answers) | 79 | G1–G6 (6 steps) | (provisional) | draft pf4a:7.2.1.6:alg-G p.49; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-K) | – (in the answers) | 79–80 | K1–K6 (6 steps) | (provisional) | draft pf4a:7.2.1.6:alg-K p.49-50; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-M) | – (in the answers) | 80 | M1–M5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-M p.50; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-A) | – (in the answers) | 91–92 | A1–A4 (4 steps) | (provisional) | draft pf4a:7.2.1.6:alg-A p.61-62; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-I) | – (in the answers) | 92 | I1–I6 (6 steps) | (observed) | draft pf4a:7.2.1.6:alg-I p.62; errata err4f4.textxt:53 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-X) | – (in the answers) | 95 | X1–X5 (5 steps) | (provisional) | draft pf4a:7.2.1.6:alg-X p.65; zone offset +30 (observed zone 7.2.1.6:answers) |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#alg-F) | – (in the answers) | 98–99 | F1–F6 (6 steps) | (observed) | draft pf4a:7.2.1.6:alg-F p.68-69; errata err4f4.textxt:54 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#thm-S) | cube of a connected graph is Hamiltonian; Sekanina | 32 | (observed) | draft pf4a:7.2.1.6:thm-S p.30; errata err4f4.textxt:22 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 36](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-36) | – | 15 | (observed) | draft pf4a:7.2.1.6:fig-36 p.13; errata err4f4.textxt:12 |
| [Fig. 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-37) | – | 16 | (provisional) | draft pf4a:7.2.1.6:fig-37 p.14; zone offset +2 (observed zone 7.2.1.6:text) |
| [Fig. 38](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-38) | – | 17 | (provisional) | draft pf4a:7.2.1.6:fig-38 p.15; zone offset +2 (observed zone 7.2.1.6:text) |
| [Fig. 39](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-39) | – | 35 | (provisional) | draft pf4a:7.2.1.6:fig-39 p.33; zone offset +2 (observed zone 7.2.1.6:text) |
| [Fig. 40](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-40) | – | 36 | (provisional) | draft pf4a:7.2.1.6:fig-40 p.34; zone offset +2 (observed zone 7.2.1.6:text) |
| [Fig. 41](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-41) | – | 37 | (provisional) | draft pf4a:7.2.1.6:fig-41 p.35; zone offset +2 (observed zone 7.2.1.6:text) |
| [Fig. 42](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#fig-42) | – | 47 | (provisional) | draft pf4a:7.2.1.6:fig-42 p.45; zone offset +2 (observed zone 7.2.1.6:text) |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#table-1) | – | 4 | (provisional) | draft pf4a:7.2.1.6:table-1 p.2; zone offset +2 (observed zone 7.2.1.6:text) |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#table-2) | – | 7 | (provisional) | draft pf4a:7.2.1.6:table-2 p.5; zone offset +2 (observed zone 7.2.1.6:text) |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#table-3) | – | 11 | (provisional) | draft pf4a:7.2.1.6:table-3 p.9; zone offset +2 (observed zone 7.2.1.6:text) |
| [Table 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#table-4) | – | 20 | (provisional) | draft pf4a:7.2.1.6:table-4 p.18; zone offset +2 (observed zone 7.2.1.6:text) |
| [Table 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/#table-5) | – | 31 | (observed) | draft pf4a:7.2.1.6:table-5 p.29; errata err4f4.textxt:18, err4f4.textxt:19, err4f4.textxt:20 |

## Exercises

- **Count**: unknown
- **Ranges**: 1-124

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/exercises/).

## Concepts

- **Defines**: [Abelian sandpile on a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/abelian-sandpile/), [Algorithm 7.2.1.6B (Binary trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6b/), [Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6f/), [Algorithm 7.2.1.6H (Learning a monotone Boolean function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6h/), [Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6k/), [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6l/), [Algorithm 7.2.1.6M (Pruning and grafting, answer 25)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6m/), [Algorithm 7.2.1.6N (Near-perfect nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6n/), [Algorithm 7.2.1.6O (Oriented forests)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6o/), [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6p/), [Algorithm 7.2.1.6Q (Prepostorder successor in a triply linked forest)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6q/), [Algorithm 7.2.1.6R (Growing a random binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6r/), [Algorithm 7.2.1.6S (All spanning trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6s/), [Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6t/), [Algorithm 7.2.1.6U (Unrank a string of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6u/), [Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6w/), [Algorithm 7.2.1.6X (Christmas tree row ends, answer 77)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6x/), [Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6z/), [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ballot-number/), [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/catalan-number/), [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/christmas-tree-pattern/), [Decorated binary trees (Remy's construction)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/decorated-binary-tree/), [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/forest-binary-tree-correspondence/), [Kreweras lattice of forests (noncrossing partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/kreweras-lattice/), [Matrix tree theorem and graph aspects (Laplacian eigenvalues)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/matrix-tree-theorem/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotone-boolean-function/), [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nested-parentheses/), [Oriented forests and trees (unordered rooted)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/oriented-forest/), [Prepostorder and postpreorder traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prepostorder/), [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-binary-tree/), [Raney's cycle lemma](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/raney-cycle-lemma/), [Schroder trees and Schroder numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/schroder-tree/), [Series-parallel graphs and their decomposition trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/series-parallel-graph/), [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/spanning-tree/), [Sperner's theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sperners-theorem/), [Stanley lattice of forests](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stanley-lattice/), [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tamari-lattice/), [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-6s/), [Rotation of binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tree-rotation/), [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/worm-walk/)
- **Uses**: [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | exercise 7.2.1.6-36 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) | exercise 7.2.1.6-124 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) | section 7.2.1.6 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.6O |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.6P |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.6-26 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.6-90 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.6 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | table 7.2.1.6-3 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.6P |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.2.1.6-104 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.6 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.6 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | algorithm 7.2.1.6W |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | algorithm 7.2.1.6W |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | algorithm 7.2.1.6L |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.6-106 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.6-29 |
| pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4.1.2/) | section 7.2.1.6 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f4.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-42) 4f4.76 line 1 of answer 9 (10.09.29) | bug | 2010-09-29 | v4f4:7.2.1.6:ans-9 | math | Answer 9: 'an ancestor' becomes 'a (proper) ancestor' of node k, with the condition j<k and s_j+j>=k added. | (observed) |
| [`err4f4.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-43) 4f4.78 in answer 19 (10.03.20) | bug | 2010-03-20 | v4f4:7.2.1.6:ans-19 | math | Answer 19: preorder becomes postorder, and the loop range runs downward from x-1 to 1 instead of upward from x+1 to n. | (observed) |
| [`err4f4.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-44) 4f4.78 line $-6$ (09.09.22) | bug | 2009-09-22 | v4f4:p78:l-6 | math | Answer text: a step now makes j and its right siblings (not all siblings) into the stated structure (draft page 47). | (observed) |
| [`err4f4.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-45) 4f4.79 line 4 (10.03.20) | bug | 2010-03-20 | v4f4:p79:l4 | wording | Deletes the sentence calling F^{RTR} the dual of F with a pointer to exercise 26(f); only the next sentence stays (draft page 48). | (observed) |
| [`err4f4.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-46) 4f4.80 line 5 (07.01.01) | amendment | 2007-01-01 | v4f4:p80:l5 | bibliography | Extends a journal citation with the later volume 49 (2006), pages 351-357 (draft page 49 cites 488-497). | (observed) |
| [`err4f4.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-47) 4f4.80 line 1 of answer 25 (10.06.10) | bug | 2010-06-10 | v4f4:7.2.1.6:ans-25 | cross-ref | Answer 25 says Algorithms N and L, not N and R (draft page 49). | (observed) |
| [`err4f4.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-48) 4f4.84 line 1 of answer 33{(c)} (10.03.26) | bug | 2010-03-26 | v4f4:7.2.1.6:ans-33 | math | Answer 33(c): corrects a formula in the first line, inserting the argument F of a function. | (observed) |
| [`err4f4.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-49) 4f4.86 line 4 (10.03.21) | bug | 2010-03-21 | v4f4:p86:l4 | cross-ref | Changes a reference from answer 26 to answer 36. | (observed) |
| [`err4f4.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-50) 4f4.87 line 2 of answer 40 (06.10.18) | amendment | 2006-10-18 | v4f4:7.2.1.6:ans-40 | cross-ref | Answer 40: the forward reference 7.1-(00) becomes the resolved 7.1.3-(36) (draft page 56). | (observed) |
| [`err4f4.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-51) 4f4.88 new sentence for the end of answer 45 (07.04.26) | amendment | 2007-04-26 | v4f4:7.2.1.6:ans-45 | new-text | Appends a pointer from answer 45 to the addendum on page 105 (Skarbek's improvement, entry 66). | (observed) |
| [`err4f4.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-52) 4f4.90 near the top (10.10.23) | bug | 2010-10-23 | v4f4:7.2.1.6:ans-53 | answer | Answer 53 (continued at the top of p.90): three phrases about the random walk to a leaf are sharpened, path length becoming the level of a leaf and 'a leaf' becoming the leftmost leaf. | (observed) |
| [`err4f4.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-53) 4f4.92 line 10 (10.07.18) | improvement | 2010-07-18 | v4f4:7.2.1.6:alg-I | algorithm | Rewrites the termination test of an answer's step so it reads: stop if k=0, branch on whether a_k is a close or open parenthesis. | (observed) |
| [`err4f4.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-54) 4f4.98 line 3 {(not line 2)} of step F4 in answer 99 (10.03.26) | bug | 2010-03-26 | v4f4:7.2.1.6:alg-F | algorithm | Answer 99, step F4: the assignment to v_q uses k, dropping the xor with 1; the line is 3, not 2. | (observed) |
| [`err4f4.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-55) 4f4.100 line $-2$ of answer 103 (10.07.18) | amendment | 2010-07-18 | v4f4:7.2.1.6:ans-103 | cross-ref | Answer 103: the unresolved forward reference 7--00 becomes 7--137. | (observed) |
| [`err4f4.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-56) 4f4.100 line $-2$ (07.04.03) | amendment | 2007-04-03 | v4f4:7.2.1.6:ans-103 | notation | Replaces the name Kronecker product by direct product, in line with the new notation (draft page 69). | (observed) |
| [`err4f4.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-57) 4f4.101 in answer 105{(e)} (07.04.05) | amendment | 2007-04-05 | v4f4:7.2.1.6:ans-105 | notation | Answer 105(e): renames symbols (d' to d, twice; e_ij to a_ij). | (observed) |
| [`err4f4.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-58) 4f4.101 new paragraphs for answer 105 (07.04.05) | amendment | 2007-04-05 | v4f4:7.2.1.6:ans-105 | answer | Adds new paragraphs for parts (h) and (i) of answer 105: eigenvalue ('aspect') sets for the odd and lexicographic products of regular graphs. | (observed) |
| [`err4f4.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-59) 4f4.102 notational changes in answer 108 (07.03.27) | amendment | 2007-03-27 | v4f4:7.2.1.6:ans-108 | notation | Answer 108: changes five graph symbols (T_n, T_3, Q_n, O_n) to arrowed oriented-graph symbols. | (observed) |
| [`err4f4.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-60) 4f4.103 more notational changes (07.03.27) | amendment | 2007-03-27 | v4f4:7.2.1.6:ans-108 | notation | Answer 108 (continued on p.103, line 4): the directed torus O_m x O_n is rewritten as the Cartesian product of oriented cycles, as in err4f4.textxt:59. | (observed) |
| [`err4f4.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-61) 4f4.104 line 3 of answer 119 (06.08.26) | bug | 2006-08-26 | v4f4:7.2.1.6:ans-119 | cross-ref | Answer 119: reference 7.2.1.1-5 becomes 7.2.1.1-(5), an equation number (draft page 73). | (observed) |
| [`err4f4.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-62) 4f4.104 in answer 122 (10.01.09) | bug | 2010-01-09 | v4f4:7.2.1.6:ans-122 | math | Answer 122: three numbers on lines 7, 11 and 16 are corrected (draft page 73). | (observed) |
| [`err4f4.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-63) 4f4.105 line $-4$ of answer 122 (10.01.09) | bug | 2010-01-09 | v4f4:7.2.1.6:ans-122 | math | Answer 122: the three counts (a)-(c) near the end are corrected (draft page 74). | (observed) |
| [`err4f4.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-64) 4f4.105 line 4 of answer 123 (10.01.09) | bug | 2010-01-09 | v4f4:7.2.1.6:ans-123 | math | Answer 123: three counts on line 4 are corrected (draft page 74). | (observed) |
| [`err4f4.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-65) 4f4.105 line 4 of answer 123 (06.08.26) | bug | 2006-08-26 | v4f4:7.2.1.6:ans-123 | cross-ref | Answer 123 refers to exercise 122(a) rather than 120(a) (draft page 74). | (observed) |
| [`err4f4.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-66) 4f4.105 new copy for bottom of page (07.04.26) | amendment | 2007-04-26 | v4f4:7.2.1.6:ans-45 | new-text | Adds Skarbek's improved Algorithm B* (generates binary trees in reverse order with an auxiliary table) with its mem count and citation to Fundamenta Informaticae 75 (2007). | (observed) |
| [`err4f4.textxt:9`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-9) 4f4.5 line 4 (10.07.09) | improvement | 2010-07-09 | v4f4:7.2.1.6:alg-P | algorithm | Adds a parenthetical note that a_0 serves as a sentinel in step P4 (draft page 2 sets a_0 in step P1). | (observed) |
| [`err4f4.textxt:10`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-10) 4f4.6 line 4 (10.09.29) | improvement | 2010-09-29 | v4f4:p6:l4 | wording | Changes 'a descendant' to 'a proper descendant' (draft page 3 has the unqualified wording). | (observed) |
| [`err4f4.textxt:11`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-11) 4f4.12 line 8 (06.08.26) | bug | 2006-08-26 | v4f4:p12:l8 | bibliography | Corrects the end page of Catalan's 1838 Journal de math. article (draft page 9 gives 508-515). | (observed) |
| [`err4f4.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-12) 4f4.15 {(and throughout this section!)} (08.04.04) | bug | 2008-04-04 | v4f4:7.2.1.6:fig-36 | figure | Renumbers figures throughout 7.2.1.6: Fig. 36 becomes Fig. 57, every figure number rising by 21 (the draft's figures are 36-42). | (observed) |
| [`err4f4.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-13) 4f4.19 line $-9$ (06.10.18) | amendment | 2006-10-18 | v4f4:p19:l-9 | cross-ref | Refines a reference to Section 7.1 into Section 7.1.3 (draft page 16, chains of subsets). | (observed) |
| [`err4f4.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-14) 4f4.21 line $-2$ (06.07.25) | bug | 2006-07-25 | v4f4:p21:l-2 | cross-ref | Corrects a table reference from Table 8 to Table 4 (draft page 18 has the Table 8 reference). | (observed) |
| [`err4f4.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-15) 4f4.25 line 8 (07.12.08) | bug | 2007-12-08 | v4f4:p25:l8 | bibliography | Corrects the year of Smith's master's thesis from 1999 to 1997 (draft page 22 gives 1999). | (observed) |
| [`err4f4.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-16) 4f4.25 line $-9$ (09.09.21) | improvement | 2009-09-21 | v4f4:p25:l-9 | notation | Writes a one-edge set as {q} instead of the bare q in the spanning-tree discussion (draft page 22 has the bare q). | (observed) |
| [`err4f4.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-17) 4f4.28 replacement for {\eq(54)} (09.09.09) | bug | 2009-09-09 | v4f4:7.2.1.6:eq-54 | figure | Replaces displayed equation (54), which defines four labelled graphs by picture, with corrected pictures (draft page 26). | (observed) |
| [`err4f4.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-18) 4f4.31 notational changes in Table 5 (07.02.02) | amendment | 2007-02-02 | v4f4:7.2.1.6:table-5 | notation | Table 5 row labels switch from the times sign to the Cartesian-product symbol (P_4 x P_4 and so on), in line with the new graph notation of the preface note. | (observed) |
| [`err4f4.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-19) 4f4.31 in the column for Algorithm S in Table 5 (10.07.09) | bug | 2010-07-09 | v4f4:7.2.1.6:table-5 | table | Corrects one cell of Table 5's Algorithm S column (draft page 28 shows the old value on the 4-cube row). | (observed) |
| [`err4f4.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-20) 4f4.31 in the column for Algorithm S$'$ in Table 5 (10.07.09) | bug | 2010-07-09 | v4f4:7.2.1.6:table-5 | table | Corrects the unit prefix on one time in the S' column of Table 5 (draft page 28 prints 49.09 K). | (observed) |
| [`err4f4.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-21) 4f4.32 line 16 (06.04.24) | bug | 2006-04-24 | v4f4:p32:l16 | bibliography | Corrects the end page of Sekanina's 1960 Brno citation (draft page 29 gives 137-142). | (observed) |
| [`err4f4.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-22) 4f4.32 lines 19--21 (09.02.02) | bug | 2009-02-02 | v4f4:7.2.1.6:thm-S | typo | States that the text of Theorem S should be set in slanted type. | (observed) |
| [`err4f4.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-23) 4f4.32 {(not an error)} (08.06.12) | amendment | 2008-06-12 | v4f4:p32 | index | Knuth's note, flagged 'not an error', that the index entry for a resisted pun on this page (the prepostorder discussion; the draft index already has it) means 'preposterous'; no text change. | (observed) |
| [`err4f4.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-24) 4f4.35 line 5 of exercise 26 (10.07.18) | bug | 2010-07-18 | v4f4:7.2.1.6:ex-26 | cross-ref | Exercise 26: a reference to equations (9) and (10) becomes (10) and (11). | (observed) |
| [`err4f4.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-25) 4f4.45 notational changes in exercises 105 and 106 (07.02.02) | amendment | 2007-02-02 | v4f4:7.2.1.6:ex-105 | notation | Exercises 105-106 change the graph-product symbols to the new Cartesian, direct and strong product notation; the answers to 105-108 change correspondingly. | (observed) |
| [`err4f4.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-26) 4f4.45 new parts to exercise 105 (07.04.05) | amendment | 2007-04-05 | v4f4:7.2.1.6:ex-105 | new-exercise | Adds parts (h) and (i) to exercise 105 (odd and lexicographic products of regular graphs) and raises its rating from HM37 to HM38. | (observed) |
| [`err4f4.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f4-textxt-27) 4f4.46 the rating of exercise 121 (06.05.29) | amendment | 2006-05-29 | v4f4:7.2.1.6:ex-121 | exercise | Changes the rating of exercise 121 from M32 to M34 (draft rating M32). | (observed) |

← [§7 Chapter 7 note (page 1)](@works/v4f4/7/) · [v4f4 contents](@works/v4f4/#contents) · [§7.2.1.7 History and further references](@works/v4f4/7.2.1.7/) →
