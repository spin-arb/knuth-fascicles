# Pre-fascicle 1a: Bitwise tricks and techniques

> Pre-fascicle 1a of The Art of Computer Programming (pf1a): Bitwise tricks and techniques. 1 section records with their named items, exercises and sources.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/

- **Identifier**: `pf1a`
- **Kind**: Pre-fascicle
- **Section span**: 7.1.3
- **Title source**: [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)
- **Pagination**: this draft's own pages; they are not the published fascicle's or volume's pages

## Contents

| § | Title | Pages | Alg. | Thm. | Exercises | Standing |
|---|---|---|---|---|---|---|
| [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | [Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | 1-51 | 11 | 10 | 217 | (observed) |

## Other editions and drafts

| Relation | Work | Basis | Standing |
|---|---|---|---|
| incorporated into | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) | unit records' `incorporated_into` (e.g. v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/)) | (provisional) |
| draft of material printed in | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/) | [errata alignment](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/v4f1/): 63 of 70 printed errata locators found exactly in the drafts | (provisional) |

See the [lineage map](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/lineage/) for the whole series.

## Concepts recorded here

- [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3b/)
- [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3r/)
- [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3t/)
- [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-3v/)
- [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/basic-ram/)
- [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binary-logarithm-function/)
- [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-extraction-by-delta-shifts/)
- [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-mapping-by-cyclic-delta-shifts/)
- [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-permutation-by-delta-swaps/)
- [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-reversal/)
- [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bitwise-boolean-operations/)
- [Branchless computation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/branchless-computation/)
- [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-chain/)
- [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/broadword-computing/)
- [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bytewise-comparison/)
- [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cellular-automaton-3x3/)
- [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3i/)
- [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3l/)
- [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3m/)
- [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-3w/)
- [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cyclic-redundancy-check/)
- [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/de-bruijn-cycle/)
- [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/delta-swap/)
- [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/edge-parity-filling/)
- [Big-endian and little-endian conventions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/endianness/)
- [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/fredman-willard-msb/)
- [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gospers-hack/)
- [Guo-Hall thinning automaton](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/guo-hall-thinning/)
- [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/heap/)
- [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3a/)
- [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-3b/)
- [Levialdi shrinking transformation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/levialdi-shrinking/)
- [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lukasiewicz-three-valued-logic/)
- [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/magic-masks/)
- [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/minimal-excludant/)
- [MMIX (Knuth's 64-bit RISC computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mmix-computer/)
- [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/moody-hollis-maximal-cliques/)
- [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/)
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
- [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/range-minimum-query/)
- [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/reachability-problem/)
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
- [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ternary-to-two-bit-encoding/)
- [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p/)
- [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3p-prime/)
- [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r/)
- [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-3r-prime/)
- [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/two-adic-integers/)
- [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/zero-byte-test/)

## Sources

| Source | Kind | Title |
|---|---|---|
| [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) | text | [Pre-Fascicle 1a: a draft of Section 7.1.3, Bitwise tricks and techniques (older pre-fascicle draft)](https://www-cs-faculty.stanford.edu/~knuth/fasc1a.ps.gz) |

## Declared coverage

- **Inventoried**: 100% of sections (1 of 1: 7.1.3 with 22 run-in subsections, 4 algorithms in the text and 7 in answers, Program R, 10 lemmas/theorems/corollaries, Figs. 11-19, Tables 1-2, 217 exercises in a sidecar; 65 concept records with locators, relations and provisional MSC2020/ACM CCS/OEIS facets); operative readback of the Benes records (permutation-network, bit-permutation-by-delta-swaps, delta-swap): routing procedure, mask recursion and printed mask tables recovered from answers 51-62 and executed (fascicle-inventory--benes-operative-readback); broadword readback: rho, lambda, nu, byte tests, fragmented fields, Fredman-Willard, Algorithms B and K executed (66 checks), answer-94 general-l statement found false (candidate erratum) and de Bruijn multiplier count derived (fascicle-inventory--broadword-operative-readback); operative readback of Conway's field (nim-multiplication, nim, nim-sum): product, Q_n matrices, MXOR constants, Lenstra division and criterion, second-order nim from exercises 8-13 and answers, 50 executed checks (fascicle-inventory--nim-field-operative)
- **Errata resolved**: unknown (errata are keyed to the printed v4f1; research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv maps 31 of 33 testable err4f1 locators in this draft's zones exactly onto it, the other 2 one page later (exercise 58 continues onto draft p.57; answer 58 ends on draft p.81 but its end is keyed to printed p.160, a +1 layout drift); exercise 218 has no draft counterpart)
- **State**: provisional record set (fascicle-inventory--pf1a-bitwise)

As declared on the project's coverage surface ([`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv)); see [coverage](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/coverage/).
