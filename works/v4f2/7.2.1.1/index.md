# §7.2.1.1 Generating all n-tuples · v4f2

> Section 7.2.1.1, Generating all n-tuples, in Volume 4, Fascicle 2 (v4f2) of The Art of Computer Programming: 10 algorithms, 6 theorems, 8 figures, 112 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 2, §7.2.1.1, pp. 1-39. Inventory record v4f2:7.2.1.1: https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/

- **Record**: `v4f2:7.2.1.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f2/7.2.1.1.toml))
- **Pages**: pp. 1–39
- **Exercises**: pp. 28–39
- **Answers**: pp. 76–100
- **Edition**: v4f2 printed fascicle 2005 (err4f2 page keys; errata to 2010)
- **Parent**: v4f2 [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1/)
- **Incorporated into**: v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.2.1.1/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f2 rows mark changes 'Volume 4A only'
- **Drafted in**: pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/works/pf2a/7.2.1.1/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f2.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err4f2-textxt); [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc2a-ps-gz); [`research/inventory/v4f2-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/data/page-zones.tsv); [`research/inventory/v4f2-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/data/item-alignment.tsv)

Printed v4f2 Generating all n-tuples: located through the pf2a draft (pf2a zeroth printing (revision 14), 10 Dec 2004) with page offsets measured by err4f2 anchors (text +0, answers +36; 18+41 exact anchors, 0 divergence). 79 err4f2 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. Draft folio 39 is a ten-line page (exercises 110-112) and printed p.39 also opens 7.2.1.2 (err4f2.textxt:44 moves its opening quotations from p.39 to p.40; :45 keys step L4 to 'p.39 or 40'), so the printed end of 7.2.1.1 is p.38 or the top of p.39: conjecture, not established.

Same section number in other works: pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.2.1.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 2 | Gray binary code  | draft pf2a p.2; zone offset +0 (observed zone 7.2.1.1:text) |
| 9 | Going faster  | draft pf2a p.9; zone offset +0 (observed zone 7.2.1.1:text) |
| 12 | Other binary Gray codes  | draft pf2a p.12; zone offset +0 (observed zone 7.2.1.1:text) |
| 15 | ‡ Binary Gray paths (starred)  | draft pf2a p.15; zone offset +0 (observed zone 7.2.1.1:text) |
| 18 | Nonbinary Gray codes  | draft pf2a p.18; zone offset +0 (observed zone 7.2.1.1:text) |
| 20 | ‡ Subforests (starred)  | draft pf2a p.20; zone offset +0 (observed zone 7.2.1.1:text) |
| 22 | ‡ Shift register sequences (starred)  | draft pf2a p.22; zone offset +0 (observed zone 7.2.1.1:text) |
| 28 | Exercises  | draft pf2a p.28; zone offset +0 (observed zone 7.2.1.1:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-M) | Mixed-radix generation | 2 | M1–M5 (5 steps) | (provisional) | draft pf2a:7.2.1.1:alg-M p.2; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-G) | Gray binary generation | 6 | G1–G5 (5 steps) | (provisional) | draft pf2a:7.2.1.1:alg-G p.6; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-L) | Loopless Gray binary generation | 10 | L1–L4 (4 steps) | (provisional) | draft pf2a:7.2.1.1:alg-L p.10; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-H) | Loopless reflected mixed-radix Gray generation | 20 | H1–H5 (5 steps) | (provisional) | draft pf2a:7.2.1.1:alg-H p.20; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm K](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-K) | Loopless reflected subforest generation | 21 | K1–K7 (7 steps) | (provisional) | draft pf2a:7.2.1.1:alg-K p.21; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-S) | Generic shift register generation | 22 | S1–S3 (3 steps) | (provisional) | draft pf2a:7.2.1.1:alg-S p.22; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-A) | Almost-linear bit-shift generation | 23 | A1–A6 (6 steps) | (provisional) | draft pf2a:7.2.1.1:alg-A p.23; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-R) | Recursive de Bruijn cycle generation | 24 | R1–R5 (5 steps) | (provisional) | draft pf2a:7.2.1.1:alg-R p.24; zone offset +0 (observed zone 7.2.1.1:text) |
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-D) | Doubly recursive de Bruijn cycle generation | 24 | D1–D7 (7 steps) | (observed) | draft pf2a:7.2.1.1:alg-D p.24; errata err4f2.textxt:29 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#alg-F) | Prime and preprime string generation | 27 | F1–F5 (5 steps) | (provisional) | draft pf2a:7.2.1.1:alg-F p.27; zone offset +0 (observed zone 7.2.1.1:text) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#thm-D) | – | 14 | (provisional) | draft pf2a:7.2.1.1:thm-D p.14; zone offset +0 (observed zone 7.2.1.1:text) |
| [Corollary B](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#cor-B) | – | 14 | (provisional) | draft pf2a:7.2.1.1:cor-B p.14; zone offset +0 (observed zone 7.2.1.1:text) |
| [Definition P](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#def-P) | – | 25 | (provisional) | draft pf2a:7.2.1.1:def-P p.25; zone offset +0 (observed zone 7.2.1.1:text) |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#thm-P) | – | 26 | (provisional) | draft pf2a:7.2.1.1:thm-P p.26; zone offset +0 (observed zone 7.2.1.1:text) |
| [Definition Q](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#def-Q) | – | 26 | (provisional) | draft pf2a:7.2.1.1:def-Q p.26; zone offset +0 (observed zone 7.2.1.1:text) |
| [Theorem Q](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#thm-Q) | – | 26 | (provisional) | draft pf2a:7.2.1.1:thm-Q p.26; zone offset +0 (observed zone 7.2.1.1:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 10](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-10) | – | 3 | (observed) | draft pf2a:7.2.1.1:fig-10 p.3; errata err4f2.textxt:11 |
| [Fig. 11](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-11) | – | 5 | (provisional) | draft pf2a:7.2.1.1:fig-11 p.5; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 12](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-12) | – | 7 | (provisional) | draft pf2a:7.2.1.1:fig-12 p.7; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 13](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-13) | – | 13 | (provisional) | draft pf2a:7.2.1.1:fig-13 p.13; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 14](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-14) | – | 16 | (provisional) | draft pf2a:7.2.1.1:fig-14 p.16; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 15](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-15) | – | 22 | (provisional) | draft pf2a:7.2.1.1:fig-15 p.22; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 16](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-16) | – | 30 | (provisional) | draft pf2a:7.2.1.1:fig-16 p.30; zone offset +0 (observed zone 7.2.1.1:text) |
| [Fig. 17](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/#fig-17) | – | 36 | (provisional) | draft pf2a:7.2.1.1:fig-17 p.36; zone offset +0 (observed zone 7.2.1.1:text) |

## Exercises

- **Count**: unknown
- **Ranges**: 1-112

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/works/v4f2/7.2.1.1/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1d/), [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1f/), [Algorithm 7.2.1.1G (Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1g/), [Algorithm 7.2.1.1H (Loopless reflected mixed-radix Gray generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1h/), [Algorithm 7.2.1.1K (Loopless reflected subforest generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1k/), [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1l/), [Algorithm 7.2.1.1M (Mixed-radix generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1m/), [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-2-1-1r/), [Balanced Gray cycle](https://spin-arb.github.io/knuth-fascicles/concepts/balanced-gray-code/), [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/concepts/de-bruijn-cycle/), [Focus pointers](https://spin-arb.github.io/knuth-fascicles/concepts/focus-pointers/), [Gray binary code](https://spin-arb.github.io/knuth-fascicles/concepts/gray-binary-code/), [Gray cycle (binary)](https://spin-arb.github.io/knuth-fascicles/concepts/gray-cycle/), [Gray path (binary)](https://spin-arb.github.io/knuth-fascicles/concepts/gray-path/), [Loopless generation](https://spin-arb.github.io/knuth-fascicles/concepts/loopless-generation/), [Reflected mixed-radix Gray code](https://spin-arb.github.io/knuth-fascicles/concepts/mixed-radix-gray-code/), [Monotonic Gray path](https://spin-arb.github.io/knuth-fascicles/concepts/monotonic-gray-code/), [Prime string](https://spin-arb.github.io/knuth-fascicles/concepts/prime-string/), [Walsh functions](https://spin-arb.github.io/knuth-fascicles/concepts/walsh-function/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/works/pf0a/7/) | algorithm 7.2.1.1L |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/works/pf2b/7.2.1.2/) | algorithm 7.2.1.1L |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/works/pf2b/7.2.1.2/) | algorithm 7.2.1.1M |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/works/pf2b/7.2.1.2/) | exercise 7.2.1.1-17 |
| pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/works/pf2b/7.2.1.2/) | section 7.2.1.1 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/works/pf3a/7.2.1.3/) | section 7.2.1.1 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/) | algorithm 7.2.1.1H |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/) | exercise 7.2.1.1-17 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/works/pf4b/7.2.1.7/) | algorithm 7.2.1.1M |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/works/pf4b/7.2.1.7/) | section 7.2.1.1 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | algorithm 7.2.1.1F |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | section 7.2.1.1 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | exercise 7.2.1.1-109 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) | section 7.2.1.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | section 7.2.1.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | section 7.2.1.1 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | exercise 7.2.1.1-17 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | section 7.2.1.1 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f2.textxt:68`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-68) 4f2.76 running headline should be blank (08.10.11) | bug | 2008-10-11 | v4f2:p76 | typo | The running headline of the first answer page wrongly carried "7.2.1.2" and is to be blank. | (observed) |
| [`err4f2.textxt:69`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-69) 4f2.76 for greater elegance in answer 5 line 4 (05.06.09) | amendment | 2005-06-09 | v4f2:7.2.1.1:ans-5 | math | Answer 5 (bit-reversal permutation): an inequality is reversed, j < k instead of j > k, for elegance. | (observed) |
| [`err4f2.textxt:70`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-70) 4f2.76 in answer 5 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-5 | notation | The algorithm in answer 5 has its steps renamed R1-R4 to Z1-Z4. | (observed) |
| [`err4f2.textxt:71`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-71) 4f2.77 in answers 12 and 13 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-12 | notation | The composition-generating algorithm in answers 12-13 has steps renamed A1-A4 to C1-C4. | (observed) |
| [`err4f2.textxt:72`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-72) 4f2.78 in answer 14 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-14 | notation | The algorithm in answer 14 (strings of varying length in lexicographic order) has steps renamed S1-S5 to V1-V5. | (observed) |
| [`err4f2.textxt:73`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-73) 4f2.78 in answer 15 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-15 | notation | The loopless algorithm in answer 15 has steps renamed T1-T6 to J1-J6. | (observed) |
| [`err4f2.textxt:74`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-74) 472.78 line 2 of answer 16 (09.03.19) | bug | 2009-03-19 | v4f2:7.2.1.1:ans-16 | math | Answer 16: the mapping is g(a_1..a_n) = b_1..b_n, with arguments and values the other way round. | (observed) |
| [`err4f2.textxt:75`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-75) 4f2.78 line 3 of answer 17 (09.04.25) | improvement | 2009-04-25 | v4f2:7.2.1.1:ans-17 | wording | Answer 17 (Karnaugh map): "coordinates" becomes "coordinate positions". | (observed) |
| [`err4f2.textxt:76`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-76) 4f2.78 line 2 of answer 18 (07.08.26) | bug | 2007-08-26 | v4f2:7.2.1.1:ans-18 | bibliography | Answer 18 (Lee weight): the journal is IRE Transactions, not IEEE Transactions. | (observed) |
| [`err4f2.textxt:77`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-77) 4f2.80 line 1 (06.10.18) | amendment | 2006-10-18 | v4f2:7.2.1.1:ans-25 | cross-ref | Answer 25: placeholder 7.1-00 resolved to exercise 7.1.3-3. | (observed) |
| [`err4f2.textxt:78`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-78) 4f2.80 line 6 (09.03.19) | bug | 2009-03-19 | v4f2:7.2.1.1:ans-25 | math | Answer 25: the extremal p is characterised by 2^{floor(lg p)+1} - p = ceil(2^t/3), not p = ceil(2^t/3). | (observed) |
| [`err4f2.textxt:79`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-79) 4f2.80 last line of answer 25 (05.09.17) | amendment | 2005-09-17 | v4f2:7.2.1.1:ans-25 | bibliography | Answer 25 extended: the analogous bound ceil(m^t/(m^2-1)) for modular m-ary Gray codes, also for reflected ones when m is even, with van Zanten and Suparta (2003) references. | (observed) |
| [`err4f2.textxt:80`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-80) 4f2.81 line 3 of answer 30 (07.03.23) | bug | 2007-03-23 | v4f2:7.2.1.1:ans-30 | math | Answer 30 (in-place Gray permutation of an array): subscript b_{j+l+1} corrected to b_{j+2^l}. | (observed) |
| [`err4f2.textxt:81`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-81) 4f2.81 in answer 30 (05.05.19) | amendment | 2005-05-19 | v4f2:7.2.1.1:ans-30 | notation | Answer 30: AND written with the bitwise operator in lines 11 and 13, and placeholder 7.1-00 resolved to 7.1.3-79. | (observed) |
| [`err4f2.textxt:82`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-82) 4f2.81 in step Q2 of answer 30 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.1:ans-30 | algorithm | Step Q2 of answer 30's algorithm restated as a while loop. | (observed) |
| [`err4f2.textxt:83`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-83) 4f2.81 or 82, line 1 of answer 34 (06.01.22) | bug | 2006-01-22 | v4f2:7.2.1.1:ans-34 | math | Answer 34 (Paley functions via Rademacher functions): the factor r_{j+1}^{b_j} gains its argument (x). | (observed) |
| [`err4f2.textxt:84`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-84) 4f2.82, line 6 of answer 35 (07.04.03) | amendment | 2007-04-03 | v4f2:7.2.1.1:ans-35 | wording | Answer 35 (Paley matrix): "Kronecker product" becomes "direct product". | (observed) |
| [`err4f2.textxt:85`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-85) 4f2.82 in answer 36 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-36 | notation | The Walsh-transform algorithm in answer 36 has steps renamed W1-W3 to T1-T3. | (observed) |
| [`err4f2.textxt:86`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-86) 4f2.82, line 3 of answer 37 (09.03.23) | bug | 2009-03-23 | v4f2:7.2.1.1:ans-37 | math | Answer 37 (sign changes of Walsh functions): denominator 2^e corrected to 2^{e+1}. | (observed) |
| [`err4f2.textxt:87`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-87) 4f2.82 line 1 of answer 39 (06.01.22) | bug | 2006-01-22 | v4f2:7.2.1.1:ans-39 | typo | Answer 39 (Sylvester's orthogonal matrices): first paragraph labelled (a). | (observed) |
| [`err4f2.textxt:88`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-88) 4f2.82 line 4 of answer 39 (09.04.13) | bug | 2009-04-13 | v4f2:7.2.1.1:ans-39 | math | Answer 39: a sum of indices and of p-values corrected to XORs, (j XOR j')(p(j) XOR p(j')). | (observed) |
| [`err4f2.textxt:89`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-89) 4f2.83 line 5 (05.05.02) | amendment | 2005-05-02 | v4f2:7.2.1.1:ans-39 | bibliography | Answer 39 adds a 2005 erratum to Baez's octonions survey and Conway and Smith's On Quaternions and Octonions (2003). | (observed) |
| [`err4f2.textxt:90`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-90) 4f2.84 replacement for answers 44--48 (09.03.26) | amendment | 2009-03-26 | v4f2:7.2.1.1:ans-44 | new-text | Answers 44-48 replaced to match the new exercises: matchings from Gray cycles, the Feder-Subi construction and its count, Information Processing Letters 109 (2009), and the bounds n/(4e) <~ d(n)^{1/2^n} <~ n/e. | (observed) |
| [`err4f2.textxt:91`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-91) 4f2.85 replacement for answer 51 (05.09.18) | amendment | 2005-09-18 | v4f2:7.2.1.1:ans-51 | new-text | Answer 51 replaced by an explicit proof of Corollary B via Theorem D, with the history of balanced Gray codes (Bakos 1950s, Adam 1968, Pollak, Robinson and Cohn 1981). | (observed) |
| [`err4f2.textxt:92`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-92) 4f2.85 new answer (09.10.23) | amendment | 2009-10-23 | v4f2:7.2.1.1:ans-55 | new-text | New answer 55: any perfect matching of K_{2^n} extends by a matching of the n-cube to a Hamiltonian cycle, in O(2^n) steps (Fink 2007). | (observed) |
| [`err4f2.textxt:93`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-93) 4f2.86 last line of answer 59 (09.04.13) | bug | 2009-04-13 | v4f2:7.2.1.1:ans-59 | math | Answer 59 (nonlocal Gray cycles): the four-element window is v_k..v_{k+3}, not v_{k-1}..v_{k+2}. | (observed) |
| [`err4f2.textxt:94`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-94) 4f2.87 in answer 64 (10.02.28) | bug | 2010-02-28 | v4f2:7.2.1.1:ans-64 | math | Answer 64 (Goddyn-Gvozdjak Gray streams): the bound is expressed in N rather than m+n, with epsilon < 1 + [N = m+n]. | (observed) |
| [`err4f2.textxt:95`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-95) 4f2.88 first line of answer 67 (09.04.13) | bug | 2009-04-13 | v4f2:7.2.1.1:ans-67 | math | Answer 67 (maximally changing binary sequences): subscript 2^n - 1 corrected to 2^{n-1} - 1. | (observed) |
| [`err4f2.textxt:96`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-96) 4f2.89 in answer 73 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-73 | notation | Answer 73's monotonic Gray code construction has steps renamed R1-R5 to X1-X5 and S1-S10 to Y1-Y10 (Algorithm S becomes Algorithm Y). | (observed) |
| [`err4f2.textxt:97`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-97) 4f2.89 line 4 of answer 74 (09.04.16) | bug | 2009-04-16 | v4f2:7.2.1.1:ans-74 | math | Answer 74 (Savage-Winkler distances in monotonic Gray codes): estimate 3*2^n/sqrt(2 pi n) corrected to 3*2^{n+1}/sqrt(2 pi n). | (observed) |
| [`err4f2.textxt:98`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-98) 4f2.90 replacement for answer 75 (09.06.02) | amendment | 2009-06-02 | v4f2:7.2.1.1:ans-75 | answer | Answer 75 replaced: all trend-free canonical 5-bit delta sequences give Gray cycles, listed in six lines (two cyclically equivalent). | (observed) |
| [`err4f2.textxt:99`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-99) 4f2.90 line 3 of answer 78 (09.04.25) | bug | 2009-04-25 | v4f2:7.2.1.1:ans-78 | math | Answer 78 (reflected mixed-radix conversion formulas): condition b_j < m_j corrected to b_j < m_j - 1. | (observed) |
| [`err4f2.textxt:100`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-100) 4f2.93 line 6 of answer 87 (09.06.02) | bug | 2009-06-02 | v4f2:7.2.1.1:ans-87 | math | Answer 87 (infinite Gray code on integer n-tuples): the boustrophedon product term is reversed (superscript R). | (observed) |
| [`err4f2.textxt:101`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-101) 4f2.93 and 94, in answer 91 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-91 | notation | The loopless zigzag-tuple algorithm in answer 91 has steps renamed Q1-Q7 to U1-U7. | (observed) |
| [`err4f2.textxt:102`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-102) 4f2.95 last line of answer 95 (05.11.05) | bug | 2005-11-05 | v4f2:7.2.1.1:ans-95 | wording | Answer 95 (interleaved periodic sequences): "extra bits" becomes "extra digits". | (observed) |
| [`err4f2.textxt:103`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-103) 4f2.95 replacement for lines 1--3 of answer 96 (05.06.17) | amendment | 2005-06-17 | v4f2:7.2.1.1:ans-96 | answer | Answer 96(a) rewritten: recurrences for the numbers of R, D and S coroutines, solved as S_n = 2^{floor(lg n)-1}, D_n = S_n - 1, R_n = n - 2S_n, totalling n - 1. | (observed) |
| [`err4f2.textxt:104`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-104) 4f2.95 in second paragraph of answer 96 (05.11.05) | improvement | 2005-11-05 | v4f2:7.2.1.1:ans-96 | math | Answer 96, second paragraph: the run (x')^n is qualified by x' < r. | (observed) |
| [`err4f2.textxt:105`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-105) 4f2.95 replacement for last paragraph of answer 96 (05.11.05) | bug | 2005-11-05 | v4f2:7.2.1.1:ans-96 | math | Answer 96's last paragraph replaced: no exceptions arise at the end of a run x^n or just after it, so the worst case is 2 floor(lg n) + 2 nu(n) - 3 coroutine activations in all. | (observed) |
| [`err4f2.textxt:106`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-106) 4f2.95 lines 5--8 of answer 97 (09.06.02) | bug | 2009-06-02 | v4f2:7.2.1.1:ans-97 | math | Answer 97 (binary de Bruijn cycles from R and D): partial sums Sigma(k...) corrected to Sigma f_n(k...). | (observed) |
| [`err4f2.textxt:107`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-107) 4f2.96 line 8 of answer 98 (09.06.02) | bug | 2009-06-02 | v4f2:7.2.1.1:ans-98 | math | Answer 98: the periodicity of Sigma f_n is a congruence, not an equality. | (observed) |
| [`err4f2.textxt:108`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-108) 4f2.96 line 11 of answer 98 (06.01.22) | bug | 2006-01-22 | v4f2:7.2.1.1:ans-98 | math | Answer 98: Sigma c_n(k-2) corrected to a double sum. | (observed) |
| [`err4f2.textxt:109`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-109) 4f2.96 replacement for last two lines of answer 98 (09.06.02) | bug | 2009-06-02 | v4f2:7.2.1.1:ans-98 | math | Answer 98's closing remark replaced by an explicit formula for S(k) in terms of the binary gaps of k. | (observed) |
| [`err4f2.textxt:110`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-110) 4f2.98 in answer 106 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.1:ans-106 | notation | The decreasing-order prime/preprime algorithm in answer 106 has steps renamed B1-B5 to E1-E5. | (observed) |
| [`err4f2.textxt:111`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-111) 4f2.99 line 10 of answer 110 (05.04.06) | amendment | 2005-04-06 | v4f2:7.2.1.1:ans-110 | history | Answer 110 (ourotoruses): credit is to Antal Ivanyi and Zoltan Toth jointly. | (observed) |
| [`err4f2.textxt:112`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-112) 4f2.100 end of answer 111 (07.09.08) | amendment | 2007-09-08 | v4f2:7.2.1.1:ans-111 | cross-ref | Answer 111 (inserting + and - into 123456789 to make 100) adds a cross-reference to exercise 7.2.1.6-122. | (observed) |
| [`err4f2.textxt:10`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-10) 4f2.2 in the running headline {(also on pages 4, 6, 8, \dots!)} (08.01.29) | bug | 2008-01-29 | v4f2:p2 | typo | Even-page running headlines of the fascicle gain the fascicle tag "(F2)". | (provisional) |
| [`err4f2.textxt:11`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-11) 4f2.3 {(and throughout the fascicle!)} (08.04.04) | bug | 2008-04-04 | v4f2:7.2.1.1:fig-10 | figure | Every figure number in the fascicle is raised by 20, so Fig. 10 becomes Fig. 30. | (observed) |
| [`err4f2.textxt:12`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-12) 4f2.4 line 16 (06.10.18) | amendment | 2006-10-18 | v4f2:p4:l16 | cross-ref | The placeholder reference "7.1-00" (on computing the inverse Gray function) is resolved to exercise 7.1.3-117. | (observed) |
| [`err4f2.textxt:13`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-13) 4f2.4 replacement for {\eq(12)} (09.03.11) | improvement | 2009-03-11 | v4f2:7.2.1.1:eq-12 | notation | Eq. (12) for the reflected Gray code Gamma_n^R is restated as Gamma_n XOR 1 followed by n-1 zeros, with the short form 10^{n-1}. | (observed) |
| [`err4f2.textxt:14`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-14) 4f2.5, just before the footnote (09.03.11) | improvement | 2009-03-11 | v4f2:p5 | notation | Adds a bracketed remark distinguishing the repetition exponent in (1^{j+1})_2 from the power 2^{j+1} in the same formula. | (observed) |
| [`err4f2.textxt:15`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-15) 4f2.6 line 4 (06.10.18) | amendment | 2006-10-18 | v4f2:p6:l4 | cross-ref | Placeholder reference to the ruler function, 7.1-(00), resolved to equation 7.1.3-(44). | (observed) |
| [`err4f2.textxt:16`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-16) 4f2.8 in {\eq(17)} (09.04.19) | amendment | 2009-04-19 | v4f2:7.2.1.1:eq-17 | notation | In the Walsh-function formula (17) the binary expansion of k is written as an unbounded (...b2b1b0)_2 instead of n bits. | (observed) |
| [`err4f2.textxt:17`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-17) 4f2.9 line $-7$ (06.10.18) | amendment | 2006-10-18 | v4f2:p9:l-7 | cross-ref | The reference to bit tricks learned in "Section 7.1" is narrowed to Section 7.1.3. | (observed) |
| [`err4f2.textxt:18`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-18) 4f2.11 in step W1 (06.10.18) | amendment | 2006-10-18 | v4f2:p11 | notation | In step W1 of the five-letter word-swap procedure (steps W1-W4, no algorithm heading in the draft) AND is written with the bitwise operator, and the placeholder 7.1-(00) becomes 7.1.3-(90). | (observed) |
| [`err4f2.textxt:19`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-19) 4f2.11 lines 1--2 of step W2 (05.05.19) | amendment | 2005-05-19 | v4f2:p11 | notation | Step W2's five masks m_0..m_4 are written out in full with the bitwise AND operator. | (observed) |
| [`err4f2.textxt:20`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-20) 4f2.12 replacement for {\eq(23)} (05.04.23) | improvement | 2005-04-23 | v4f2:7.2.1.1:eq-23 | typo | Display (23), the 21 words produced by the record-setting pair ducks/piney, is reset with punctuation and alignment; the words are unchanged from the draft. | (observed) |
| [`err4f2.textxt:21`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-21) 4f2.13 line $-7$ (09.03.26) | amendment | 2009-03-26 | v4f2:p13:l-7 | cross-ref | Reference to the exercise on the unknown exact number of Gray cycles changes from 45 to 47, following the renumbering by entry 38. | (observed) |
| [`err4f2.textxt:22`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-22) 4f2.15 line $-12$ (08.09.05) | bug | 2008-09-05 | v4f2:p15:l-12 | math | In the definition of an n-bit Gray path the adjacency condition ranges over k < 2^n - 1, not k < 2^n (a path, not a cycle). | (observed) |
| [`err4f2.textxt:23`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-23) 4f2.18 line $-6$ (09.04.19) | improvement | 2009-04-19 | v4f2:p18:l-6 | wording | with coordinates becomes "with integer components" in the opening of the nonbinary Gray codes discussion. | (observed) |
| [`err4f2.textxt:24`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-24) 4f2.19 line 4 (09.04.25) | improvement | 2009-04-25 | v4f2:p19:l4 | wording | coordinate becomes "component" (decimal odometer analogy of the reflected Gray code). | (observed) |
| [`err4f2.textxt:25`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-25) 4f2.20 line 7 (09.04.25) | improvement | 2009-04-25 | v4f2:p20:l7 | wording | coordinate becomes "component" in the introduction to Algorithm H and its focus pointers. | (observed) |
| [`err4f2.textxt:26`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-26) 4f2.20 bottom line (05.04.17) | bug | 2005-04-17 | v4f2:p20:l-1 | math | In the subforest discussion, x_j counts nodes selected in the jth tree, not the jth forest. | (observed) |
| [`err4f2.textxt:27`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-27) 4f2.23 in Table 1 (09.03.02) | bug | 2009-03-02 | v4f2:7.2.1.1:table-1 | table | Table 1 (the smallest suitable shift-register parameters (s,t) for each n): the entry for n = 22 lists only 1, not 1,7. | (observed) |
| [`err4f2.textxt:28`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-28) 4f2.24 line $-10$ (09.04.25) | improvement | 2009-04-25 | v4f2:p24:l-10 | wording | The two cycles consumed by separate coroutines in the recursive de Bruijn construction "may be" identical rather than "are". | (observed) |
| [`err4f2.textxt:29`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-29) 4f2.25 line 12 (09.04.19) | bug | 2009-04-19 | v4f2:7.2.1.1:alg-D | algorithm | In the commentary on Algorithm D a reference to step D6 should be to step D5. | (observed) |
| [`err4f2.textxt:30`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-30) 4f2.26 line 9 (10.10.08) | amendment | 2010-10-08 | v4f2:p26:l9 | bibliography | The 1958 citation for the basic result on prime strings gains its series number "(2)". | (observed) |
| [`err4f2.textxt:31`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-31) 4f2.28 line 2 of exercise 1 (09.04.25) | improvement | 2009-04-25 | v4f2:7.2.1.1:ex-1 | wording | Exercise 1: "coordinate" becomes "component". | (observed) |
| [`err4f2.textxt:32`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-32) 4f2.29 line 2 of exercise 16 (09.04.25) | improvement | 2009-04-25 | v4f2:7.2.1.1:ex-16 | wording | Exercise 16 (no loopless lexicographic binary generation): "coordinates" becomes "components". | (observed) |
| [`err4f2.textxt:33`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-33) 4f2.29 last line of exercise 17 (09.04.25) | improvement | 2009-04-25 | v4f2:7.2.1.1:ex-17 | wording | Exercise 17 (Karnaugh map): "changes" made precise as "position changes". | (observed) |
| [`err4f2.textxt:34`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-34) 4f2.30 line 1 (07.07.05) | amendment | 2007-07-05 | v4f2:7.2.1.1:ex-19 | exercise | Exercise 19 (the octacode) is re-rated from 21 to 23. | (observed) |
| [`err4f2.textxt:35`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-35) 4f2.30 line 3 (07.07.05) | improvement | 2007-07-05 | v4f2:7.2.1.1:ex-19 | exercise | Exercise 19(a) now says the sum is of a polynomial in z_0..z_3, summed over the 256 polynomials. | (observed) |
| [`err4f2.textxt:36`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-36) 4f2.31 replacement for line 4 of exercise 29 (09.03.23) | bug | 2009-03-23 | v4f2:7.2.1.1:ex-29 | math | Exercise 29 (average numerical error of Gray-coded transmission): the averaged quantity is corrected to \|g^{-1}(g(k) XOR p) - k\| over 0 <= k < 2^n, normalised by 2^n. | (observed) |
| [`err4f2.textxt:37`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-37) 4f2.32 line 2 of exercise 40 (09.03.02) | amendment | 2009-03-02 | v4f2:7.2.1.1:ex-40 | notation | Exercise 40's alternative masks for step W2 use z (not x) and the bitwise AND operator. | (observed) |
| [`err4f2.textxt:38`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-38) 4f2.33 replacement for exercises 44--48 (09.03.26) | amendment | 2009-03-26 | v4f2:7.2.1.1:ex-44 | new-exercise | Exercises 44-48 replaced: d(n) bounded by matchings of the n-cube; the Feder-Subi (2009) construction of many Gray cycles in the (4r+2)-cube; its extension to (kr+2)-cubes; asymptotics of d(n)^{1/2^n}, the last as a research problem rated HM48. | (observed) |
| [`err4f2.textxt:39`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-39) 4f2.33 line 1 of exercise 51 (08.10.11) | improvement | 2008-10-11 | v4f2:7.2.1.1:ex-51 | exercise | Exercise 51 (completing the proof of Corollary B) gains the title "Balanced Gray cycles". | (observed) |
| [`err4f2.textxt:40`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-40) 4f2.33 new rating for exercise 55 (07.08.28) | amendment | 2007-08-28 | v4f2:7.2.1.1:ex-55 | exercise | Exercise 55 (Ruskey and Savage's question on extending matchings of the n-cube to Gray cycles) is re-rated from 47 to 35; new answer 55 (entry 92) cites Fink (2007). | (observed) |
| [`err4f2.textxt:41`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-41) 4f2.36 in exercise 85 (07.02.02) | amendment | 2007-02-02 | v4f2:7.2.1.1:ex-85 | notation | Exercise 85 (Richards' product of string sequences): the product symbol becomes Knuth's boustrophedon-product sign; answers 85-87 change with it. | (observed) |
| [`err4f2.textxt:42`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-42) 4f2.37 replacement for lines 1--4 of exercise 96 (10.01.19) | amendment | 2010-01-19 | v4f2:7.2.1.1:ex-96 | exercise | Exercise 96 restated: coroutines R, D and S build a de Bruijn cycle with S as base case n = 2 and D for even n > 2; part (a) asks how many coroutines of each type; re-rated M28. | (observed) |
| [`err4f2.textxt:43`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f2-textxt-43) 4f2.38 in exercise 107 (09.04.25) | amendment | 2009-04-25 | v4f2:7.2.1.1:ex-107 | exercise | Exercise 107 asks for Algorithm F's running time for fixed m as n grows. | (observed) |

← [§7.2.1 Generating basic combinatorial patterns](@works/v4f2/7.2.1/) · [v4f2 contents](@works/v4f2/#contents) · [§7.2.1.2 Generating all permutations](@works/v4f2/7.2.1.2/) →
