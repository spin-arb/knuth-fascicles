# Volume 4, Fascicle 1: Bitwise Tricks & Techniques; Binary Decision Diagrams

> Volume 4, Fascicle 1 of The Art of Computer Programming (v4f1): Bitwise Tricks & Techniques; Binary Decision Diagrams. 4 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/

- **Identifier**: `v4f1`
- **Kind**: Fascicle
- **Section span**: 7.1.3–7.1.4
- **Title source**: [`inventory/units/v4f1/_work.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f1/_work.toml)
- **Edition read**: printed fascicle (2009) located only through err4f1.textxt page keys and the pf1a/pf1b drafts (22 December 2008); the printed text itself is not freely available and was not read
- **Body pages**: 1-148 (provisional zones; research/inventory/v4f1-printed-units/data/page-zones.tsv)
- **Answer pages**: 149-243 (provisional)
- **Index pages**: 244- (errata list says 'and following'; end unknown)
- **Incorporated into**: v4a — provisional; Fascicle 1 became Sections 7.1.3-7.1.4 of Volume 4A (2011); err4f1's own note and section-number match

Page zones from 70 err4f1 heads naming an exercise, answer, step, figure or equation: 63 fall on exactly the draft page plus a constant zone offset, 5 one page later (4 items continuing over a draft page break, answer 58 a +1 layout drift), 2 are exercises the errata add. Item-level records restate the drafts with provenance; nothing of the printed text itself was read.

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/index/) | [Index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/index/) | 244- | – | – | 0 | (provisional) |
| [§preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/preface/) | [Preface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/preface/) | unknown | – | – | 0 | (provisional) |
| [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) | [Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) | 1-51 | 11 | 10 | 217 | (provisional) |
| [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/) | [Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.4/) | 70-126 | 13 | 13 | 264 | (provisional) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | unit records' `incorporated_into` (e.g. v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/)) | (provisional) |
| incorporates (from draft) | [pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) records `incorporated_into = v4f1:7.1.3` | (provisional) |
| incorporates (from draft) | [pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) records `incorporated_into = v4f1:7.1.4` | (provisional) |
| incorporated into | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | coverage surface: “Volume 4A: combinatorial algorithms part 1 (incorporates fascicles 0-4)” ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)) | (provisional) |
| draft material in | [pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f1/): 63 of 70 printed errata locators found exactly in the drafts | (provisional) |
| draft material in | [pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f1/): 63 of 70 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3b/)
- [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3r/)
- [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3t/)
- [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3v/)
- [Algorithm B (Solutions of maximum weight)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4b/)
- [Algorithm C (Count solutions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4c/)
- [Algorithm J (Sifting a variable)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4j/)
- [Algorithm R (Reduction to a BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4r/)
- [Algorithm S (Breadth-first synthesis of BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4s/)
- [Algorithm U (Unique table lookup)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-4u/)
- [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/basic-ram/)
- [BDD base (shared BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-base/)
- [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-functional-composition/)
- [Swapping adjacent levels of a BDD base (Rudell's swap in place)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-level-swap/)
- [Melding of BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-melding/)
- [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-profile/)
- [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-semiring-evaluation/)
- [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-synthesis-recursion/)
- [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bdd-ternary-operations/)
- [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-decision-diagram/)
- [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-logarithm-function/)
- [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-extraction-by-delta-shifts/)
- [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-mapping-by-cyclic-delta-shifts/)
- [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-permutation-by-delta-swaps/)
- [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-reversal/)
- [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bitwise-boolean-operations/)
- [Linear Boolean programming problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-programming-problem/)
- [Boolean quantifiers and the Boolean difference on BDDs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-quantification/)
- [Branchless computation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/branchless-computation/)
- [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-chain/)
- [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-computing/)
- [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bytewise-comparison/)
- [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cellular-automaton-3x3/)
- [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3i/)
- [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3l/)
- [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3m/)
- [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3w/)
- [Corollary S (graph connectedness functions are sweet)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-4s/)
- [Corollary Y (BDD base of all product bits)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-4y/)
- [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cyclic-redundancy-check/)
- [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/)
- [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/delta-swap/)
- [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/edge-parity-filling/)
- [Big-endian and little-endian conventions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/endianness/)
- [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/exact-cover-problem/)
- [Family algebra (join, meet, delta of set families)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/family-algebra/)
- [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fredman-willard-msb/)
- [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gospers-hack/)
- [Guo-Hall thinning automaton](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/guo-hall-thinning/)
- [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/heap/)
- [Hidden weighted bit function h_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hidden-weighted-bit-function/)
- [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3a/)
- [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3b/)
- [Levialdi shrinking transformation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/levialdi-shrinking/)
- [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lukasiewicz-three-valued-logic/)
- [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/magic-masks/)
- [Master profile chart](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/master-profile-chart/)
- [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/memo-cache/)
- [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/minimal-excludant/)
- [Monotone-function function mu_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/monotone-function-function/)
- [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/moody-hollis-maximal-cliques/)
- [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/)
- [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiplexer-function/)
- [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/navigation-pile/)
- [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nearest-common-ancestor-problem/)
- [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/negafibonacci-number-system/)
- [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim/)
- [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim-multiplication/)
- [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/nim-sum/)
- [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/packing-and-unpacking/)
- [Detecting all occurrences of 0 1^r (Paterson-Knuth)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pattern-01r-detection/)
- [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pentagrid/)
- [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-shuffle/)
- [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/permutation-network/)
- [Pixel algebra on bitmaps (one-pixel shifts and custering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/pixel-algebra/)
- [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prime-implicant/)
- [Quasi-BDD (QDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/quasi-bdd/)
- [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/range-minimum-query/)
- [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reachability-problem/)
- [Read-once function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/read-once-function/)
- [Reliability polynomial (multilinear representation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reliability-polynomial/)
- [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rightmost-bit-operations/)
- [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/rookwise-connectivity/)
- [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ruler-function/)
- [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/scattered-accumulator/)
- [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sheep-and-goats-operation/)
- [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-addition/)
- [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sideways-heap/)
- [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/squine/)
- [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/submask-enumeration/)
- [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/surroundedness-tree/)
- [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/swar/)
- [Sweet Boolean function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sweet-boolean-function/)
- [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ternary-to-two-bit-encoding/)
- [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p/)
- [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p-prime/)
- [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r/)
- [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r-prime/)
- [Theorem A (Amano-Maruoka upper bound for the middle bit)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4a/)
- [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4b/)
- [Theorem J- (jump-down can square a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4j-minus/)
- [Theorem J+ (jump-up at most doubles a BDD base)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4j-plus/)
- [Theorem K (permutation-matrix function needs large BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4k/)
- [Theorem M (BDD size of a linear network of modules)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4m/)
- [Theorem S (characterisation of sweet functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4s/)
- [Theorem U (worst-case BDD size)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4u/)
- [Theorem W (optimal orderings of read-once functions keep subformulas contiguous)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4w/)
- [Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4x/)
- [Theorem Y (any product bit with one constant operand has small BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-4y/)
- [Bead (of a truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/truth-table-bead/)
- [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/two-adic-integers/)
- [Unique table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/unique-table/)
- [Zead](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zead/)
- [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-byte-test/)
- [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-suppressed-decision-diagram/)

## Errata

| Source | Title | Entries (heads counted) |
|---|---|---|
| [err4f1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f1-ps-gz) | [Errata for Volume 4 Fascicle 1 (final, 2011)](https://www-cs-faculty.stanford.edu/~knuth/err4f1.ps.gz) | PostScript, not counted |
| [all4f1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-all4f1-ps-gz) | [Errata for Volume 4 Fascicle 1, long form](https://www-cs-faculty.stanford.edu/~knuth/all4f1.ps.gz) | PostScript, not counted |
| [err4f1.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f1-textxt) | [Errata for Volume 4 Fascicle 1, TeX form](https://www-cs-faculty.stanford.edu/~knuth/err4f1.textxt); vendored copy [`sources/knuth/errata/err4f1.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/sources/knuth/errata/err4f1.textxt) | 117 entries (57 bugs, 44 amendments, 16 improvements, 0 plans); dated 09.01.03–10.11.29 |

116 structured errata rows are recorded for this work; see [the errata index](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#v4f1).

## Declared coverage

- **Inventoried**: provisional, by provenance: 4 of 4 printed units located (preface, 7.1.3, 7.1.4, index) with page zones from 70 err4f1 locators (63 exact on draft page + zone offset, 5 one page later, 2 exercises the errata add); 7.1.3 and 7.1.4 restate every pf1a/pf1b subsection, algorithm, theorem, figure, table and exercise (217 + 264, sidecars) with its draft id and printed page = draft + offset; divergences: exercises 218 and 265 added by errata; the printed text was not read
- **Errata resolved**: 100% of err4f1.textxt (117 of 117 entries; the 4 page-0.666 worked examples excluded): each located in a v4f1 section and item through the pf1a/pf1b page alignment (115 observed, 2 provisional), classified, 50 linked to concept records and summarised; incorporation into v4a from the file's own note (provisional); research/errata/err4f1/README.md
- **State**: provisional record set (fascicle-inventory--v4f1-printed-units); errata resolved by errata-resolution--err4f1

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
