# §7.2.1.6 Generating all trees · pf4a

> Section 7.2.1.6, Generating all trees, in Pre-fascicle 4a (pf4a) of The Art of Computer Programming: 20 algorithms, 1 theorem, 7 figures, 5 tables, 124 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 4a (draft), §7.2.1.6, pp. 0-31. Inventory record pf4a:7.2.1.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/

- **Record**: `pf4a:7.2.1.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf4a/7.2.1.6.toml))
- **Pages**: pp. 0–31 (draft pagination)
- **Exercises**: pp. 31–45 (draft pagination)
- **Answers**: pp. 46–75 (draft pagination)
- **Edition**: pf4a pre-fascicle 4a, zeroth printing (revision 15), 28 October 2005 (title verso; copyright 2004)
- **Parent**: `pf4a:7.2.1` (no unit record yet); same section number recorded in [pf2a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1/), [v4a §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1/), [v4f2 §7.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/) — provisional; immediate next stage (inventory/README.md, Lineage); basis: v4f4:7.2.1.6 names this draft as draft_predecessor and v4a:7.2.1.6 names v4f4:7.2.1.6 as fascicle_predecessor; earlier basis: title page 'A draft of Section 7.2.1.6: Generating all trees' and section-number match; was v4a:7.2.1.6 before 2026-12-08 (research/ontology/unit-lineage)
- **Standing**: (observed)
- **Evidence**: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz); rendering and extraction method: [`research/inventory/pf4a-trees/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/LOG.md)

Located from the freely available pre-fascicle 4a on Knuth's site; every page is this draft's own pagination (printed page = PDF page - 6 for pages 0-81), not Volume 4A's. The section opens on p.0 after the chapter's running head. Answer 101 (rated 46) has no printed answer. Algorithms G, A and I in the answers are located but not condensed into concept records.

