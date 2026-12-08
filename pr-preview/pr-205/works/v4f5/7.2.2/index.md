# §7.2.2 Backtrack programming · v4f5

> Section 7.2.2, Backtrack programming, in Volume 4, Fascicle 5 (v4f5) of The Art of Computer Programming: 8 algorithms, 2 theorems, 3 figures, 3 tables, 79 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 5, §7.2.2, pp. 28-61. Inventory record v4f5:7.2.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/

- **Record**: `v4f5:7.2.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f5/7.2.2.toml))
- **Pages**: pp. 28–61
- **Exercises**: pp. 53–61
- **Answers**: pp. 206–223
- **Edition**: v4f5 printed fascicle 2019 (err4f5 page keys; errata closed 2022)
- **Incorporated into**: v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2/) — provisional; Fascicle 5 was folded into Volume 4B (2022); replacement figures in err4f5 already carry v4b names
- **Drafted in**: pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f5.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-err4f5-textxt); [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5b-ps-gz); [`research/inventory/v4f5-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/data/page-zones.tsv); [`research/inventory/v4f5-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/data/item-alignment.tsv)

Printed v4f5 Backtrack programming: located through the pf5b alpha-test draft (11 Sep 2019) with page offsets measured by err4f5 anchors (text +26, answers +170; 7+14 exact anchors, 0 divergence). 40 err4f5 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. pf5b folio 1 is an MPR stub page; 7.2.2 opens on the left-hand page 28 as the draft says it will.

Same section number in other works: pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5b/7.2.2/), v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 30 | Data structures  | draft pf5b p.4; zone offset +26 (observed zone 7.2.2:text) |
| 31 | Walker’s method  | draft pf5b p.5; zone offset +26 (observed zone 7.2.2:text) |
| 32 | Permutations and Langford pairs  | draft pf5b p.6; zone offset +26 (observed zone 7.2.2:text) |
| 34 | Word rectangles  | draft pf5b p.8; zone offset +26 (observed zone 7.2.2:text) |
| 35 | Commafree codes  | draft pf5b p.9; zone offset +26 (observed zone 7.2.2:text) |
| 36 | Dynamic ordering of choices  | draft pf5b p.10; zone offset +26 (observed zone 7.2.2:text) |
| 37 | Sequential allocation redux  | draft pf5b p.11; zone offset +26 (observed zone 7.2.2:text) |
| 39 | Lists for the commafree problem  | draft pf5b p.13; zone offset +26 (observed zone 7.2.2:text) |
| 41 | A general mechanism for doing and undoing  | draft pf5b p.15; zone offset +26 (observed zone 7.2.2:text) |
| 42 | Backtracking through commafree codes  | draft pf5b p.16; zone offset +26 (observed zone 7.2.2:text) |
| 44 | Running time estimates  | draft pf5b p.18; zone offset +26 (observed zone 7.2.2:text) |
| 47 | ‡ Estimating the number of solutions  | draft pf5b p.21; zone offset +26 (observed zone 7.2.2:text) |
| 50 | Factoring the problem  | draft pf5b p.24; zone offset +26 (observed zone 7.2.2:text) |
| 51 | Historical notes  | draft pf5b p.25; zone offset +26 (observed zone 7.2.2:text) |
| 53 | Exercises  | draft pf5b p.27; zone offset +26 (observed zone 7.2.2:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-B) | Basic backtrack | 28 | B1–B5 (5 steps) | (provisional) | draft pf5b:7.2.2:alg-B p.2; zone offset +26 (observed zone 7.2.2:text) |
| [Algorithm B*](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-B-star) | – | 30 | B1*, B2*, B3*, B4*, B5* | (provisional) | draft pf5b:7.2.2:alg-B* p.4; zone offset +26 (observed zone 7.2.2:text) |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-W) | Walker’s backtrack | 31 | W1–W4 (4 steps) | (provisional) | draft pf5b:7.2.2:alg-W p.5; zone offset +26 (observed zone 7.2.2:text) |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-L) | Langford pairs | 33 | L1–L5 (5 steps) | (provisional) | draft pf5b:7.2.2:alg-L p.7; zone offset +26 (observed zone 7.2.2:text) |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-C) | Four-letter commafree codes | 43–44 | C1–C6 (6 steps) | (observed) | draft pf5b:7.2.2:alg-C p.17-18; errata err4f5.textxt:27 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-E) | Estimated cost of backtrack | 47 | E1–E5 (5 steps) | (provisional) | draft pf5b:7.2.2:alg-E p.21; zone offset +26 (observed zone 7.2.2:text) |
| [Algorithm O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-O) | – (in the answers) | 211 | O1–O5 (5 steps) | (provisional) | draft pf5b:7.2.2:alg-O p.41; zone offset +170 (observed zone 7.2.2:answers) |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#alg-R) | – (in the answers) | 222 | R1–R6 (6 steps) | (provisional) | draft pf5b:7.2.2:alg-R p.52; zone offset +170 (observed zone 7.2.2:answers) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#thm-E) | – | 46 | (provisional) | draft pf5b:7.2.2:thm-E p.20; zone offset +26 (observed zone 7.2.2:text) |
| [Corollary E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#cor-E) | – | 46 | (provisional) | draft pf5b:7.2.2:cor-E p.20; zone offset +26 (observed zone 7.2.2:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#fig-68) | – | 30 | (provisional) | draft pf5b:7.2.2:fig-68 p.4; zone offset +26 (observed zone 7.2.2:text) |
| [Fig. 69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#fig-69) | – | 45 | (provisional) | draft pf5b:7.2.2:fig-69 p.19; zone offset +26 (observed zone 7.2.2:text) |
| [Fig. 70](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#fig-70) | – | 49 | (provisional) | draft pf5b:7.2.2:fig-70 p.23; zone offset +26 (observed zone 7.2.2:text) |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#table-1) | – | 40 | (provisional) | draft pf5b:7.2.2:table-1 p.14; zone offset +26 (observed zone 7.2.2:text) |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#table-2) | – | 41 | (provisional) | draft pf5b:7.2.2:table-2 p.15; zone offset +26 (observed zone 7.2.2:text) |
| [Table 666](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/#table-666) | – | 59 | (observed) | draft pf5b:7.2.2:table-666 p.33; errata err4f5.textxt:38 |

## Exercises

- **Count**: unknown
- **Ranges**: 1-79

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2b/), [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/backtracking/), [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2c/), [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2e/), [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2l/), [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2w/), [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/backtrack-cost-estimation/), [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/backtrack-tree/), [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/commafree-code/), [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dynamic-variable-ordering/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/n-queens-problem/), [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/reversible-memory-stack/), [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2e/), [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/word-rectangle/)
- **Uses**: [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/langford-pairs/), [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/polyomino/), [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/depth-first-search/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/) | section 7.2.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | algorithm 7.2.2B |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | algorithm 7.2.2E |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | algorithm 7.2.2L |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | algorithm 7.2.2W |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-11 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-16 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-21 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-28 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-6 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-68 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-75 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-76 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | exercise 7.2.2-78 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | section 7.2.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) | theorem 7.2.2E |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf6a/7.2.2.2/) | section 7.2.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f6/7.2.2.2/) | section 7.2.2 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) | algorithm 7.2.2B |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) | algorithm 7.2.2E |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) | algorithm 7.2.2W |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) | section 7.2.2 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) | algorithm 7.2.2B |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) | algorithm 7.2.2E |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) | algorithm 7.2.2W |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) | section 7.2.2 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf8a/7.2.2.4/) | algorithm 7.2.2B |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9b/7.2.2.8/) | algorithm 7.2.2B |
| pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9c/7.2.2.9/) | algorithm 7.2.2E |
| pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9c/7.2.2.9/) | section 7.2.2 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f5.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-98) 4f5.206 lines 4 and 5 of answer 10 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ans-10 | algorithm | Answer 10, lines 4-5: corrects the index shift in three update assignments (a, b, c at level l+1). | (observed) |
| [`err4f5.textxt:99`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-99) 4f5.207 line 2 of answer 12 (20.10.11) | bug | 2020-10-11 | v4f5:7.2.2:ans-12 | math | Answer 12, line 2: rewords a congruence about the sum 1+...+n. | (observed) |
| [`err4f5.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-100) 4f5.207 replacement for answer 15 (21.12.19) | amendment | 2021-12-19 | v4f5:7.2.2:ans-15 | answer | Replaces answer 15: the n-queens constant sigma = e^{1-alpha}, with Simkin's 2021 analysis and Nobel-Agrawal-Boyd's computation of alpha. | (observed) |
| [`err4f5.textxt:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-101) 4f5.208 line 3 of answer 24 (20.04.22) | bug | 2020-04-22 | v4f5:7.2.2:ans-24 | math | Answer 24, line 3: the word x_3 becomes x_l. | (observed) |
| [`err4f5.textxt:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-102) 4f5.211 line 7 of answer 37 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ans-37 | math | Answer 37, line 7: corrects the recurrence for b_{e+1} (b_e a_e b_e). | (observed) |
| [`err4f5.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-103) 4f5.211 line 1 of step O3 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ans-37 | typo | Answer 37, step O3: removes a stray space in less(j-1). | (observed) |
| [`err4f5.textxt:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-104) 4f5.211 in step O4 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ans-37 | algorithm | Answer 37, step O4: index j becomes i in two assignments. | (observed) |
| [`err4f5.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-105) 4f5.211 line 3 of step O5 (19.12.18) | bug | 2019-12-18 | v4f5:7.2.2:ans-37 | algorithm | Answer 37, step O5: the loop bound n becomes 2n. | (observed) |
| [`err4f5.textxt:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-106) 4f5.212 line 2 of answer 38 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ans-38 | math | Answer 38, line 2: z_2 becomes z_{k-1}. | (observed) |
| [`err4f5.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-107) 4f5.212 line 1 of answer 44 (20.05.30) | bug | 2020-05-30 | v4f5:7.2.2:ans-44 | algorithm | Answer 44, line 1: an initial value m+1 becomes 5. | (observed) |
| [`err4f5.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-108) 4f5.213 line $-5$ of answer 45 (20.05.30) | bug | 2020-05-30 | v4f5:7.2.2:ans-45 | algorithm | Answer 45, line -5: a jump target C6 becomes C5. | (observed) |
| [`err4f5.textxt:109`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-109) 4f5.213 replacement for last paragraph of answer 46 (21.02.08) | amendment | 2021-02-08 | v4f5:7.2.2:ans-46 | history | Answer 46: new last paragraph reporting Windsor's 2021 SAT-solver binary commafree code for n=12 missing one cycle class. | (observed) |
| [`err4f5.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-110) 4f5.213 line 8 of answer 47 (20.05.30) | bug | 2020-05-30 | v4f5:7.2.2:ans-47 | math | Answer 47, line 8: corrects one codeword in a listed code (2201 becomes 1102). | (observed) |
| [`err4f5.textxt:111`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-111) 4f5.214 replacement for answer 48 (21.02.08) | amendment | 2021-02-08 | v4f5:7.2.2:ans-48 | answer | Replaces answer 48: Algorithm C is too slow, but Windsor's 2021 SAT computation found a size-139 code and ruled out 140 (and an optimum ternary n=6 code of 113). | (observed) |
| [`err4f5.textxt:112`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-112) 4f5.217 line $-3$ of answer 61 (21.09.18) | amendment | 2021-09-18 | v4f5:7.2.2:ans-61 | bibliography | Answer 61, line -3: adds page numbers 1-16 to a citation. | (observed) |
| [`err4f5.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-113) 4f5.221 line 3 of answer 73 (19.12.12) | bug | 2019-12-12 | v4f5:7.2.2:ans-73 | typo | Answer 73, line 3: a word 'roots' becomes 'roofs'. | (observed) |
| [`err4f5.textxt:114`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-114) 4f5.222 line 1 of step R6 (20.05.12) | bug | 2020-05-12 | v4f5:p222 | algorithm | Answer on page 222, step R6: also sets v to v_i. | (observed) |
| [`err4f5.textxt:115`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-115) 4f5.222 in step R2' (20.02.05) | bug | 2020-02-05 | v4f5:p222 | algorithm | Answer on page 222, step R2': the test on p becomes a test on w. | (observed) |
| [`err4f5.textxt:116`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-116) 4f5.223 line 19 (20.04.09) | bug | 2020-04-09 | v4f5:p223:l19 | math | Corrects one term of a generating-function polynomial (z^2z^4 becomes w^2z^4). | (observed) |
| [`err4f5.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-19) 4f5.30 line 2 (20.11.14) | improvement | 2020-11-14 | v4f5:p30:l2 | wording | Backtrack tree discussion: specifies 'level 5 below the root'. | (observed) |
| [`err4f5.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-20) 4f5.35 lines $-19$ and $-17$ (20.05.15) | improvement | 2020-05-15 | v4f5:p35:l-19 | wording | Commafree codes: 'words' becomes 'codewords' and 'words of the set' becomes 'strings of the set' (lines -19 and -17). | (observed) |
| [`err4f5.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-21) 4f5.36 lines 2 and 3 (20.05.15) | improvement | 2020-05-15 | v4f5:p36:l2 | wording | Commafree codes: 'word(s)' becomes 'string(s)' on lines 2-3, including 'aperiodic strings'. | (observed) |
| [`err4f5.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-22) 4f5.37 line 15 (20.11.14) | improvement | 2020-11-14 | v4f5:p37:l15 | math | Qualifies a nonexistence statement: no commafree code of length (m^4-m^2)/4, i.e. of maximum size. | (observed) |
| [`err4f5.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-23) 4f5.39 new copy for two lines after {\eq(23)} (20.08.16) | amendment | 2020-08-16 | v4f5:7.2.2:eq-23 | bibliography | After equation (23): adds that the data-structuring technique is called a sparse-set representation, citing Briggs and Torczon (1993). | (observed) |
| [`err4f5.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-24) 4f5.39 line 10 (20.08.16) | improvement | 2020-08-16 | v4f5:p39:l10 | wording | Qualifies a statement to commafree codes 'of maximum length'. | (observed) |
| [`err4f5.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-25) 4f5.40 line 5 after the table (20.05.30) | bug | 2020-05-30 | v4f5:p40 | math | Line 5 after the table of memory offsets: adds an S3OFF term and corrects the CLOFF formula to include a factor 4. | (observed) |
| [`err4f5.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-26) 4f5.43 line 2 (20.05.30) | bug | 2020-05-30 | v4f5:p43:l2 | algorithm | Corrects the stated consequence: we mustn't proceed, rather than we must backtrack. | (observed) |
| [`err4f5.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-27) 4f5.44 line 2 of step C6 (20.05.30) | bug | 2020-05-30 | v4f5:7.2.2:alg-C | algorithm | Algorithm C step C6: the update of f is an increment, not a decrement. | (observed) |
| [`err4f5.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-28) 4f5.47 line 6 (20.06.05) | bug | 2020-06-05 | v4f5:p47:l6 | math | Corrects the start of an index sequence from y_1y_2... to y_0y_1... | (observed) |
| [`err4f5.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-29) 4f5.48 line 19 (20.11.14) | improvement | 2020-11-14 | v4f5:p48:l19 | typo | 'shaky grounds' becomes 'shaky ground'. | (observed) |
| [`err4f5.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-30) 4f5.48 line 2 before {\eq(34)} (20.01.19) | amendment | 2020-01-19 | v4f5:7.2.2:eq-34 | bibliography | Line 2 before equation (34): reorders the cited authors as Chatterjee and Diaconis. | (observed) |
| [`err4f5.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-31) 4f5.48 and 49 (20.01.19) | amendment | 2020-01-19 | v4f5:p48 | notation | Pages 48-49: the estimate notation Q_N is replaced by chi-hat_N, to agree with the future Section 7.2.2.9. | (observed) |
| [`err4f5.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-32) 4f5.51 line $-16$ (21.10.27) | amendment | 2021-10-27 | v4f5:p51:l-16 | history | Historical remark: a person described as a student is now described as a telegraph engineer. | (observed) |
| [`err4f5.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-33) 4f5.53 replacement for exercise 15 (21.12.19) | amendment | 2021-12-19 | v4f5:7.2.2:ex-15 | new-exercise | Replaces exercise 15 with an HM42 statement of Simkin's 2021 result that the n-queens count Q(n) grows like sigma^n n! with sigma about 0.389. | (observed) |
| [`err4f5.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-34) 4f5.54 new rating for exercise 19 (20.11.14) | amendment | 2020-11-14 | v4f5:7.2.2:ex-19 | exercise | Exercise 19: rating lowered from M19 to M10. | (observed) |
| [`err4f5.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-35) 4f5.55 line 9 of exercise 37 (20.12.22) | bug | 2020-12-22 | v4f5:7.2.2:ex-37 | math | Exercise 37: corrects a pattern of strict and weak inequalities among consecutive x_k. | (observed) |
| [`err4f5.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-36) 4f5.56 new rating for exercise 46 (20.08.17) | amendment | 2020-08-17 | v4f5:7.2.2:ex-46 | exercise | Exercise 46: rating raised from M30 to M35. | (observed) |
| [`err4f5.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-37) 4f5.58 new rating for exercise 69 (19.12.05) | amendment | 2019-12-05 | v4f5:7.2.2:ex-69 | exercise | Exercise 69: rating raised from 40 to 41. | (observed) |
| [`err4f5.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-38) 4f5.59 in {9(D)} of Table 666 (20.10.24) | bug | 2020-10-24 | v4f5:7.2.2:table-666 | table | Table 666 (in the exercises), entry 9(D): an interval [61..67] becomes [59..67]. | (observed) |
| [`err4f5.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f5-textxt-39) 4f5.60 in lines 4 and 6 of exercise 77 (21.06.01) | amendment | 2021-06-01 | v4f5:7.2.2:ex-77 | notation | Exercise 77: the notation for the oriented path in a Cartesian product P3 x P3 is changed to the oriented-graph symbol. | (observed) |

← [§preface Preface](@works/v4f5/preface/) · [v4f5 contents](@works/v4f5/#contents) · [§7.2.2.1 Dancing links](@works/v4f5/7.2.2.1/) →
