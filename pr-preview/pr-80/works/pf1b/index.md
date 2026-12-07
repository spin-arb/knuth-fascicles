# Pre-fascicle 1b: Binary decision diagrams

> Pre-fascicle 1b of The Art of Computer Programming (pf1b): Binary decision diagrams. 1 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf1b/

- **Identifier**: `pf1b`
- **Kind**: Pre-fascicle
- **Section span**: 7.1.4
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf1b/7.1.4/) | [Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf1b/7.1.4/) | 0-56 | 13 | 13 | 264 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v4a/) | unit records' `incorporated_into` (e.g. `v4a:7.1.4` (no unit record yet); same section number recorded in [pf1b §7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/pf1b/7.1.4/), [v4f1 §7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v4f1/7.1.4/)) | (provisional) |
| draft of material printed in | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/works/v4f1/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/lineage/v4f1/): 63 of 70 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4b/)
- [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4c/)
- [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4j/)
- [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4r/)
- [Algorithm S (Breadth-first synthesis of BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4s/)
- [Algorithm U (Unique table lookup)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/algorithm-7-1-4u/)
- [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-base/)
- [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-functional-composition/)
- [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-level-swap/)
- [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-melding/)
- [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-profile/)
- [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-semiring-evaluation/)
- [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-synthesis-recursion/)
- [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bdd-ternary-operations/)
- [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/binary-decision-diagram/)
- [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/bitwise-boolean-operations/)
- [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/boolean-programming-problem/)
- [Boolean quantifiers and the Boolean difference on BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/boolean-quantification/)
- [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/corollary-7-1-4s/)
- [Corollary Y (BDD base of all product bits)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/corollary-7-1-4y/)
- [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/exact-cover-problem/)
- [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/family-algebra/)
- [Hidden weighted bit function h_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/hidden-weighted-bit-function/)
- [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/master-profile-chart/)
- [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/memo-cache/)
- [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/monotone-function-function/)
- [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/multiplexer-function/)
- [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/prime-implicant/)
- [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/quasi-bdd/)
- [Read-once function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/read-once-function/)
- [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/reliability-polynomial/)
- [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/sheep-and-goats-operation/)
- [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/sideways-addition/)
- [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/sweet-boolean-function/)
- [Theorem A (Amano-Maruoka upper bound for the middle bit)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4a/)
- [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4b/)
- [Theorem J- (jump-down can square a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4j-minus/)
- [Theorem J+ (jump-up at most doubles a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4j-plus/)
- [Theorem K (permutation-matrix function needs large BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4k/)
- [Theorem M (BDD size of a linear network of modules)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4m/)
- [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4s/)
- [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4u/)
- [Theorem W (optimal orderings of read-once functions keep subformulas contiguous)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4w/)
- [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4x/)
- [Theorem Y (any product bit with one constant operand has small BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/theorem-7-1-4y/)
- [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/truth-table-bead/)
- [Unique table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/unique-table/)
- [Zead](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/zead/)
- [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/concepts/zero-suppressed-decision-diagram/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/sources/#src-fasc1b-ps-gz) | text | [Pre-Fascicle 1b: a draft of Section 7.1.4, Binary decision diagrams (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc1b.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.1.4 with 23 run-in subsections, 6 algorithms in the text and 7 in answers, 13 theorems/corollaries, Figs. 21-29, Tables 1-2, 264 exercises in a sidecar; 45 concept records with 198 located content statements, relations and provisional MSC2020/ACM CCS/OEIS/Wikidata facets)
- **Errata resolved**: unknown (errata are keyed to the printed v4f1; research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv maps 32 of 35 testable err4f1 locators in this draft's zones exactly onto it, the other 3 one page later where the item continues over a page break; exercise 265 has no draft counterpart)
- **State**: provisional record set (fascicle-inventory--pf1b-bdd)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-80/coverage/).
