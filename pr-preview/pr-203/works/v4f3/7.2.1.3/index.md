# §7.2.1.3 Generating all combinations · v4f3

> Section 7.2.1.3, Generating all combinations, in Volume 4, Fascicle 3 (v4f3) of The Art of Computer Programming: 5 algorithms, 8 theorems, 2 figures, 3 tables, 110 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 3, §7.2.1.3, pp. 1-35. Inventory record v4f3:7.2.1.3: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/

- **Record**: `v4f3:7.2.1.3` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f3/7.2.1.3.toml))
- **Pages**: pp. 1–35
- **Exercises**: pp. 25–35
- **Answers**: pp. 87–109
- **Edition**: v4f3 printed fascicle 2005 (err4f3 page keys; errata to 2010)
- **Incorporated into**: v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f3 rows mark changes 'v4a 1st printing'
- **Drafted in**: pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f3.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f3-textxt); [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3a-ps-gz); [`research/inventory/v4f3-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/page-zones.tsv); [`research/inventory/v4f3-printed-units/data/errata-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/errata-anchors.tsv); [`research/inventory/v4f3-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/item-alignment.tsv)

Printed v4f3 Generating all combinations: located through the pf3a draft (pf3a zeroth printing (revision 11), 31 Mar 2005) with page offsets measured by err4f3 anchors (text +0; answers 36-48 +51 (observed); 49-50 +52 (provisional); 51-56 +51 (provisional); 57-58 +51 (provisional); 29 exact anchors, 2 divergence(s)). 47 err4f3 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. The answers do not hold one offset: answers on draft folios 36-48 sit at +51 (18 exact anchors), answers 70 and 77 (folios 49-50) one page later at +52 (err4f3.textxt:130-132), answer 97 is consistent with either, and answer 107 (folio 57) is back at +51; pages for answers on folios 49-58 are therefore conjecture to within one page. Divergences kept in the anchors file: the head 'line 3 of exercise 34' on p.35 (err4f3.textxt:28) changes text that the draft has in exercise 104 on folio 35, and 'step V4 in answer 9' on p.89 (:115) is in the draft's answer 12 on folio 38; page agrees with the draft in both, the item number does not. Exercise and answer 111 (Erdos-Ko-Rado; :29, :135) are later-printing additions; the first printing follows the draft's 110.

Same section number in other works: pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/), v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.3/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 4 | Lexicographic generation  | draft pf3a p.4; zone offset +0 (observed zone 7.2.1.3:text) |
| 6 | Binomial trees  | draft pf3a p.6; zone offset +0 (observed zone 7.2.1.3:text) |
| 8 | Gray codes for combinations  | draft pf3a p.8; zone offset +0 (observed zone 7.2.1.3:text) |
| 11 | Near-perfect schemes  | draft pf3a p.11; zone offset +0 (observed zone 7.2.1.3:text) |
| 13 | ‡ Analysis of Chase's sequence (starred)  | draft pf3a p.13; zone offset +0 (observed zone 7.2.1.3:text) |
| 14 | ‡ Near-perfect multiset permutations (starred)  | draft pf3a p.14; zone offset +0 (observed zone 7.2.1.3:text) |
| 15 | ‡ Perfect schemes (starred)  | draft pf3a p.15; zone offset +0 (observed zone 7.2.1.3:text) |
| 16 | ‡ Combinations of a multiset (starred)  | draft pf3a p.16; zone offset +0 (observed zone 7.2.1.3:text) |
| 18 | ‡ Shadows (starred)  | draft pf3a p.18; zone offset +0 (observed zone 7.2.1.3:text) |
| 25 | Exercises  | draft pf3a p.25; zone offset +0 (observed zone 7.2.1.3:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-L) | Lexicographic combinations | 4 | L1–L5 (5 steps) | (provisional) | draft pf3a:7.2.1.3:alg-L p.4; zone offset +0 (observed zone 7.2.1.3:text) |
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-T) | Lexicographic combinations | 5 | T1–T6 (6 steps) | (observed) | draft pf3a:7.2.1.3:alg-T p.5; errata err4f3.textxt:15 |
| [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-F) | Filling a rucksack | 7 | F1–F5 (5 steps) | (provisional) | draft pf3a:7.2.1.3:alg-F p.7; zone offset +0 (observed zone 7.2.1.3:text) |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-R) | Revolving-door combinations | 9 | R1–R5 (5 steps) | (provisional) | draft pf3a:7.2.1.3:alg-R p.9; zone offset +0 (observed zone 7.2.1.3:text) |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#alg-C) | Chase's sequence | 13 | C1–C7 (7 steps) | (observed) | draft pf3a:7.2.1.3:alg-C p.13; errata err4f3.textxt:19, err4f3.textxt:20 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-L) | – | 6 | (provisional) | draft pf3a:7.2.1.3:thm-L p.6; zone offset +0 (observed zone 7.2.1.3:text) |
| [Theorem N](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-N) | – | 11 | (provisional) | draft pf3a:7.2.1.3:thm-N p.11; zone offset +0 (observed zone 7.2.1.3:text) |
| [Theorem P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-P) | – | 15 | (provisional) | draft pf3a:7.2.1.3:thm-P p.15; zone offset +0 (observed zone 7.2.1.3:text) |
| [Theorem K](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-K) | – | 18 | (provisional) | draft pf3a:7.2.1.3:thm-K p.18; zone offset +0 (observed zone 7.2.1.3:text) |
| [Theorem M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-M) | – | 19 | (provisional) | draft pf3a:7.2.1.3:thm-M p.19; zone offset +0 (observed zone 7.2.1.3:text) |
| [Theorem W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#thm-W) | – | 22 | (provisional) | draft pf3a:7.2.1.3:thm-W p.22; zone offset +0 (observed zone 7.2.1.3:text) |
| [Lemma S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#lemma-S) | – | 23 | (provisional) | draft pf3a:7.2.1.3:lemma-S p.23; zone offset +0 (observed zone 7.2.1.3:text) |
| [Corollary C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#cor-C) | – | 25 | (provisional) | draft pf3a:7.2.1.3:cor-C p.25; zone offset +0 (observed zone 7.2.1.3:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 46](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#fig-46) | Fig. 26 in the first printing (provisional); Fig. 46 after err4f3.textxt:21 | 17 | (observed) | draft pf3a:7.2.1.3:fig-26 p.17; errata err4f3.textxt:21 |
| [Fig. 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#fig-47) | Fig. 27 in the first printing (provisional); Fig. 47 after err4f3.textxt:21 | 21 | (provisional) | draft pf3a:7.2.1.3:fig-27 p.21; zone offset +0 (observed zone 7.2.1.3:text) |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#table-1) | – | 3 | (provisional) | draft pf3a:7.2.1.3:table-1 p.3; zone offset +0 (observed zone 7.2.1.3:text) |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#table-2) | – | 12 | (provisional) | draft pf3a:7.2.1.3:table-2 p.12; zone offset +0 (observed zone 7.2.1.3:text) |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/#table-3) | – | 21 | (provisional) | draft pf3a:7.2.1.3:table-3 p.21; zone offset +0 (observed zone 7.2.1.3:text) |

## Exercises

- **Count**: unknown
- **Ranges**: 1-110

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.3/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.3C (Chase's sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3c/), [Algorithm 7.2.1.3F (Filling a rucksack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3f/), [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3l/), [Algorithm 7.2.1.3R (Revolving-door combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3r/), [Algorithm 7.2.1.3T (Lexicographic combinations, tuned)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-3t/), [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/binomial-tree/), [Chase's sequence C_st](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/chases-sequence/), [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combination/), [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/combinatorial-number-system/), [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-combination/), [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/near-perfect-combination-scheme/), [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/revolving-door-gray-code/), [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/shadow/), [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3k/), [Theorem 7.2.1.3L (rank of a combination in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3l/), [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3m/), [Theorem 7.2.1.3N (near-perfect genlex listings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3n/), [Theorem 7.2.1.3P (perfect schemes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3p/), [Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-3w/), [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-composition/)
- **Uses**: [Doubly linked list](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/doubly-linked-list/), [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-permutation/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | section 7.2.1.3 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | algorithm 7.2.1.3L |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | section 7.2.1.3 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.3R |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.3-106 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | section 7.2.1.3 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | theorem 7.2.1.3L |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5b/7.2.2/) | theorem 7.2.1.3L |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | algorithm 7.2.1.3R |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | algorithm 7.2.1.3R |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.3-106 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | algorithm 7.2.1.3L |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | algorithm 7.2.1.3T |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | section 7.2.1.3 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf9b/7.2.2.8/) | theorem 7.2.1.3L |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f3.textxt:109`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-109) 4f3.87 replacement for second line of answer 2 (10.03.10) | amendment | 2010-03-10 | v4f3:7.2.1.3:ans-2 | figure | Replaces the second line of answer 2 with a new figure and adds a sentence about reading off the representations. | (observed) |
| [`err4f3.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-110) 4f3.87 in answer 3 (10.01.30) | improvement | 2010-01-30 | v4f3:7.2.1.3:ans-3 | algorithm | Renames the steps of the algorithm in answer 3 (F1-F5 become N1-N5). | (observed) |
| [`err4f3.textxt:111`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-111) 4f3.87 last line of answer 5 (06.07.31) | bug | 2006-07-31 | v4f3:7.2.1.3:ans-5 | math | Last index in a sequence in answer 5 is changed from 1 to 0. | (observed) |
| [`err4f3.textxt:112`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-112) 4f3.87 last line of answer 6 (10.05.30) | bug | 2010-05-30 | v4f3:7.2.1.3:ans-6 | math | A binomial coefficient in answer 6 has its upper index corrected. | (observed) |
| [`err4f3.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-113) 4f3.87 step S4 in answer 7 (09.08.10) | improvement | 2009-08-10 | v4f3:7.2.1.3:ans-7 | algorithm | Step S4 of answer 7 loses its repeat-until clause. | (observed) |
| [`err4f3.textxt:114`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-114) 4f3.89 line 5 of answer {12(b)} (10.05.30) | bug | 2010-05-30 | v4f3:7.2.1.3:ans-12 | cross-ref | A cross-reference to a numbered item in answer 12(b) is corrected to A10. | (observed) |
| [`err4f3.textxt:115`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-115) 4f3.89 step V4 in answer 9 (09.08.10) | improvement | 2009-08-10 | v4f3:7.2.1.3:ans-9 | algorithm | Step V4 of answer 9 is simplified (the repeat clause is removed). | (observed) |
| [`err4f3.textxt:116`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-116) 4f3.90 replacement for answer 19  (06.03.18) | bug | 2006-03-18 | v4f3:7.2.1.3:ans-19 | answer | Replacement answer 19 giving the binary representation of post(1000000) with the recurrence. | (observed) |
| [`err4f3.textxt:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-117) 4f3.90 addendum to answer 19 (06.10.02) | amendment | 2006-10-02 | v4f3:7.2.1.3:ans-19 | new-text | Adds that the left-child/right-sibling form of the infinite tree is the sideways heap. | (observed) |
| [`err4f3.textxt:118`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-118) 4f3.90 line 1 of answer 21 (08.10.11) | amendment | 2008-10-11 | v4f3:7.2.1.3:ans-21 | bibliography | Adds a page reference to Miller's thesis. | (observed) |
| [`err4f3.textxt:119`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-119) 4f3.91 line 13 of answer 25 (06.04.26) | bug | 2006-04-26 | v4f3:7.2.1.3:ans-25 | typo | A missing comma in a set listing in answer 25 is added. | (observed) |
| [`err4f3.textxt:120`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-120) 4f3.92 line 6 of answer 29 (10.06.06) | bug | 2010-06-06 | v4f3:7.2.1.3:ans-29 | math | A bound in answer 29 changes from t to s. | (observed) |
| [`err4f3.textxt:121`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-121) 4f3.92 line $-2$ of answer 30 (10.05.30) | bug | 2010-05-30 | v4f3:7.2.1.3:ans-30 | math | A set expression in answer 30 gains a reversal superscript. | (observed) |
| [`err4f3.textxt:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-122) 4f3.95 addendum to answer 43 (06.12.08) | amendment | 2006-12-08 | v4f3:7.2.1.3:ans-43 | new-text | Adds a remark expressing two functions s and p through a helper function f using bit operations. | (observed) |
| [`err4f3.textxt:123`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-123) 4f3.97 line 1 of answer 55 (05.09.06) | bug | 2005-09-06 | v4f3:7.2.1.3:ans-55 | typo | Opening of answer 55 gets a part label (a). | (observed) |
| [`err4f3.textxt:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-124) 4f3.97 line 4 of answer 55 (05.12.03) | bug | 2005-12-03 | v4f3:7.2.1.3:ans-55 | math | An index in answer 55 changes from i to j. | (observed) |
| [`err4f3.textxt:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-125) 4f3.98 line 5 (10.01.26) | amendment | 2010-01-26 | v4f3:p98:l5 | bibliography | Adds Williams (2009) on loopless generation by prefix rotations of multiset permutations. | (observed) |
| [`err4f3.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-126) 4f3.98 line 4 of answer 60 (08.02.07) | bug | 2008-02-07 | v4f3:7.2.1.3:ans-60 | math | An equality sign in answer 60 becomes an assignment arrow. | (observed) |
| [`err4f3.textxt:127`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-127) 4f3.98 in step Q2 of answer 60 (09.08.10) | improvement | 2009-08-10 | v4f3:7.2.1.3:ans-60 | algorithm | Step Q2 of answer 60 loses its repeat clause. | (observed) |
| [`err4f3.textxt:128`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-128) 4f3.99 line $-6$ of answer 62 (10.05.19) | bug | 2010-05-19 | v4f3:7.2.1.3:ans-62 | math | Two bounds in answer 62 are replaced. | (observed) |
| [`err4f3.textxt:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-129) 4f3.99 line $-5$ of answer 62 (05.09.06) | improvement | 2005-09-06 | v4f3:7.2.1.3:ans-62 | typo | Part (e) of answer 62 should start a paragraph. | (observed) |
| [`err4f3.textxt:130`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-130) 4f3.101 line 1 of answer 70 (10.05.30) | improvement | 2010-05-30 | v4f3:7.2.1.3:ans-70 | answer | Opening of answer 70 reworded to use a property of t>=3. | (observed) |
| [`err4f3.textxt:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-131) 4f3.101 line 3 of answer 70 (10.06.06) | bug | 2010-06-06 | v4f3:7.2.1.3:ans-70 | math | A factor 1/t becomes 1/(t-1) in answer 70. | (observed) |
| [`err4f3.textxt:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-132) 4f3.102 line $-4$ of answer 77 (10.05.30) | bug | 2010-05-30 | v4f3:7.2.1.3:ans-77 | math | A binomial coefficient's lower index in answer 77 is corrected. | (observed) |
| [`err4f3.textxt:133`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-133) 4f3.106 last line of answer 97 (10.06.09) | bug | 2010-06-09 | v4f3:7.2.1.3:ans-97 | math | A second term in answer 97's example pair is corrected. | (observed) |
| [`err4f3.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-134) 4f3.108 line 2 of answer 107 (06.08.09) | bug | 2006-08-09 | v4f3:7.2.1.3:ans-107 | math | 3-combinations becomes 2-combinations in answer 107. | (observed) |
| [`err4f3.textxt:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-135) 4f3.109 new answer (06.08.09) | amendment | 2006-08-09 | v4f3:7.2.1.3:ans-111 | new-text | New answer 111 to the added Erdos-Ko-Rado exercise. | (observed) |
| [`err4f3.textxt:10`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-10) 4f3.1 line $-8$ (08.04.21) | improvement | 2008-04-21 | v4f3:p1:l-8 | wording | Replaces "The latter representation" by "The string representation" for clarity. | (observed) |
| [`err4f3.textxt:11`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-11) 4f3.2 in the running headline {(also on pages 4, 6, 8, \dots!)} (05.09.07) | bug | 2005-09-07 | v4f3:p2 | typo | The running headline names the fascicle as F2; it should read F3 (on pages 2, 4, 6, 8 and so on). | (provisional) |
| [`err4f3.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-12) 4f3.2 line 7 (08.10.12) | amendment | 2008-10-12 | v4f3:p2:l7 | notation | The term "multicombination" is italicised as the defined term and the sentence adds that it is a choice from s+1 kinds of things. | (observed) |
| [`err4f3.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-13) 4f3.4 line 10 (06.10.18) | amendment | 2006-10-18 | v4f3:p4:l10 | cross-ref | A placeholder cross-reference (7.1--00) is replaced by a reference to exercise 20 of Section 7.1.3. | (observed) |
| [`err4f3.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-14) 4f3.4 line $-7$ (05.09.17) | improvement | 2005-09-17 | v4f3:p4:l-7 | wording | Replaces an instruction to "repeat until" a condition by a statement that the condition will eventually occur. | (observed) |
| [`err4f3.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-15) 4f3.5 second line of step T4 (08.03.13) | improvement | 2008-03-13 | v4f3:7.2.1.3:alg-T | algorithm | Step T4's second line is restated as "repeat step T4" instead of a repeat-until-clause. | (observed) |
| [`err4f3.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-16) 4f3.7 in {\eq(23)} (06.07.31) | bug | 2006-07-31 | v4f3:7.2.1.3:eq-23 | math | The inequality in (23) gains a nonnegativity condition on the bound. | (observed) |
| [`err4f3.textxt:17`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-17) 4f3.8 lines $-13$ and $-12$ (06.03.24) | amendment | 2006-03-24 | v4f3:p8:l-13 | history | Credit for the discovery is changed to J. E. Miller (Columbia thesis, 1971) first, with D. T. Tang as an independent rediscoverer. | (observed) |
| [`err4f3.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-18) 4f3.8 near the bottom (06.10.23) | improvement | 2006-10-23 | v4f3:p8:l-3 | wording | Replaces "increasing/decreasing" by "nondecreasing/nonincreasing" where equal elements are allowed. | (observed) |
| [`err4f3.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-19) 4f3.13 in step C3 (09.08.10) | improvement | 2009-08-10 | v4f3:7.2.1.3:alg-C | algorithm | Step C3's repeat-until instruction is recast as a while loop. | (observed) |
| [`err4f3.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-20) 4f3.13 in steps C4 and C6 (08.04.21) | improvement | 2008-04-21 | v4f3:7.2.1.3:alg-C | algorithm | In steps C4 and C6 the compound condition r=j>1 is written out as two conditions. | (observed) |
| [`err4f3.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-21) 4f3.17 {(and throughout the fascicle!)} (08.04.04) | bug | 2008-04-04 | v4f3:7.2.1.3:fig-46 | figure | All figure numbers shift up by 20 (Fig. 26 becomes 46); one duplicated number is handled by separate entries. | (observed) |
| [`err4f3.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-22) 4f3.19 line $-2$ (10.06.07) | amendment | 2010-06-07 | v4f3:p19:l-2 | math | Adds the initial condition on the sequence before the argument in the shadow material. | (observed) |
| [`err4f3.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-23) 4f3.20 line $-2$ (05.08.07) | improvement | 2005-08-07 | v4f3:p20:l-2 | wording | "In cross order" becomes "in increasing cross order". | (observed) |
| [`err4f3.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-24) 4f3.22 line $-5$ (10.05.30) | improvement | 2010-05-30 | v4f3:p22:l-5 | wording | Marks the start of the proof explicitly with a proof label. | (observed) |
| [`err4f3.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-25) 4f3.27 exercise 20 (10.05.30) | improvement | 2010-05-30 | v4f3:7.2.1.3:ex-20 | wording | Exercise 20 is reworded from "Find" to "Devise". | (observed) |
| [`err4f3.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-26) 4f3.27 exercise 21 (06.03.24) | amendment | 2006-03-24 | v4f3:7.2.1.3:ex-21 | history | Credits Joan E. Miller (1971) in exercise 21. | (observed) |
| [`err4f3.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-27) 4f3.35 in the running headline (05.10.25) | bug | 2005-10-25 | v4f3:p35 | typo | Running headline on page 35 says PARTITIONS; it should say COMBINATIONS. | (observed) |
| [`err4f3.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-28) 4f3.35 line 3 of exercise 34 (06.03.07) | bug | 2006-03-07 | v4f3:7.2.1.3:ex-34 | math | An example list of binary strings in exercise 34 is missing a string; one is inserted. | (provisional) |
| [`err4f3.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-29) 4f3.35 new exercise (06.08.09) | amendment | 2006-08-09 | v4f3:7.2.1.3:ex-111 | new-exercise | New exercise 111 (Erdos-Ko-Rado theorem for intersecting families of r-combinations, rated M26) added with a hint. | (observed) |

← [§7 Chapter 7 opening page (page 0)](@works/v4f3/7/) · [v4f3 contents](@works/v4f3/#contents) · [§7.2.1.4 Generating all partitions](@works/v4f3/7.2.1.4/) →
