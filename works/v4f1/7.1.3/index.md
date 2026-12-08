# §7.1.3 Bitwise tricks and techniques · v4f1

> Section 7.1.3, Bitwise tricks and techniques, in Volume 4, Fascicle 1 (v4f1) of The Art of Computer Programming: 11 algorithms, 1 program, 10 theorems, 9 figures, 2 tables, 218 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 1, §7.1.3, pp. 1-51. Inventory record v4f1:7.1.3: https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/

- **Record**: `v4f1:7.1.3` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f1/7.1.3.toml))
- **Pages**: pp. 1–51
- **Exercises**: pp. 52–70
- **Answers**: pp. 149–186
- **Edition**: v4f1 printed fascicle 2009 (err4f1 page keys; errata to 2010-11)
- **Incorporated into**: v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/) — provisional; section-number match and err4f1's note on Volume 4A
- **Drafted in**: pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f1.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err4f1-textxt); [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz); [`research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/errata-align-4f1.tsv); [`research/inventory/v4f1-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f1-printed-units/data/page-zones.tsv)

Printed counterpart of the draft pf1a:7.1.3. Every item is the draft item (field `draft`) at the draft page plus the zone offset; err4f1 heads name 30 of the draft items on exactly the predicted printed page (cited in their evidence). Divergences recorded by the errata: exercise 218 added on p.70 (err4f1.textxt:31); replacement text and exercises listed in inventory/errata/err4f1.textxt/. Exercise count is the draft's, matching every exercise and answer number the errata name; concepts are the draft's (defines/uses), not re-read in print. The printed text was not read.