Same section number in other works: v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.6/), v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f4/7.2.1.6/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 0 | 7.2.1.6. Generating all trees  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.0 |
| 6 | ‡ Gray codes for trees  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.6 |
| 10 | The number of trees  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.10 |
| 12 | Random trees  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.12 |
| 17 | ‡ Chains of subsets  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.17 |
| 21 | Oriented trees and forests  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.21 |
| 22 | Spanning trees  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.22 |
| 25 | ‡ Series-parallel graphs  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.25 |
| 27 | ‡ Refinements of Algorithm S  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.27 |
| 29 | A general quasi-Gray code  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) run-in heading p.29 |
| 31 | Exercises  | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) exercises begin p.31 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-P) | Nested parentheses in lexicographic order | 3 | P1–P5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.3 |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-B) | Binary trees | 4 | B1–B5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.4 |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-N) | Near-perfect nested parentheses | 6 | N1–N5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.6 |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-L) | Linked binary trees by rotations | 8 | L1–L5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.8 |
| [Algorithm U](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-U) | Unrank a string of nested parentheses | 12 | U1–U4 (4 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.12 |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-W) | Uniformly random strings of nested parentheses | 13 | W1–W4 (4 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.13 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-R) | Growing a random binary tree | 17 | R1–R3 (3 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.17 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-H) | Learning a monotone Boolean function | 20 | H1–H4 (4 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.20 |
| [Algorithm O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-O) | Oriented forests | 22 | O1–O5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.22 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-S) | All spanning trees | 24–25 | S1–S9 (9 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.24-25 |
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-Q) | Prepostorder successor in a triply linked forest | 30–31 | Q1–Q7 (7 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.30-31 |
| [Algorithm Z](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-Z) | – (in the answers; untitled, stated in the answer; index codes z1...zn of nested parentheses (exercise 2, after S. Zaks)) | 46 | Z1–Z5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.46 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-T) | – (in the answers; untitled, stated in the answer; preorder degree sequences of ternary trees (exercise 20(b))) | 49 | T1–T5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.49 |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-G) | – (in the answers; untitled, stated in the answer; trees with a given degree distribution (exercise 21, Zaks and Richards)) | 49 | G1–G6 (6 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.49 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-K) | – (in the answers; untitled, stated in the answer; binary trees in colex order of run lengths (exercise 22, J. Korsh)) | 49–50 | K1–K6 (6 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.49-50 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-M) | – (in the answers; untitled, stated in the answer; prune-and-graft Gray code for binary trees (exercise 25)) | 50 | M1–M5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.50 |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-A) | – (in the answers; untitled, stated in the answer; balanced string to nested string (exercise 60(b))) | 61–62 | A1–A4 (4 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.61-62 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-I) | – (in the answers; untitled, stated in the answer; inverse map for balanced strings of given defect (exercise 60(c))) | 62 | I1–I6 (6 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.62 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-X) | – (in the answers; untitled, stated in the answer; rightmost elements of Christmas tree rows (exercise 77)) | 65 | X1–X5 (5 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.65 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#alg-F) | – (in the answers; untitled, stated in the answer; revolving-door spanning or near trees of series-parallel graphs (exercise 99)) | 68–69 | F1–F6 (6 steps) | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.68-69 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#thm-S) | cube of a connected graph is Hamiltonian; Sekanina | 30 | (observed) | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4a-ps-gz) p.30 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 36](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-36) | – (in the main) | 13 | – | – |
| [Fig. 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-37) | – (in the main) | 14 | – | – |
| [Fig. 38](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-38) | – (in the main) | 15 | – | – |
| [Fig. 39](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-39) | – (in the exercises) | 33 | – | – |
| [Fig. 40](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-40) | – (in the exercises) | 34 | – | – |
| [Fig. 41](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-41) | – (in the exercises) | 35 | – | – |
| [Fig. 42](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#fig-42) | – (in the exercises) | 45 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#table-1) | – | 2 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#table-2) | – | 5 | – | – |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#table-3) | – | 9 | – | – |
| [Table 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#table-4) | – | 18 | – | – |
| [Table 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/#table-5) | – | 29 | – | – |

## Exercises

- **Count**: 124
- **Ranges**: 1-124
- **Recommended (Knuth's ▸ marks)**: 33
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-17) [M46], [37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-37) [M40], [76](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-76) [HM46], [89](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-89) [M46], [100](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-100) [40], [101](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-101) [46], [102](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-102) [46], [108](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-108) [HM40], [109](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-109) [M46], [124](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-124) [40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/).

## Concepts

- **Defines**: [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nested-parentheses/), [Catalan numbers C_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/catalan-number/), [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ballot-number/), [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/forest-binary-tree-correspondence/), [Worm walk (depth sequence) of a forest](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/worm-walk/), [Rotation of binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tree-rotation/), [Tamari lattice of forests (and the associahedron)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tamari-lattice/), [Kreweras lattice of forests (noncrossing partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/kreweras-lattice/), [Stanley lattice of forests](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stanley-lattice/), [Uniformly random binary trees and forests: shape](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-binary-tree/), [Decorated binary trees (Remy's construction)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/decorated-binary-tree/), [Raney's cycle lemma](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/raney-cycle-lemma/), [Christmas tree pattern](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/christmas-tree-pattern/), [Sperner's theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sperners-theorem/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotone-boolean-function/), [Oriented forests and trees (unordered rooted)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/oriented-forest/), [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/spanning-tree/), [Series-parallel graphs and their decomposition trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/series-parallel-graph/), [Matrix tree theorem and graph aspects (Laplacian eigenvalues)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/matrix-tree-theorem/), [Abelian sandpile on a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/abelian-sandpile/), [Prepostorder and postpreorder traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prepostorder/), [Schroder trees and Schroder numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/schroder-tree/), [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-6s/), [Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6p/), [Algorithm 7.2.1.6B (Binary trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6b/), [Algorithm 7.2.1.6N (Near-perfect nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6n/), [Algorithm 7.2.1.6L (Linked binary trees by rotations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6l/), [Algorithm 7.2.1.6U (Unrank a string of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6u/), [Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6w/), [Algorithm 7.2.1.6R (Growing a random binary tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6r/), [Algorithm 7.2.1.6H (Learning a monotone Boolean function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6h/), [Algorithm 7.2.1.6O (Oriented forests)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6o/), [Algorithm 7.2.1.6S (All spanning trees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6s/), [Algorithm 7.2.1.6Q (Prepostorder successor in a triply linked forest)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6q/), [Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6z/), [Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6t/), [Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6k/), [Algorithm 7.2.1.6M (Pruning and grafting, answer 25)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6m/), [Algorithm 7.2.1.6X (Christmas tree row ends, answer 77)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6x/), [Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-6f/)
- **Uses**: [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/), [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/near-perfect-combination-scheme/), [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/plain-changes/), [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gray-binary-code/), [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-growth-string/), [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-addition/), [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dancing-links/), [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/revolving-door-gray-code/), [Focus pointers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/focus-pointers/), [Loopless generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/loopless-generation/), [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hamiltonian-cycle-problem/), [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 2.4C | v1 [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.4/#alg-C) in §2.4 |
| algorithm 6.2.2T | v3 [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.2.2/#alg-T) in §6.2.2 |
| algorithm 7.2.1.1H | pf2a [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/#alg-H) in §7.2.1.1, v4a [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/#alg-H) in §7.2.1.1, v4f2 [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/#alg-H) in §7.2.1.1 |
| algorithm 7.2.1.3L | pf3a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/#alg-L) in §7.2.1.3, v4a [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/#alg-L) in §7.2.1.3, v4f3 [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-L) in §7.2.1.3 |
| eq. 1.2.6-(16) | not inventoried |
| eq. 2.3.4.4-(14) | not inventoried |
| eq. 5.1.3-(12) | not inventoried |
| exercise 2.2.1-4 | not inventoried |
| exercise 2.3.2-20 | not inventoried |
| exercise 2.3.2-5 | not inventoried |
| exercise 2.3.4.2-19 | not inventoried |
| exercise 2.3.4.4-11 | not inventoried |
| exercise 2.3.4.4-32 | not inventoried |
| exercise 2.3.4.4-33 | not inventoried |
| exercise 2.3.4.5-6 | not inventoried |
| exercise 5.1.1-7 | not inventoried |
| exercise 6.4-31 | not inventoried |
| exercise 7.2.1.1-17 | pf2a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4a [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.1/exercises/#ex-17) in §7.2.1.1, v4f2 [Exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.1/exercises/#ex-17) in §7.2.1.1 |
| exercise 7.2.1.4-47 | pf3b [Exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-47) in §7.2.1.4, v4a [Exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/exercises/#ex-47) in §7.2.1.4, v4f3 [Exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/exercises/#ex-47) in §7.2.1.4 |
| exercise 7.2.1.4-55 | pf3b [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4a [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/exercises/#ex-55) in §7.2.1.4, v4f3 [Exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/exercises/#ex-55) in §7.2.1.4 |
| exercise 7.2.1.5-12 | pf3b [Exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/exercises/#ex-12) in §7.2.1.5, v4a [Exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/exercises/#ex-12) in §7.2.1.5, v4f3 [Exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/exercises/#ex-12) in §7.2.1.5 |
| section 2.3 | v1 [§2.3 Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3/) |
| section 2.3.2 | v1 [§2.3.2 Binary Tree Representation of Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.2/) |
| section 2.3.4.2 | v1 [§2.3.4.2 Oriented trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.4.2/) |
| section 2.3.4.4 | v1 [§2.3.4.4 Enumeration of trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.4.4/) |
| section 6.2.1 | v3 [§6.2.1 Searching an Ordered Table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.2.1/) |
| section 6.2.3 | v3 [§6.2.3 Balanced Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/6.2.3/) |
| section 7.1 | not inventoried |
| section 7.2.1.3 | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/), v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/), v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/) |
| section 7.2.2.1 | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.1/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/) |
| theorem 2.3.1A | v1 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.1/#thm-A) in §2.3.1 |
| theorem 2.3.4.1A | v1 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/2.3.4.1/#thm-A) in §2.3.4.1 |
| theorem 5.1.4A | v3 [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.1.4/#thm-A) in §5.1.4 |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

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

Errata to the printed [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) whose locators fall in this section, as matched against this draft by an inventory investigation (13 of 22 exact). These are heads only (locator and date); the corrections themselves are in Knuth's errata file. Investigation evidence: [`research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/draft-errata-align-4f0-4a/data/errata-align-4a.tsv).

| Erratum | Printed head | Locator | In this draft | Page offset | Verdict |
|---|---|---|---|---|---|
| `err4a.textxt:40` | 4a.453 line 6 above Figure 57 (25.08.05) | figure 57 | – | 440 | renumbered (draft fig-36 on the mapped page) |
| `err4a.textxt:41` | 4a.462 new paragraph before the Spanning trees subsection (22.11.01) | page | – | 440 | page-only |
| `err4a.textxt:42` | 4a.464 line 2 of Algorithm S becomes two lines (22.12.15) | algorithm S | – | 440 | exact |
| `err4a.textxt:43` | 4a.466 line 7 (25.08.05) | page | – | 440 | exact (page reading) |
| `err4a.textxt:44` | 4a.484 replacement for last two lines of exercise 122 (24.01.08) | exercise 122 | [Exercise 122](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-122) | 440 | exact |
| `all4a-pre.ps.gz:200` | Page 443 lines 3 and 4 after (5) (20 Apr 2019) | equation 5 | – | 440 | exact |
| `all4a-pre.ps.gz:201` | Page 448 in the introduction to Algorithm L (09 Dec 2015) | algorithm L | – | 440 | exact |
| `all4a-pre.ps.gz:202` | Page 449 the rightmost column of Table 3 (23 Apr 2019) | table 3 | – | 440 | exact |
| `all4a-pre.ps.gz:203` | Page 456 lines -3 and -2 (29 Nov 2013) | page | – | 440 | page-only |
| `all4a-pre.ps.gz:204` | Page 457 line 9 (29 Nov 2013) | equation 33 | – | 440 | off-by-1 |
| `all4a-pre.ps.gz:205` | Page 461 new paragraph before `Oriented trees and forests' (20 Dec 2019) | page | – | 440 | page-only |
| `all4a-pre.ps.gz:206` | Page 462 line 16 (02 Feb 2012) | page | – | 440 | page-only |
| `all4a-pre.ps.gz:207` | Page 464 line 2 (29 Dec 2017) | algorithm S | – | 440 | exact |
| `all4a-pre.ps.gz:208` | Page 472 line 8 of exercise 20 (12 Aug 2020) | exercise 20 | [Exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-20) | 440 | exact |
| `all4a-pre.ps.gz:209` | Page 472 line 4 of exercise 21 (23 Apr 2019) | exercise 21 | [Exercise 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-21) | 440 | exact |
| `all4a-pre.ps.gz:210` | Page 474 caption to Fig. 61 (23 Apr 2019) | figure 61 | – | 440 | renumbered (draft fig-40 on the mapped page) |
| `all4a-pre.ps.gz:211` | Page 475 caption to Fig. 62 (23 Apr 2019) | figure 62 | – | 440 | renumbered (draft fig-41 on the mapped page) |
| `all4a-pre.ps.gz:212` | Page 475 replacement for exercise 30 (13 Aug 2020) | exercise 30 | [Exercise 30](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-30) | 440 | exact |
| `all4a-pre.ps.gz:213` | Page 475 line 1 of exercise 31 (29 Jun 2011) | exercise 31 | [Exercise 31](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-31) | 440 | exact |
| `all4a-pre.ps.gz:214` | Page 479 in exercise 71 (09 Dec 2015) | exercise 71 | [Exercise 71](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-71) | 440 | exact |
| `all4a-pre.ps.gz:215` | Page 480 new rating for exercise 85 (09 Dec 2015) | rating 85 | – | 440 | exact |
| `all4a-pre.ps.gz:216` | Page 482 new copy after line 5 of exercise 104 (15 Jan 2019) | exercise 104 | [Exercise 104](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/exercises/#ex-104) | 440 | exact |

[pf4a contents](@works/pf4a/#contents)
