# §7.2.1.2 Generating all permutations · v4f2

> Section 7.2.1.2, Generating all permutations, in Volume 4, Fascicle 2 (v4f2) of The Art of Computer Programming: 9 algorithms, 2 theorems, 8 figures, 112 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 2, §7.2.1.2, pp. 39-75. Inventory record v4f2:7.2.1.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/

- **Record**: `v4f2:7.2.1.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f2/7.2.1.2.toml))
- **Pages**: pp. 39–75
- **Exercises**: pp. 64–75
- **Answers**: pp. 101–121
- **Edition**: v4f2 printed fascicle 2005 (err4f2 page keys; errata to 2010)
- **Parent**: v4f2 [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1/)
- **Incorporated into**: v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f2 rows mark changes 'Volume 4A only'
- **Drafted in**: pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f2-textxt); [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz); [`research/inventory/v4f2-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/data/page-zones.tsv); [`research/inventory/v4f2-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f2-printed-units/data/item-alignment.tsv)

Printed v4f2 Generating all permutations: located through the pf2b draft (pf2b zeroth printing (revision 12), 10 Dec 2004) with page offsets measured by err4f2 anchors (text +38, answers +63; 16+39 exact anchors, 0 divergence). 69 err4f2 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. The first printing had a 113th exercise and answer only through later errata: err4f2.textxt:67 replaces exercise 112 and makes the old 112 into 113; draft numbering holds for 1-112.

Same section number in other works: pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/), v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 40 | Adjacent interchanges  | draft pf2b p.2; zone offset +38 (observed zone 7.2.1.2:text) |
| 44 | Alphametics  | draft pf2b p.6; zone offset +38 (observed zone 7.2.1.2:text) |
| 46 | A general framework  | draft pf2b p.8; zone offset +38 (observed zone 7.2.1.2:text) |
| 48 | Using the general framework  | draft pf2b p.10; zone offset +38 (observed zone 7.2.1.2:text) |
| 51 | Bypassing unwanted blocks  | draft pf2b p.13; zone offset +38 (observed zone 7.2.1.2:text) |
| 55 | ‡ Dual methods (starred)  | draft pf2b p.17; zone offset +38 (observed zone 7.2.1.2:text) |
| 57 | ‡ Ehrlich's swap method (starred)  | draft pf2b p.19; zone offset +38 (observed zone 7.2.1.2:text) |
| 58 | ‡ Using fewer generators (starred)  | draft pf2b p.20; zone offset +38 (observed zone 7.2.1.2:text) |
| 59 | Faster, faster  | draft pf2b p.21; zone offset +38 (observed zone 7.2.1.2:text) |
| 62 | Topological sorting  | draft pf2b p.24; zone offset +38 (observed zone 7.2.1.2:text) |
| 64 | Think twice before you permute  | draft pf2b p.26; zone offset +38 (observed zone 7.2.1.2:text) |
| 64 | Exercises  | draft pf2b p.26; zone offset +38 (observed zone 7.2.1.2:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-L) | Lexicographic permutation generation | 39 | L1–L4 (4 steps) | (observed) | draft pf2b:7.2.1.2:alg-L p.1; errata err4f2.textxt:45 |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-P) | Plain changes | 42 | P1–P7 (7 steps) | (provisional) | draft pf2b:7.2.1.2:alg-P p.4; zone offset +38 (observed zone 7.2.1.2:text) |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-T) | Plain change transitions | 43 | T1–T5 (5 steps) | (observed) | draft pf2b:7.2.1.2:alg-T p.5; errata err4f2.textxt:48 |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-G) | General permutation generator | 49 | G1–G4 (4 steps) | (observed) | draft pf2b:7.2.1.2:alg-G p.11; errata err4f2.textxt:49, err4f2.textxt:50 |
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-X) | Lexicographic permutations with restricted prefixes | 54 | X1–X6 (6 steps) | (provisional) | draft pf2b:7.2.1.2:alg-X p.16; zone offset +38 (observed zone 7.2.1.2:text) |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-H) | Dual permutation generator | 55 | H1–H4 (4 steps) | (provisional) | draft pf2b:7.2.1.2:alg-H p.17; zone offset +38 (observed zone 7.2.1.2:text) |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-C) | Permutation generation by cyclic shifts | 56 | C1–C4 (4 steps) | (provisional) | draft pf2b:7.2.1.2:alg-C p.18; zone offset +38 (observed zone 7.2.1.2:text) |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-E) | Ehrlich swaps | 57 | E1–E5 (5 steps) | (observed) | draft pf2b:7.2.1.2:alg-E p.19; errata err4f2.textxt:52, err4f2.textxt:53 |
| [Algorithm V](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#alg-V) | All topological sorts | 63 | V1–V5 (5 steps) | (observed) | draft pf2b:7.2.1.2:alg-V p.25; errata err4f2.textxt:56 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Lemma S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#lemma-S) | – | 47 | (provisional) | draft pf2b:7.2.1.2:lemma-S p.9; zone offset +38 (observed zone 7.2.1.2:text) |
| [Theorem R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#thm-R) | – | 58 | (provisional) | draft pf2b:7.2.1.2:thm-R p.20; zone offset +38 (observed zone 7.2.1.2:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 18](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-18) | – | 43 | (provisional) | draft pf2b:7.2.1.2:fig-18 p.5; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 19](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-19) | – | 49 | (provisional) | draft pf2b:7.2.1.2:fig-19 p.11; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-20) | – | 52 | (provisional) | draft pf2b:7.2.1.2:fig-20 p.14; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-21) | – | 54 | (provisional) | draft pf2b:7.2.1.2:fig-21 p.16; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-22) | – | 59 | (provisional) | draft pf2b:7.2.1.2:fig-22 p.21; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 23](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-23) | – | 69 | (provisional) | draft pf2b:7.2.1.2:fig-23 p.31; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-24) | – | 70 | (provisional) | draft pf2b:7.2.1.2:fig-24 p.32; zone offset +38 (observed zone 7.2.1.2:text) |
| [Fig. 25](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/#fig-25) | – | 72 | (provisional) | draft pf2b:7.2.1.2:fig-25 p.34; zone offset +38 (observed zone 7.2.1.2:text) |

## Exercises

- **Count**: unknown
- **Ranges**: 1-112

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.2C (Permutation generation by cyclic shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2c/), [Algorithm 7.2.1.2E (Ehrlich swaps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2e/), [Algorithm 7.2.1.2G (General permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2g/), [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2h/), [Algorithm 7.2.1.2L (Lexicographic permutation generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2l/), [Algorithm 7.2.1.2P (Plain changes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2p/), [Algorithm 7.2.1.2T (Plain change transitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2t/), [Algorithm 7.2.1.2V (All topological sorts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2v/), [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2x/), [Alphametic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/alphametic/), [Cayley graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/cayley-graph/), [Plain changes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/plain-changes/), [Sims table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sims-table/), [Universal cycle of permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/universal-cycle-of-permutations/), [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/)
- **Uses**: [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/knights-tour/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | exercise 7.2.1.2-20 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2C |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2L |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | algorithm 7.2.1.2P |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) | section 7.2.1.2 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.2L |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.2P |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.2-100 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.2 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | algorithm 7.2.1.2X |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.2L |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.2X |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | algorithm 7.2.1.2V |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | algorithm 7.2.1.2V |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.2 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | algorithm 7.2.1.2P |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | section 7.2.1.2 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f2.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-113) 4f2.101 in step L2.2$@'$ of answer 1 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:ans-1 | algorithm | Step L2.2' of the streamlined Algorithm L in answer 1 restated as a while loop. | (observed) |
| [`err4f2.textxt:114`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-114) 4f2.101 line 13 of answer 1 (05.02.03) | bug | 2005-02-03 | v4f2:7.2.1.2:ans-1 | math | Answer 1: the reversed segment is a_{j+2}..a_{n-1}, not a_{j+1}..a_{n-1}. | (observed) |
| [`err4f2.textxt:115`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-115) 4f2.101 in step L4.1$'$ of answer 1 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:ans-1 | algorithm | Step L4.1' of answer 1 restated as a while loop. | (observed) |
| [`err4f2.textxt:116`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-116) 4f2.101 in answer 2 (10.01.30) | improvement | 2010-01-30 | v4f2:7.2.1.2:ans-2 | notation | The reverse-colex variant of Algorithm L in answer 2 has steps renamed L1-L4 to M1-M4. | (observed) |
| [`err4f2.textxt:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-117) 4f2.101 line 4 of answer 3 (05.12.31) | amendment | 2005-12-31 | v4f2:7.2.1.2:ans-3 | history | Answer 3 (ranking permutations): Sarngadeva is credited alongside Narayana. | (observed) |
| [`err4f2.textxt:118`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-118) 4f2.102 line 2 of answer 6(b) (05.02.03) | bug | 2005-02-03 | v4f2:7.2.1.2:ans-6 | math | Answer 6(b) (comparisons in Algorithm L on multisets): the Iverson bracket is [n_l > n'_l], not <. | (observed) |
| [`err4f2.textxt:119`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-119) 4f2.102 replacement for line 2 of answer 7 (05.02.03) | bug | 2005-02-03 | v4f2:7.2.1.2:ans-7 | math | Answer 7: line 2's expansion of the mean comparison count is replaced by a corrected series. | (observed) |
| [`err4f2.textxt:120`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-120) 4f2.102 insert a new sentence at the beginning of answer 9 (06.04.06) | amendment | 2006-04-06 | v4f2:7.2.1.2:ans-9 | answer | Answer 9 (r-variations of a multiset) begins by stating its assumptions r > 0 and a_0 < a_1 <= ... <= a_n. | (observed) |
| [`err4f2.textxt:121`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-121) 4f2.103 line 1 of answer 11 (10.01.05) | bug | 2010-01-05 | v4f2:7.2.1.2:ans-11 | math | Answer 11 (step counts of Algorithm P): one count is n! - 1, not n!. | (observed) |
| [`err4f2.textxt:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-122) 4f2.103 in answer 15 (10.01.05) | bug | 2010-01-05 | v4f2:7.2.1.2:ans-15 | math | Answer 15 (Johnson: offset s <= 2 in Algorithm P): b_k becomes b_{n-k}, and the bound k <= m becomes k <= n. | (observed) |
| [`err4f2.textxt:123`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-123) 4f2.103 line 6 of answer 17 (05.08.02) | bug | 2005-08-02 | v4f2:7.2.1.2:ans-17 | math | Answer 17 (Algorithm P with inverses): the direction variable is o_j, not d_j. | (observed) |
| [`err4f2.textxt:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-124) 4f2.104 in step Q3 of answer 17 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:ans-17 | algorithm | Step Q3 of answer 17 restated as a while loop. | (observed) |
| [`err4f2.textxt:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-125) 4f2.104 line 3 of answer 20 (06.09.29) | bug | 2006-09-29 | v4f2:7.2.1.2:ans-20 | math | Answer 20 (signed permutations as n-cube symmetries): 2n+1 operations, not 2n-1. | (observed) |
| [`err4f2.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-126) 4f2.104 in answer 22 (10.01.05) | amendment | 2010-01-05 | v4f2:7.2.1.2:ans-22 | math | Answer 22 (radix b versus b+1 alphametics): the counterexample becomes X + X = XY. | (observed) |
| [`err4f2.textxt:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-127) 4f2.105 new sentence for end of answer 27 (09.11.29) | amendment | 2009-11-29 | v4f2:7.2.1.2:ans-27 | new-text | Answer 27 (five-letter pure additive alphametics) adds two further examples credited to Brown, Szabo and Trowbridge. | (observed) |
| [`err4f2.textxt:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-128) 4f2.105 new paragraph for answer 31 (10.10.02) | amendment | 2010-10-02 | v4f2:7.2.1.2:ans-31 | new-text | Answer 31 gains part (b), solved by Algorithm X; Volume 4A only. | (observed) |
| [`err4f2.textxt:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-129) 4f2.106 in answer 33 (10.01.05) | bug | 2010-01-05 | v4f2:7.2.1.2:ans-33 | math | Answer 33 (Dudeney-style representations below 150): two values corrected. | (observed) |
| [`err4f2.textxt:130`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-130) 4f2.106 line 1 of answer 34 (10.10.20) | amendment | 2010-10-20 | v4f2:7.2.1.2:ans-34 | answer | Answer 34 (EVEN + ODD + PRIME): the doubly true sum is shown term by term. | (observed) |
| [`err4f2.textxt:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-131) 4f2.106 in answer 36 (10.10.20) | bug | 2010-10-20 | v4f2:7.2.1.2:ans-36 | math | Answer 36 (Sims table for 4x4 tic-tac-toe automorphisms): two cycle notations corrected. | (observed) |
| [`err4f2.textxt:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-132) 4f2.106 in answer 37 (10.10.20) | bug | 2010-10-20 | v4f2:7.2.1.2:ans-37 | math | Answer 37 (number of Sims tables usable with Algorithms G and H): count corrected to k!^k ways and A_n restated as a product with A_10 ~ 1.148 x 10^170. | (observed) |
| [`err4f2.textxt:133`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-133) 4f2.107 line 4 of answer 43 (05.11.06) | bug | 2005-11-06 | v4f2:7.2.1.2:ans-43 | math | Answer 43 (Sims table of short cycles): the missing definitions of alpha(k,1) and alpha(k,j) are supplied. | (observed) |
| [`err4f2.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-134) 4f2.107 line 2 of answer 45 (09.10.16) | bug | 2009-10-16 | v4f2:7.2.1.2:ans-45 | math | Answer 45(b): the permutation visited by Algorithm X for the revised indices is 273914568. | (observed) |
| [`err4f2.textxt:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-135) 4f2.109 line 7 of answer 55 (10.03.22) | bug | 2010-03-22 | v4f2:7.2.1.2:ans-55 | math | Answer 55 (factorial ruler function, validity of Algorithm E): subscript (n+1)!-1-n corrected to (n+1)!-1-n!. | (observed) |
| [`err4f2.textxt:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-136) 4f2.109 line 1 of answer 60 (06.02.26) | improvement | 2006-02-26 | v4f2:7.2.1.2:ans-60 | typo | Answer 60 (Gray cycles for permutations) is labelled "(a, b)". | (observed) |
| [`err4f2.textxt:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-137) 4f2.111 bottom line of answer 68 (08.06.29) | bug | 2008-06-29 | v4f2:7.2.1.2:ans-68 | bibliography | Answer 68 (Kompel'makher-Liskovets): page range 17-25 corrected to 17-21. | (observed) |
| [`err4f2.textxt:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-138) 4f2.111 in leftmost column of the display (09.09.05) | bug | 2009-09-05 | v4f2:7.2.1.2:ans-69 | math | Answer 69: one permutation in the left column of the display is 15432, not 15342. | (observed) |
| [`err4f2.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-139) 4f2.111 replacement for bottom line of answer 69 (09.10.22) | amendment | 2009-10-22 | v4f2:7.2.1.2:ans-69 | bibliography | Answer 69's closing reference is replaced by Discrete Mathematics 309 (2009). | (observed) |
| [`err4f2.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-140) 4f2.112 lines 9--13 of answer 73 (08.10.11) | bug | 2008-10-11 | v4f2:7.2.1.2:ans-73 | math | Answer 73 (Theorem R's hypotheses): the argument is redone with induced permutations alpha-hat and beta-hat on the vertex set, whose cycle counts give the odd-cycle conclusion. | (observed) |
| [`err4f2.textxt:141`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-141) 4f2.112 replacement for lines 4--10 of answer 74 (08.10.11) | bug | 2008-10-11 | v4f2:7.2.1.2:ans-74 | math | Answer 74 (Rankin's criterion): lines 4-10 replaced by a corrected argument with gamma-hat = alpha-hat beta-hat^-, ending in the coprimality condition. | (observed) |
| [`err4f2.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-142) 4f2.112 line $-1$ (08.03.24) | improvement | 2008-03-24 | v4f2:7.2.1.2:ans-75 | typo | Answer 75: Erdős is spelled with an umlaut, as in the cited paper. | (observed) |
| [`err4f2.textxt:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-143) 4f2.113 last line of answer 75 (08.10.11) | amendment | 2008-10-11 | v4f2:7.2.1.2:ans-75 | notation | Answer 75: the directed torus is written with oriented-cycle symbols. | (observed) |
| [`err4f2.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-144) 4f2.113 last line of answer 76 (05.02.17) | bug | 2005-02-17 | v4f2:7.2.1.2:ans-76 | math | Answer 76 (toroidal knight's tours): summation range k = 1..d-1 corrected to k = 0..d. | (observed) |
| [`err4f2.textxt:145`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-145) 4f2.114 new sentence appended to answer 79 (08.02.03) | amendment | 2008-02-03 | v4f2:7.2.1.2:ans-79 | cross-ref | Answer 79 (MMIX nybble swap for (45)) adds a pointer to the similar code 7.1.3-(69). | (observed) |
| [`err4f2.textxt:146`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-146) 4f2.114 first line of answer 81 (10.03.22) | improvement | 2010-03-22 | v4f2:7.2.1.2:ans-81 | program | Answer 81's MMIX program: the first line's register declaration is dropped, leaving just k. | (observed) |
| [`err4f2.textxt:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-147) 4f2.116 line 3 (06.12.02) | bug | 2006-12-02 | v4f2:7.2.1.2:ans-89 | math | Answer 89 (Peczarski's estimate on topological sorts): strict inequality j > 1. | (observed) |
| [`err4f2.textxt:148`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-148) 4f2.116 line 8 (06.02.26) | bug | 2006-02-26 | v4f2:7.2.1.2:ans-89 | typo | Answer 89: malformed summation subscript j+1 corrected to j=1. | (observed) |
| [`err4f2.textxt:149`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-149) 4f2.116 line 9 (06.12.02) | bug | 2006-12-02 | v4f2:7.2.1.2:ans-89 | math | Answer 89: sign of the (-1)^j F_{r+1-j} term corrected from + to -. | (observed) |
| [`err4f2.textxt:150`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-150) 4f2.117 lines 3--5 of answer 100 (05.02.12) | amendment | 2005-02-12 | v4f2:7.2.1.2:ans-100 | new-text | Answer 100: a conjecture is replaced by King's 2006 result that indecomposable permutations can be generated by single transpositions, with adjacent transpositions suggested. | (observed) |
| [`err4f2.textxt:151`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-151) 4f2.118 line 4 of answer 105 (06.03.29) | bug | 2006-03-29 | v4f2:7.2.1.2:ans-105 | typo | Answer 105 (weak orders): closing quotation punctuation fixed. | (observed) |
| [`err4f2.textxt:152`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-152) 4f2.119 line 10 of answer 108 (07.03.21) | bug | 2007-03-21 | v4f2:7.2.1.2:ans-108 | bibliography | Answer 108 (topswops bound): page range 239-241 corrected to 739-741. | (observed) |
| [`err4f2.textxt:153`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-153) 4f2.120 new answer 109 (10.11.11) | amendment | 2010-11-11 | v4f2:7.2.1.2:ans-109 | new-text | New answer 109: Sudborough and Morales (2010) prove a quadratic lower bound 19n^2/128 + O(1) on the topswops function. | (observed) |
| [`err4f2.textxt:154`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-154) 4f2.120 line 5 of answer 111 (06.03.29) | bug | 2006-03-29 | v4f2:7.2.1.2:ans-111 | cross-ref | Answer 111 (universal cycles of permutations): the theorem cited is 2.3.4.2G, not 2.3.4.2D. | (observed) |
| [`err4f2.textxt:155`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-155) 4f2.120 line $-2$ of answer 111 (06.04.21) | bug | 2006-04-21 | v4f2:7.2.1.2:ans-111 | typo | Answer 111: "Eulerian trials" corrected to "Eulerian trails". | (observed) |
| [`err4f2.textxt:156`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-156) 4f2.120 new answer 112 (10.01.25) | amendment | 2010-01-25 | v4f2:7.2.1.2:ans-112 | new-text | New answer 112: Ruskey and Williams's (2010) recursive sigma/rho construction of explicit universal cycles of permutations, with the n = 4 example. | (observed) |
| [`err4f2.textxt:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-157) 4f2.120 and 121, changes to old answer 112 (08.02.03) | amendment | 2008-02-03 | v4f2:7.2.1.2:ans-113 | answer | The old answer 112 becomes answer 113 (counting universal cycles), shortened by two edits. | (observed) |
| [`err4f2.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-44) 4f2.39 and 40 formatting change (05.06.11) | improvement | 2005-06-11 | v4f2:p39 | figure | Page-break change: the opening quotations of 7.2.1.2 move from page 39 to page 40 (affecting index page numbers). | (provisional) |
| [`err4f2.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-45) 4f2.39 or 40, in step L4 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:alg-L | algorithm | Step L4's reversal loop is restated as a while loop. | (observed) |
| [`err4f2.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-46) 4f2.42 bottom line (07.08.26) | improvement | 2007-08-26 | v4f2:p42:l-1 | history | The attribution under the Tintinnalogia quotation gains initials: R. Duckworth and F. Stedman. | (observed) |
| [`err4f2.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-47) 4f2.43 line $-21$ (05.09.17) | improvement | 2005-09-17 | v4f2:p43:l-21 | wording | Algorithm P is viewed from a "musical" standpoint only (dropping "or mathematical"). | (observed) |
| [`err4f2.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-48) 4f2.44 replacement for lines 3--7 (07.10.16) | improvement | 2007-10-16 | v4f2:7.2.1.2:alg-T | algorithm | Steps T3-T5 of Algorithm T (hunt down, offset, hunt up) are rewritten with explicit while loops. | (observed) |
| [`err4f2.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-49) 4f2.49 in step G3 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:alg-G | algorithm | Step G3's carry loop on c_k restated as a while loop. | (observed) |
| [`err4f2.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-50) 4f2.51 in step G2.1 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:alg-G | algorithm | Bypass step G2.1 restated as a while loop. | (observed) |
| [`err4f2.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-51) 4f2.52 line 6 after the illustration (09.04.19) | bug | 2009-04-19 | v4f2:p52:l6 | math | In the tree view of the general permutation generator, the move to a right sibling goes from c_{n-1}..c_{k+1}(j-1) to c_{n-1}..c_{k+1}j (indices shifted by one). | (observed) |
| [`err4f2.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-52) 4f2.57 in step E3 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:alg-E | algorithm | Step E3's carry loop restated as a while loop. | (observed) |
| [`err4f2.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-53) 4f2.57 in step E5 (09.08.10) | improvement | 2009-08-10 | v4f2:7.2.1.2:alg-E | algorithm | Step E5's reversal of b_j..b_k restated as a while loop. | (observed) |
| [`err4f2.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-54) 4f2.61 line 7 of {\eq(45)} (05.05.19) | amendment | 2005-05-19 | v4f2:7.2.1.2:eq-45 | program | MMIX fragment (45): the logical AND is written with the bitwise operator. | (observed) |
| [`err4f2.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-55) 4f2.61 line 6 of {\eq(46)} (05.05.19) | amendment | 2005-05-19 | v4f2:7.2.1.2:eq-46 | program | MMIX fragment (46): the logical OR is written with the bitwise operator. | (observed) |
| [`err4f2.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-56) 4f2.63 line 4 of Algorithm V (10.03.22) | amendment | 2010-03-22 | v4f2:7.2.1.2:alg-V | algorithm | Algorithm V's convention is extended so that both a_0 and the inverse's a'_0 are 0. | (observed) |
| [`err4f2.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-57) 4f2.67 replacement for exercise 31 in Volume 4A (10.01.02) | amendment | 2010-01-02 | v4f2:7.2.1.2:ex-31 | exercise | Exercise 31 (Yoshigahara's fraction puzzle) gains a part (b) on digit strings whose prefixes are divisible by their lengths; Volume 4A only. | (observed) |
| [`err4f2.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-58) 4f2.68 line 2 of exercise 45 (09.10.16) | amendment | 2009-10-16 | v4f2:7.2.1.2:ex-45 | exercise | Exercise 45(b)'s index sequence u_1..u_9 for Algorithm X is replaced by 161800000. | (observed) |
| [`err4f2.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-59) 4f2.70 lines $-3$ and $-2$ (09.10.24) | improvement | 2009-10-24 | v4f2:7.2.1.2:ex-69 | math | Step Z1 of exercise 69's three-involution generator restricts the initial a_j assignments to j >= 1. | (observed) |
| [`err4f2.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-60) 4f2.71 replacement for line 8 (09.10.11) | bug | 2009-10-11 | v4f2:7.2.1.2:ex-69 | math | Step Z2 of exercise 69: the formulas recovering the two elements just swapped by Algorithm P's step P5 exchange their bracketed o_j conditions. | (observed) |
| [`err4f2.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-61) 4f2.71 last line of exercise 69 (09.09.05) | bug | 2009-09-05 | v4f2:7.2.1.2:ex-69 | algorithm | Exercise 69: step Z4 must terminate when A_1..A_n reaches n..1. | (observed) |
| [`err4f2.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-62) 4f2.71 line 2 of exercise 74 (08.10.10) | improvement | 2008-10-10 | v4f2:7.2.1.2:ex-74 | wording | Exercise 74 (Rankin): the Hamiltonian cycle is said to be in the Cayley graph for G. | (observed) |
| [`err4f2.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-63) 4f2.72 line 1 of exercise 75 (08.12.20) | amendment | 2008-12-20 | v4f2:7.2.1.2:ex-75 | exercise | Exercise 75 (directed torus) re-rated from M25 to M26. | (observed) |
| [`err4f2.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-64) 4f2.72 line 1 of exercise 75 (08.10.11) | amendment | 2008-10-11 | v4f2:7.2.1.2:ex-75 | notation | Exercise 75: the directed torus is written with oriented-cycle symbols. | (observed) |
| [`err4f2.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-65) 4f2.72 line 3 of exercise 76 (05.02.17) | improvement | 2005-02-17 | v4f2:7.2.1.2:ex-76 | notation | Exercise 76 (northeasterly knight's tour on a torus): the step relation is a congruence, not an equality. | (observed) |
| [`err4f2.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-66) 4f2.73 line 1 of exercise 89 (10.03.22) | improvement | 2010-03-22 | v4f2:7.2.1.2:ex-89 | cross-ref | Exercise 89 refers to numbers t_j "defined before" (51) rather than "in" (51). | (observed) |
| [`err4f2.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-67) 4f2.75 replacement for exercise 112 (08.02.03) | amendment | 2008-02-03 | v4f2:7.2.1.2:ex-112 | new-exercise | Exercise 112 replaced by Williams's (2007) explicit universal cycles of permutations via Hamiltonian cycles in a two-generator Cayley graph; the old 112 becomes exercise 113 (HM43). | (observed) |

← [§7.2.1.1 Generating all n-tuples](@works/v4f2/7.2.1.1/) · [v4f2 contents](@works/v4f2/#contents)