Same section number in other works: pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.3/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Enriched arithmetic  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.2 + zone offset 0 |
| 4 | Packing and unpacking  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.4 + zone offset 0 |
| 6 | Big-endian and little-endian conventions  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.6 + zone offset 0 |
| 8 | Working with the rightmost bits  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.8 + zone offset 0 |
| 10 | Working with the leftmost bits  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.10 + zone offset 0 |
| 11 | Sideways addition  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.11 + zone offset 0 |
| 12 | Bit reversal  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.12 + zone offset 0 |
| 12 | Bit swapping  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.12 + zone offset 0 |
| 13 | ‡ Bit permutation in general  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.13 + zone offset 0 |
| 18 | Working with fragmented fields  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.18 + zone offset 0 |
| 19 | Tweaking several bytes at once  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.19 + zone offset 0 |
| 21 | Broadword computing  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.21 + zone offset 0 |
| 23 | ‡ Lower bounds  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.23 + zone offset 0 |
| 27 | An application to directed graphs  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.27 + zone offset 0 |
| 28 | Application to data representation  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.28 + zone offset 0 |
| 32 | Applications to data structures  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.32 + zone offset 0 |
| 35 | ‡ Cells in the hyperbolic plane  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.35 + zone offset 0 |
| 39 | Bitmap graphics  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.39 + zone offset 0 |
| 44 | ‡ Filling  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.44 + zone offset 0 |
| 48 | ‡ Branchless computation  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.48 + zone offset 0 |
| 50 | ‡ More applications of MOR and MXOR  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.50 + zone offset 0 |
| 51 | For further reading  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.51 + zone offset 0 |
| 52 | Exercises  | [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.52 + zone offset 0 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-B) | Binary logarithm | 22 | B1–B6 (6 steps) | (provisional) | pf1a:7.1.3:alg-B [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.22 + zone offset 0 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-R) | Reachability | 27 | R1–R3 (3 steps) | (provisional) | pf1a:7.1.3:alg-R [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.27 + zone offset 0 |
| [Algorithm V](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-V) | Nearest common ancestors | 34–35 | V1–V5 (5 steps) | (provisional) | pf1a:7.1.3:alg-V [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.34-35 + zone offset 0 |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-T) | Three-register algorithm for conics | 46–47 | T1–T11 (11 steps) | (provisional) | pf1a:7.1.3:alg-T [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.46-47 + zone offset 0 |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-K) | – (in the answers) | 166–167 | K1–K4 (4 steps) | (provisional) | pf1a:7.1.3:alg-K [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.88-89 + zone offset 78 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-M) | – (in the answers) | 169–170 | M1–M4 (4 steps) | (provisional) | pf1a:7.1.3:alg-M [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.91-92 + zone offset 78 |
| [Algorithm Q](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-Q) | – (in the answers) | 170 | Q1–Q7 (7 steps) | (provisional) | pf1a:7.1.3:alg-Q [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.92 + zone offset 78 |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-S) | – (in the answers) | 172–173 | S1–S8 (8 steps) | (provisional) | pf1a:7.1.3:alg-S [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.94-95 + zone offset 78 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-C) | – (in the answers) | 176 | C1–C5 (5 steps) | (provisional) | pf1a:7.1.3:alg-C [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.98 + zone offset 78 |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-I) | – (in the answers) | 178–179 | I1–I11 (11 steps) | (provisional) | pf1a:7.1.3:alg-I [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.100-101 + zone offset 78 |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#alg-N) | – (in the answers) | 184 | N1–N4 (4 steps) | (provisional) | pf1a:7.1.3:alg-N [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.106 + zone offset 78 |

## Programs

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Program R](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#prog-R) | Reachability | 28 | (provisional) | pf1a:7.1.3:prog-R [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.28 + zone offset 0 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Lemma A](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#lemma-A) | – | 24 | (provisional) | pf1a:7.1.3:lemma-A [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.24 + zone offset 0 |
| [Corollary I](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#cor-I) | – | 24 | (provisional) | pf1a:7.1.3:cor-I [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.24 + zone offset 0 |
| [Corollary W](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#cor-W) | – | 24 | (provisional) | pf1a:7.1.3:cor-W [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.24 + zone offset 0 |
| [Lemma B](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#lemma-B) | – | 25 | (provisional) | pf1a:7.1.3:lemma-B [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.25 + zone offset 0 |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#thm-R) | – | 25 | (provisional) | pf1a:7.1.3:thm-R [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.25 + zone offset 0 |
| [Corollary L](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#cor-L) | – | 25 | (provisional) | pf1a:7.1.3:cor-L [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.25 + zone offset 0 |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#thm-P) | – | 25 | (provisional) | pf1a:7.1.3:thm-P [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.25 + zone offset 0 |
| [Corollary M](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#cor-M) | – | 26 | (provisional) | pf1a:7.1.3:cor-M [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.26 + zone offset 0 |
| [Theorem R-prime](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#thm-R-prime) | Theorem R′ | 26 | (provisional) | pf1a:7.1.3:thm-R-prime [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.26 + zone offset 0 |
| [Theorem P-prime](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#thm-P-prime) | Theorem P′ | 27 | (provisional) | pf1a:7.1.3:thm-P-prime [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.27 + zone offset 0 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 11](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-11) | – | 4 | (provisional) | pf1a:7.1.3:fig-11 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.4 + zone offset 0 |
| [Fig. 12](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-12) | – | 15 | (provisional) | pf1a:7.1.3:fig-12 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.15 + zone offset 0 |
| [Fig. 13](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-13) | – | 35 | (provisional) | pf1a:7.1.3:fig-13 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.35 + zone offset 0 |
| [Fig. 14](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-14) | – | 37 | (provisional) | pf1a:7.1.3:fig-14 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.37 + zone offset 0 |
| [Fig. 15](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-15) | – | 39 | (provisional) | pf1a:7.1.3:fig-15 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.39 + zone offset 0 |
| [Fig. 16](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-16) | – | 41 | (provisional) | pf1a:7.1.3:fig-16 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.41 + zone offset 0; err4f1.textxt:19 p.41 |
| [Fig. 17](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-17) | – | 42 | (provisional) | pf1a:7.1.3:fig-17 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.42 + zone offset 0 |
| [Fig. 18](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-18) | – | 47 | (provisional) | pf1a:7.1.3:fig-18 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.47 + zone offset 0 |
| [Fig. 19](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#fig-19) | – | 48 | (provisional) | pf1a:7.1.3:fig-19 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.48 + zone offset 0 |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#table-1) | – | 6 | (provisional) | pf1a:7.1.3:table-1 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.6 + zone offset 0 |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/#table-2) | – | 7 | (provisional) | pf1a:7.1.3:table-2 [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.7 + zone offset 0 |

## Exercises

- **Count**: 217
- **Ranges**: 1-217

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/exercises/).

## Concepts

- **Defines**: [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3b/), [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3r/), [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3v/), [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3t/), [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/concepts/lemma-7-1-3a/), [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/concepts/lemma-7-1-3b/), [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-3i/), [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-3w/), [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3r/), [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-3l/), [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3p/), [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/concepts/corollary-7-1-3m/), [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3r-prime/), [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3p-prime/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/concepts/bitwise-boolean-operations/), [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/concepts/two-adic-integers/), [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/concepts/nim-sum/), [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/concepts/packing-and-unpacking/), [Big-endian and little-endian conventions](https://spin-arb.github.io/knuth-fascicles/concepts/endianness/), [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/concepts/rightmost-bit-operations/), [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/concepts/ruler-function/), [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/concepts/magic-masks/), [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-logarithm-function/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/concepts/sideways-addition/), [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/concepts/bit-reversal/), [Delta-swap](https://spin-arb.github.io/knuth-fascicles/concepts/delta-swap/), [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/concepts/bit-permutation-by-delta-swaps/), [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/concepts/permutation-network/), [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/concepts/perfect-shuffle/), [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/concepts/bit-extraction-by-delta-shifts/), [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/concepts/sheep-and-goats-operation/), [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/concepts/bit-mapping-by-cyclic-delta-shifts/), [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/concepts/submask-enumeration/), [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/concepts/scattered-accumulator/), [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/concepts/swar/), [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/concepts/zero-byte-test/), [Broadword computing](https://spin-arb.github.io/knuth-fascicles/concepts/broadword-computing/), [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/concepts/fredman-willard-msb/), [Detecting all occurrences of 0 1^r (Paterson-Knuth)](https://spin-arb.github.io/knuth-fascicles/concepts/pattern-01r-detection/), [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/concepts/broadword-chain/), [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/concepts/basic-ram/), [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/concepts/reachability-problem/), [Encoding three-valued data in two bits](https://spin-arb.github.io/knuth-fascicles/concepts/ternary-to-two-bit-encoding/), [Łukasiewicz three-valued logic (bitwise encoding)](https://spin-arb.github.io/knuth-fascicles/concepts/lukasiewicz-three-valued-logic/), [Sideways heap](https://spin-arb.github.io/knuth-fascicles/concepts/sideways-heap/), [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/concepts/nearest-common-ancestor-problem/), [Navigation pile](https://spin-arb.github.io/knuth-fascicles/concepts/navigation-pile/), [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/concepts/negafibonacci-number-system/), [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/concepts/pentagrid/), [Pixel algebra on bitmaps (one-pixel shifts and custering)](https://spin-arb.github.io/knuth-fascicles/concepts/pixel-algebra/), [3x3 cellular automaton on a bitmap](https://spin-arb.github.io/knuth-fascicles/concepts/cellular-automaton-3x3/), [Guo-Hall thinning automaton](https://spin-arb.github.io/knuth-fascicles/concepts/guo-hall-thinning/), [Levialdi shrinking transformation](https://spin-arb.github.io/knuth-fascicles/concepts/levialdi-shrinking/), [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/concepts/surroundedness-tree/), [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/concepts/edge-parity-filling/), [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/concepts/squine/), [Branchless computation](https://spin-arb.github.io/knuth-fascicles/concepts/branchless-computation/), [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/concepts/mor-mxor-instructions/), [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/concepts/cyclic-redundancy-check/), [Nim (game)](https://spin-arb.github.io/knuth-fascicles/concepts/nim/), [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/concepts/nim-multiplication/), [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/concepts/minimal-excludant/), [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/concepts/gospers-hack/), [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/concepts/moody-hollis-maximal-cliques/), [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/concepts/range-minimum-query/), [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/concepts/bytewise-comparison/)
- **Uses**: [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/concepts/de-bruijn-cycle/), [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/concepts/rookwise-connectivity/), [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/concepts/heap/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| pf1a:7.1.3 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) | section 7.1.3 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/) | section 7.1.3 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | algorithm 7.1.3R |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.1.3-8 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | section 7.1.3 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) | section 7.1.3 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) | section 7.1.3 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | section 7.1.3 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | section 7.1.3 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) | exercise 7.1.3-100 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) | section 7.1.3 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f1.textxt:63`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-63) 4f1.149 in answer 5 (10.02.04) | improvement | 2010-02-04 | v4f1:7.1.3:ans-5 | wording | Replaces 'digit' by 'bit' (four times). | (observed) |
| [`err4f1.textxt:64`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-64) 4f1.149 line 3 of answer 8 (09.11.29) | bug | 2009-11-29 | v4f1:7.1.3:ans-8 | math | Primes three lengths in an equation (alpha, beta, gamma become alpha', beta', gamma'). | (observed) |
| [`err4f1.textxt:65`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-65) 4f1.149 line 5 of answer 10 (09.05.13) | bug | 2009-05-13 | v4f1:7.1.3:ans-10 | math | Strengthens an inequality into a not-equal statement and states ranges for the primed variables. | (observed) |
| [`err4f1.textxt:66`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-66) 4f1.153 last line of answer 19 (09.05.16) | bug | 2009-05-16 | v4f1:7.1.3:ans-19 | bibliography | Corrects the first page of a cited range (263 becomes 265). | (observed) |
| [`err4f1.textxt:67`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-67) 4f1.156 last line of answer 35 (09.12.24) | amendment | 2009-12-24 | v4f1:7.1.3:ans-35 | bibliography | Restates a 'paper a8, 14 pp.' reference as a page range A08:1-A08:14. | (observed) |
| [`err4f1.textxt:68`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-68) 4f1.156 replacement for last line of answer 36 (09.12.12) | bug | 2009-12-12 | v4f1:7.1.3:ans-36 | cross-ref | Replaces the last line with cross-references to exercises on applications of the suffix-parity operator (66, 70, also 128, 209). | (observed) |
| [`err4f1.textxt:69`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-69) 4f1.156 line 2 of answer 38 (10.10.04) | bug | 2010-10-04 | v4f1:7.1.3:ans-38 | program | Replaces a three-instruction MMIX fragment by a two-instruction one, reducing its stated cost from 15 to 14 oops. | (observed) |
| [`err4f1.textxt:70`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-70) 4f1.157 replacement for lines 9--12 of answer 44 (10.10.04) | amendment | 2010-10-04 | v4f1:7.1.3:ans-44 | program | Replaces four lines by a faster MMIX solution of J. Dallos that uses the built-in sideways-addition instruction. | (observed) |
| [`err4f1.textxt:71`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-71) 4f1.158 line 4 of answer 53 (09.12.12) | bug | 2009-12-12 | v4f1:7.1.3:ans-53 | math | Corrects an index in a subscript (d-1 becomes d-t). | (observed) |
| [`err4f1.textxt:72`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-72) 4f1.159 line 3 of answer {58(d)} (09.05.05) | amendment | 2009-05-05 | v4f1:7.1.3:ans-58 | new-text | Fixes two glyphs and adds a remark on the Sylow 2-subgroup T of permutations realisable by whole-block switching, which includes bit reversal and cyclic shifts. | (observed) |
| [`err4f1.textxt:73`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-73) 4f1.160 new paragraph for end of answer 58 (09.05.07) | amendment | 2009-05-07 | v4f1:7.1.3:ans-58 | answer | Adds the answer to the new part (f) of exercise 58. | (observed) |
| [`err4f1.textxt:74`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-74) 4f1.161 replacement for lines 6--$\infty$ of answer 70 (09.07.01) | amendment | 2009-07-01 | v4f1:7.1.3:ans-70 | new-text | Replaces the end of answer 70: when the mask computation stops, minimal masks, and historical notes on compress (Hacker's Delight, a US patent, the BESM-6 instructions). | (observed) |
| [`err4f1.textxt:75`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-75) 4f1.161 replacement for answers 72 and 73 (09.05.07) | amendment | 2009-05-07 | v4f1:7.1.3:ans-72 | answer | Replaces answers 72 and 73 for the rewritten exercises: gather-flip as a cyclic shift of a bitonic permutation, mask computation, and the radix-sort argument for d steps. | (observed) |
| [`err4f1.textxt:76`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-76) 4f1.162 line 10 of answer 75 (09.05.16) | amendment | 2009-05-16 | v4f1:7.1.3:ans-75 | new-text | Adds a worked example to answer 75. | (observed) |
| [`err4f1.textxt:77`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-77) 4f1.164 last lines of answer 91 (09.05.16) | amendment | 2009-05-16 | v4f1:7.1.3:ans-91 | program | Changes the last instructions of the MMIX alpha-blend routine; the total for eight blends becomes 66 oops. | (observed) |
| [`err4f1.textxt:78`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-78) 4f1.165 last line of answer 101 (09.12.12) | bug | 2009-12-12 | v4f1:7.1.3:ans-101 | bibliography | Corrects a CACM volume number (6 becomes 18). | (observed) |
| [`err4f1.textxt:79`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-79) 4f1.168 line 5 of answer 124 (10.07.03) | bug | 2010-07-03 | v4f1:7.1.3:ans-124 | math | Corrects an index (U_t becomes U_{t-1}). | (observed) |
| [`err4f1.textxt:80`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-80) 4f1.169 in answer 128 (09.12.30) | bug | 2009-12-30 | v4f1:7.1.3:ans-128 | cross-ref | Corrects a cross-referenced exercise number (117 becomes 66). | (observed) |
| [`err4f1.textxt:81`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-81) 4f1.176 line 4 of answer 167 (10.01.02) | bug | 2010-01-02 | v4f1:7.1.3:ans-167 | notation | Renames f_1 to S_1. | (observed) |
| [`err4f1.textxt:82`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-82) 4f1.177 replacement for first lines of answer 173 (09.05.16) | bug | 2009-05-16 | v4f1:7.1.3:ans-173 | math | Replaces the opening of answer 173 by a corrected argument about closed and open sets and the dual operations. | (observed) |
| [`err4f1.textxt:83`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-83) 4f1.178 lines 13 and 14 of answer 179 (10.09.29) | amendment | 2010-09-29 | v4f1:7.1.3:ans-179 | algorithm | Replaces two lines describing the data structure with fields CHILD, SIB, PARENT and DORMANT, a tree of current components. | (observed) |
| [`err4f1.textxt:84`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-84) 4f1.178 line $-3$ (09.06.30) | bug | 2009-06-30 | v4f1:p178:l-3 | typo | Inserts a missing space after a formula. | (observed) |
| [`err4f1.textxt:85`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-85) 4f1.181 line $-3$ of answer 187 (09.12.24) | bug | 2009-12-24 | v4f1:7.1.3:ans-187 | bibliography | Corrects a volume number in a citation (9 becomes 19). | (observed) |
| [`err4f1.textxt:86`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-86) 4f1.184 line 1 (09.04.11) | bug | 2009-04-11 | v4f1:p184:l1 | typo | Corrects the spelling of a Hungarian author's surname with its accents. | (observed) |
| [`err4f1.textxt:87`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-87) 4f1.186 line 4 of answer 216 (10.04.06) | improvement | 2010-04-06 | v4f1:7.1.3:ans-216 | wording | Hyphenates 'Double-precision'. | (observed) |
| [`err4f1.textxt:88`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-88) 4f1.186 bottom line (09.12.24) | bug | 2009-12-24 | v4f1:p186:l-1 | bibliography | Corrects a journal volume number (12 becomes 13). | (observed) |
| [`err4f1.textxt:89`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-89) 4f1.186 new answer {(which will actually be on page 244)} (10.03.09) | bug | 2010-03-09 | v4f1:7.1.3:ans-218 | answer | Adds the answer to new exercise 218 (it is printed on page 244 for now): a table-driven algorithm computing a*x^y mod 2^d and a note on the inverse of an odd number mod 2^d. | (observed) |
| [`err4f1.textxt:109`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-109) 4f1.229 last lines of answer 215 (09.06.10) | amendment | 2009-06-10 | v4f1:7.1.3:ans-215 | history | Adds credits: Hickerson's characterization of tatami tilings and Ruskey and Woodcock's generating functions. | (observed) |
| [`err4f1.textxt:110`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-110) 4f1.230 last three lines of answer 217 (10.11.20) | bug | 2010-11-20 | v4f1:7.1.3:ans-217 | math | Replaces the stated count of strongly separated coverings and notes the ZDD size and effort needed; backtracking is faster. | (observed) |
| [`err4f1.textxt:31`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-31) 4f1.70 new exercise (10.03.09) | amendment | 2010-03-09 | v4f1:7.1.3:ex-218 | new-exercise | Adds exercise 218 (credit H. P. Selasky, 2009): compute a*x^y mod 2^d for odd x with O(d) bitwise operations and additions and a single multiplication by y. Page 70 is shared with the opening of 7.1.4; the exercise belongs to 7.1.3 because its answer is 7.1.3's. | (provisional) |
| [`err4f1.textxt:9`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-9) 4f1.10 replacement for three lines following {\eq(53)} (10.05.26) | amendment | 2010-05-26 | v4f1:7.1.3:eq-53 | history | Replaces the credit after the de Bruijn lookup method of (52)-(53): the draft's Lauter/Leiserson-Prokop-Randall/Seal attribution gives way to an unpublished 1967 invention by Luther Woodrum, with later independent rediscoveries. | (observed) |
| [`err4f1.textxt:10`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-10) 4f1.14 lines 4--5 (09.12.21) | amendment | 2009-12-21 | v4f1:p14:l4 | new-text | Adds the base case of the recursive crossbar construction (P(2) is a single crossbar) and reinforces the claim that every setting of the crossbars gives a permutation. | (observed) |
| [`err4f1.textxt:11`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-11) 4f1.17 a few lines before {\eq(81)} (09.07.01) | improvement | 2009-07-01 | v4f1:7.1.3:eq-81 | wording | Softens 'the necessary masks' to 'suitable masks' just before (81). | (observed) |
| [`err4f1.textxt:12`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-12) 4f1.17 replacement for the paragraph containing {\eq(81)} (09.05.06) | amendment | 2009-05-06 | v4f1:7.1.3:eq-81 | new-text | Rewrites the paragraph around (81): presents the sheep-and-goats (grouping) operation, introduces the gather-flip variant (81') as easier to implement, and says d steps of either give any permutation of 2^d bits (exercises 72-73); the layout shift moves lines from page 16 to 15 and alters the index. | (observed) |
| [`err4f1.textxt:13`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-13) 4f1.19 new sentence for bottom line (09.05.06) | amendment | 2009-05-06 | v4f1:p19:l-1 | bibliography | Adds a closing citation to R. B. Lee's 1996 IEEE Micro article on subword parallelism. | (observed) |
| [`err4f1.textxt:14`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-14) 4f1.22 just above {\eq(97)} (09.04.04) | improvement | 2009-04-04 | v4f1:7.1.3:eq-97 | wording | Narrows the stated use of the technique before (97) from storage allocation in general to finding r contiguous free blocks. | (observed) |
| [`err4f1.textxt:15`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-15) 4f1.27 line 8 (09.12.24) | bug | 2009-12-24 | v4f1:p27:l8 | bibliography | Corrects the last page of a citation in the discussion of reachability (a Lecture Notes in Computer Science volume of 1996). | (observed) |
| [`err4f1.textxt:16`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-16) 4f1.33 line 5 (10.09.29) | amendment | 2010-09-29 | v4f1:p33:l5 | wording | Adds a remark that descendants of a node in the sideways-heap tree include the node itself. | (observed) |
| [`err4f1.textxt:17`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-17) 4f1.33 line $-13$ (10.09.29) | amendment | 2010-09-29 | v4f1:p33:l-13 | wording | Makes the definition of 'ancestor' explicitly inclusive. | (observed) |
| [`err4f1.textxt:18`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-18) 4f1.33 line $-2$ (10.09.29) | amendment | 2010-09-29 | v4f1:p33:l-2 | wording | States that ancestor means inclusive ancestor in the following sentence. | (observed) |
| [`err4f1.textxt:19`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-19) 4f1.41 in Fig.~16 (10.04.29) | amendment | 2010-04-29 | v4f1:7.1.3:fig-16 | figure | Swaps the Chinese character used in the thinning example for a more fitting one. | (observed) |
| [`err4f1.textxt:20`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-20) 4f1.44 line 15 (09.10.13) | amendment | 2009-10-13 | v4f1:p44:l15 | bibliography | Extends the end page of a 1981 IEEE Transactions citation by one (41-47 becomes 41-48). | (observed) |
| [`err4f1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-21) 4f1.47 line 20 (09.07.03) | bug | 2009-07-03 | v4f1:p47:l20 | math | Corrects the first coordinate in the worked example of the three-register conic algorithm's path ((5,9),(5,10) becomes (6,9),(6,10)). | (observed) |
| [`err4f1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-22) 4f1.47 replacement for lines 22--25 (09.07.03) | bug | 2009-07-03 | v4f1:7.1.3:alg-T | algorithm | Replaces the lines on carrying out moves in steps T8 and T10: the H vector is updated by XOR with shifted bit masks, and a new display (172) gives the update for step T10. | (observed) |
| [`err4f1.textxt:23`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-23) 4f1.51 line 14 (09.06.01) | bug | 2009-06-01 | v4f1:p51:l14 | math | Corrects the exponents and summation range in the displayed byte-at-a-time CRC reduction modulo p(x). | (observed) |
| [`err4f1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-24) 4f1.52 new copy for last line of exercise 9 (09.08.23) | amendment | 2009-08-23 | v4f1:7.1.3:ex-9 | exercise | Adds a hint to exercise 9 (Nim): use exercise 8. | (observed) |
| [`err4f1.textxt:25`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-25) 4f1.55 line 2 of exercise 35 (09.12.15) | bug | 2009-12-15 | v4f1:7.1.3:ex-35 | math | Replaces the minimisation condition on the two-part signed-digit decomposition in exercise 35 by an explicit bitwise condition on the two parts. | (observed) |
| [`err4f1.textxt:26`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-26) 4f1.56 line 5 of exercise 58 (09.03.10) | improvement | 2009-03-10 | v4f1:7.1.3:ex-58 | wording | Gives 'inverse butterfly' as a second name for the Omega router. | (observed) |
| [`err4f1.textxt:27`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-27) 4f1.57 new part for exercise 58 (09.05.07) | amendment | 2009-05-07 | v4f1:7.1.3:ex-58 | exercise | Adds part (f) to exercise 58: a permutation is Omega-routable iff Batcher's bitonic sorting network sorts it. | (observed) |
| [`err4f1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-28) 4f1.57 replacement for exercise 72 (09.05.07) | amendment | 2009-05-07 | v4f1:7.1.3:ex-72 | exercise | Replaces exercise 72: now asks to show gather-flip is Omega-routable, crediting Hilewitz and Lee. | (observed) |
| [`err4f1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-29) 4f1.58 replacement for exercise 73 (09.05.07) | amendment | 2009-05-07 | v4f1:7.1.3:ex-73 | exercise | Replaces exercise 73: d well-chosen sheep-and-goats or gather-flip steps implement any 2^d-bit permutation. | (observed) |
| [`err4f1.textxt:30`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f1-textxt-30) 4f1.67 line 2 of exercise 190 (10.06.27) | amendment | 2010-06-27 | v4f1:7.1.3:ex-190 | wording | Specifies rook-neighbors in the definition of a parity pattern. | (observed) |

← [§preface Preface](@works/v4f1/preface/) · [v4f1 contents](@works/v4f1/#contents) · [§7.1.4 Binary decision diagrams](@works/v4f1/7.1.4/) →
