# §7.2.2.1 Dancing links · v4f5

> Section 7.2.2.1, Dancing links, in Volume 4, Fascicle 5 (v4f5) of The Art of Computer Programming: 12 algorithms, 3 theorems, 5 figures, 2 tables, 450 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 5, §7.2.2.1, pp. 63-181. Inventory record v4f5:7.2.2.1: https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/

- **Record**: `v4f5:7.2.2.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f5/7.2.2.1.toml))
- **Pages**: pp. 63–181
- **Exercises**: pp. 122–181
- **Answers**: pp. 224–359
- **Edition**: v4f5 printed fascicle 2019 (err4f5 page keys; errata closed 2022)
- **Parent**: v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2/)
- **Incorporated into**: v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/v4b/7.2.2.1/) — provisional; Fascicle 5 was folded into Volume 4B (2022); replacement figures in err4f5 already carry v4b names
- **Drafted in**: pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f5.textxt](https://spin-arb.github.io/knuth-fascicles/sources/#src-err4f5-textxt); [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc5c-ps-gz); [`research/inventory/v4f5-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/data/page-zones.tsv); [`research/inventory/v4f5-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f5-printed-units/data/item-alignment.tsv)

Printed v4f5 Dancing links: located through the pf5c alpha-test draft (11 Sep 2019) with page offsets measured by err4f5 anchors (text +62, answers +104; 31+70 exact anchors, 1 divergence). 145 err4f5 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. Printed p.62 (between 7.2.2's last exercise page 61 and the 7.2.2.1 opening on p.63) is not established.

Same section number in other works: pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/works/v4b/7.2.2.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 64 | Exact cover problems  | draft pf5c p.2; zone offset +62 (observed zone 7.2.2.1:text) |
| 68 | Secondary items  | draft pf5c p.6; zone offset +62 (observed zone 7.2.2.1:text) |
| 71 | Progress reports  | draft pf5c p.9; zone offset +62 (observed zone 7.2.2.1:text) |
| 72 | Sudoku  | draft pf5c p.10; zone offset +62 (observed zone 7.2.2.1:text) |
| 77 | Polyominoes  | draft pf5c p.15; zone offset +62 (observed zone 7.2.2.1:text) |
| 80 | Polycubes  | draft pf5c p.18; zone offset +62 (observed zone 7.2.2.1:text) |
| 81 | Factoring an exact cover problem  | draft pf5c p.19; zone offset +62 (observed zone 7.2.2.1:text) |
| 90 | Introducing multiplicity  | draft pf5c p.28; zone offset +62 (observed zone 7.2.2.1:text) |
| 93 | ‡ A new dance step  | draft pf5c p.31; zone offset +62 (observed zone 7.2.2.1:text) |
| 96 | ‡ Analysis of Algorithm X  | draft pf5c p.34; zone offset +62 (observed zone 7.2.2.1:text) |
| 100 | ‡ Analysis of matching problems  | draft pf5c p.38; zone offset +62 (observed zone 7.2.2.1:text) |
| 102 | ‡ Maintaining a decent focus  | draft pf5c p.40; zone offset +62 (observed zone 7.2.2.1:text) |
| 104 | Exploiting local equivalence  | draft pf5c p.42; zone offset +62 (observed zone 7.2.2.1:text) |
| 106 | ‡ Preprocessing the options  | draft pf5c p.44; zone offset +62 (observed zone 7.2.2.1:text) |
| 109 | Minimum-cost solutions  | draft pf5c p.47; zone offset +62 (observed zone 7.2.2.1:text) |
| 114 | ‡ Implementing the min-cost cutoffs  | draft pf5c p.52; zone offset +62 (observed zone 7.2.2.1:text) |
| 117 | ‡ Dancing with ZDDs  | draft pf5c p.55; zone offset +62 (observed zone 7.2.2.1:text) |
| 120 | Summary  | draft pf5c p.58; zone offset +62 (observed zone 7.2.2.1:text) |
| 121 | Historical notes  | draft pf5c p.59; zone offset +62 (observed zone 7.2.2.1:text) |
| 122 | Exercises  | draft pf5c p.60; zone offset +62 (observed zone 7.2.2.1:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm X](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-X) | Exact cover via dancing links | 67 | X1–X8 (8 steps) | (provisional) | draft pf5c:7.2.2.1:alg-X p.5; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-C) | Exact covering with colors | 88 | C1–C8 (8 steps) | (observed) | draft pf5c:7.2.2.1:alg-C p.26; errata err4f5.textxt:52, err4f5.textxt:53 |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-M) | Covering with multiplicities and colors | 95–96 | M1–M9 (9 steps) | (observed) | draft pf5c:7.2.2.1:alg-M p.33-34; errata err4f5.textxt:55 |
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-P) | Preprocessing for exact covering | 108 | P1–P10 (10 steps) | (provisional) | draft pf5c:7.2.2.1:alg-P p.46; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm Z](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-Z) | Dancing with ZDDs | 118 | Z1–Z8 (8 steps) | (provisional) | draft pf5c:7.2.2.1:alg-Z p.56; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm N](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-N) | – | 126 | N1–N4 (4 steps) | (provisional) | draft pf5c:7.2.2.1:alg-N p.64; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm I](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-I) | – (in the answers) | 225 | I1–I5 (5 steps) | (provisional) | draft pf5c:7.2.2.1:alg-I p.121; zone offset +104 (observed zone 7.2.2.1:answers) |
| [Algorithm G](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-G) | – (in the answers) | 231 | G1–G5 (5 steps) | (provisional) | draft pf5c:7.2.2.1:alg-G p.127; zone offset +104 (observed zone 7.2.2.1:answers) |
| [Algorithm X$](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-X-dollar) | – | 110 | unknown | (provisional) | draft pf5c:7.2.2.1:alg-X$ p.48; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm C$](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-C-dollar) | – | 111 | unknown | (provisional) | draft pf5c:7.2.2.1:alg-C$ p.49; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm M$](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-M-dollar) | – | 122 | unknown | (provisional) | draft pf5c:7.2.2.1:alg-M$ p.60; zone offset +62 (observed zone 7.2.2.1:text) |
| [Algorithm P+](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#alg-P-plus) | – (in the answers) | 339 | unknown | (provisional) | draft pf5c:7.2.2.1:alg-P+ p.235; zone offset +104 (observed zone 7.2.2.1:answers) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#thm-E) | – | 98 | (provisional) | draft pf5c:7.2.2.1:thm-E p.36; zone offset +62 (observed zone 7.2.2.1:text) |
| [Lemma D](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#lemma-D) | – | 103 | (provisional) | draft pf5c:7.2.2.1:lemma-D p.41; zone offset +62 (observed zone 7.2.2.1:text) |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#thm-S) | – | 106 | (provisional) | draft pf5c:7.2.2.1:thm-S p.44; zone offset +62 (observed zone 7.2.2.1:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 71](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#fig-71) | – | 85 | (provisional) | draft pf5c:7.2.2.1:fig-71 p.23; zone offset +62 (observed zone 7.2.2.1:text) |
| [Fig. 72](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#fig-72) | – | 86 | (provisional) | draft pf5c:7.2.2.1:fig-72 p.24; zone offset +62 (observed zone 7.2.2.1:text) |
| [Fig. 73](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#fig-73) | – | 104 | (provisional) | draft pf5c:7.2.2.1:fig-73 p.42; zone offset +62 (observed zone 7.2.2.1:text) |
| [Fig. 74](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#fig-74) | – | 110 | (provisional) | draft pf5c:7.2.2.1:fig-74 p.48; zone offset +62 (observed zone 7.2.2.1:text) |
| [Fig. 75](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#fig-75) | – | 163 | (provisional) | draft pf5c:7.2.2.1:fig-75 p.101; zone offset +62 (observed zone 7.2.2.1:text) |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#table-1) | – | 66 | (observed) | draft pf5c:7.2.2.1:table-1 p.4; errata err4f5.textxt:42 |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/#table-2) | – | 87 | (observed) | draft pf5c:7.2.2.1:table-2 p.25; errata err4f5.textxt:49, err4f5.textxt:50 |

## Exercises

- **Count**: unknown
- **Ranges**: 1-450

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/works/v4f5/7.2.2.1/exercises/).

## Concepts

- **Concept records locating it here**: [Dancing links](https://spin-arb.github.io/knuth-fascicles/concepts/dancing-links/)

Basis of the list: concepts are recorded against the draft unit pf5c:7.2.2.1; not restated here

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/works/pf0a/7/) | exercise 7.2.2.1-00 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/works/pf0a/7/) | section 7.2.2.1 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/works/pf4a/7.2.1.6/) | section 7.2.2.1 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | section 7.2.2.1 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) | algorithm 7.2.2.1D |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) | section 7.2.2.1 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) | algorithm 7.2.2.1D |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) | section 7.2.2.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | algorithm 7.2.2.1C |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | algorithm 7.2.2.1M |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | algorithm 7.2.2.1P |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | algorithm 7.2.2.1X |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/pf7a/7.2.2.3/) | section 7.2.2.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | algorithm 7.2.2.1C |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | algorithm 7.2.2.1M |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | algorithm 7.2.2.1P |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | algorithm 7.2.2.1X |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/works/v4f7/7.2.2.3/) | section 7.2.2.1 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | algorithm 7.2.2.1X |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/works/pf8a/7.2.2.4/) | exercise 7.2.2.1-136 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) | exercise 7.2.2.1-33 |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/works/pf9b/7.2.2.8/) | exercise 7.2.2.1-34 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f5.textxt:117`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-117) 4f5.224 replacement for lines 1--6 of answer 2 (20.10.24) | bug | 2020-10-24 | v4f5:7.2.2.1:ans-2 | answer | Replaces lines 1-6 of answer 2 with X. Lou's proof that undeletion restores every LLINK and RLINK correctly. | (observed) |
| [`err4f5.textxt:118`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-118) 4f5.226 line 2 of answer 12 (21.07.30) | improvement | 2021-07-30 | v4f5:7.2.2.1:ans-12 | wording | Answer 12, line 2: quotes the printed NAME(TOP(q)) output form. | (observed) |
| [`err4f5.textxt:119`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-119) 4f5.226 append new paragraph to answer 12 (20.03.27) | amendment | 2020-03-27 | v4f5:7.2.2.1:ans-12 | answer | Answer 12: new paragraph extending the printout to colours for Algorithm C. | (observed) |
| [`err4f5.textxt:120`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-120) 4f5.229 last line of answer 27 (21.08.06) | bug | 2021-08-06 | v4f5:7.2.2.1:ans-27 | answer | Answer 27, last line: restores a missing 8 in a listed sequence. | (observed) |
| [`err4f5.textxt:121`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-121) 4f5.229 last line of answer 29 (19.12.14) | bug | 2019-12-14 | v4f5:7.2.2.1:ans-29 | answer | Answer 29: a set {1,2} becomes {0,1}, and two-row patterns 01/10 are swapped in several lines of the matrix. | (observed) |
| [`err4f5.textxt:122`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-122) 4f5.231 last line of answer 37 (21.03.03) | amendment | 2021-03-03 | v4f5:7.2.2.1:ans-37 | bibliography | Answer 37, last line: 'to appear' becomes the published citation (Combinatorics 27 (2020), #P1.52). | (observed) |
| [`err4f5.textxt:123`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-123) 4f5.231 replacement for step G3 in answer 38 (21.02.07) | amendment | 2021-02-07 | v4f5:7.2.2.1:ans-38 | algorithm | Answer 38: replaces step G3 of an algorithm in the answer with a revised 'Found?' test. | (observed) |
| [`err4f5.textxt:124`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-124) 4f5.234 replacement for answer 52 (19.12.14) | amendment | 2019-12-14 | v4f5:7.2.2.1:ans-52 | answer | Replaces answer 52 (Stappers): the hardest 'world's hardest sudoku' by Algorithm X tree size, with estimated search-tree size and running time. | (observed) |
| [`err4f5.textxt:125`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-125) 4f5.236 lines 6 and 7 (21.02.05) | bug | 2021-02-05 | v4f5:p236 | answer | Answer on page 236, lines 6-7: adds an item to an option and corrects the solution count to four (two up to transposition). | (observed) |
| [`err4f5.textxt:126`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-126) 4f5.237 bottom line (22.06.29) | bug | 2022-06-29 | v4f5:p237:l-1 | answer | Bottom line of page 237: swap D and U in the top row of the SUDOKU answer. | (observed) |
| [`err4f5.textxt:127`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-127) 4f5.239 last line of answer 70 (21.05.25) | bug | 2021-05-25 | v4f5:7.2.2.1:ans-70 | typo | Answer 70, last line: removes a stray bracket after 63. | (observed) |
| [`err4f5.textxt:128`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-128) 4f5.239 line $-3$ of answer 72 (20.07.04) | bug | 2020-07-04 | v4f5:7.2.2.1:ans-72 | math | Answer 72, line -3: a packing count 1292687 becomes 1292697. | (observed) |
| [`err4f5.textxt:129`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-129) 4f5.240 replacement for last line of answer 74 (21.12.18) | amendment | 2021-12-18 | v4f5:7.2.2.1:ans-74 | bibliography | Answer 74: replaces the last line with a reference URL at solitairelaboratory.com. | (observed) |
| [`err4f5.textxt:130`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-130) 4f5.241 line 2 of answer 77 (20.03.02) | bug | 2020-03-02 | v4f5:7.2.2.1:ans-77 | math | Answer 77, line 2: 'each pair of vertices' becomes 'each pair of edges'. | (observed) |
| [`err4f5.textxt:131`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-131) 4f5.241 in the table for answer 80, to match page 87 (20.03.27) | bug | 2020-03-27 | v4f5:7.2.2.1:ans-80 | table | Table in answer 80: LEN(x) also names TOP(x), and COLOR entries for six spacer nodes should be zero, to match page 87. | (observed) |
| [`err4f5.textxt:132`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-132) 4f5.241 line 2 of answer 83 (20.01.01) | bug | 2020-01-01 | v4f5:7.2.2.1:ans-83 | math | Answer 83, line 2: N becomes N_1 in a test. | (observed) |
| [`err4f5.textxt:133`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-133) 4f5.242 line 6 of answer 87 (21.05.25) | amendment | 2021-05-25 | v4f5:7.2.2.1:ans-87 | notation | Answer 87, line 6: a primed item-name notation changes to a different mark. | (observed) |
| [`err4f5.textxt:134`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-134) 4f5.243 in answer 90 (21.04.18) | bug | 2021-04-18 | v4f5:7.2.2.1:ans-90 | answer | Answer 90: corrects three words in a word-puzzle solution (GIVES to GIVEN, BONES to TONES, WHILE to WHOLE). | (observed) |
| [`err4f5.textxt:135`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-135) 4f5.244 in answer 91 (21.06.06) | amendment | 2021-06-06 | v4f5:7.2.2.1:ans-91 | answer | Answer 91: 'the shortest' becomes 'an optimum', and FALLS becomes WALLS. | (observed) |
| [`err4f5.textxt:136`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-136) 4f5.244 line 2 of answer 92 (21.05.25) | amendment | 2021-05-25 | v4f5:7.2.2.1:ans-92 | notation | Answer 92, line 2: the primed name w' becomes the new mark. | (observed) |
| [`err4f5.textxt:137`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-137) 4f5.245 near the top (21.05.25) | amendment | 2021-05-25 | v4f5:p245 | notation | Top of page 245: two more occurrences of the primed name notation changed to the new mark. | (observed) |
| [`err4f5.textxt:138`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-138) 4f5.247 and 248, replacement for first paragraph of answer {103(e)} (22.03.30) | bug | 2022-03-30 | v4f5:7.2.2.1:ans-103(e) | answer | Replaces the first paragraph of answer 103(e) (pages 247-248) on symmetries of solutions, citing Stong and noting an incorrect claim of Gilbert's. | (observed) |
| [`err4f5.textxt:139`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-139) 4f5.248 last line of answer 103 (22.03.30) | bug | 2022-03-30 | v4f5:7.2.2.1:ans-103 | math | Answer 103, last line: a multiplier 5 becomes 7 (5x^QR to 7x^QR). | (observed) |
| [`err4f5.textxt:140`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-140) 4f5.248 line 1 of answer 104 (19.12.16) | bug | 2019-12-16 | v4f5:7.2.2.1:ans-104 | wording | Answer 104, line 1: labels the first part (a). | (observed) |
| [`err4f5.textxt:141`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-141) 4f5.249 lines 6, 7, 10, 15, 16, 17 of answer 109 (21.05.25) | improvement | 2021-05-25 | v4f5:7.2.2.1:ans-109 | answer | Answer 109: each option on several lines should be enclosed in single quotes. | (observed) |
| [`err4f5.textxt:142`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-142) 4f5.250 new copy following the displayed solutions in answer 109 (21.09.16) | amendment | 2021-09-16 | v4f5:7.2.2.1:ans-109 | answer | Answer 109: adds Windsor's suggestion of an empty-cell item E, so MCC solutions with a bounded number of E's are connected or contain a cycle. | (observed) |
| [`err4f5.textxt:143`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-143) 4f5.253 replacement for line $-3$ (21.10.15) | bug | 2021-10-15 | v4f5:p253:l-3 | figure | Line -3 of page 253: replaced by a corrected picture. | (provisional) |
| [`err4f5.textxt:144`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-144) 4f5.256 line $-5$ (21.10.21) | bug | 2021-10-21 | v4f5:p256:l-5 | answer | Line -5 of page 256: an option '13:a' becomes '-13:a'. | (observed) |
| [`err4f5.textxt:145`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-145) 4f5.259 replacement for $Q$ in answer 136, line 16 (20.10.27) | amendment | 2020-10-27 | v4f5:7.2.2.1:ans-136 | math | Answer 136, line 16: corrects signs in the 3x3 matrix Q (entries in phi). | (observed) |
| [`err4f5.textxt:146`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-146) 4f5.260 line 9 of answer 138 (20.07.23) | bug | 2020-07-23 | v4f5:7.2.2.1:ans-138 | math | Answer 138, line 9: 96/6 equals 16 cases, not 12. | (observed) |
| [`err4f5.textxt:147`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-147) 4f5.263 line $-4$ of answer 143 (21.10.21) | bug | 2021-10-21 | v4f5:7.2.2.1:ans-143 | math | Answer 143, line -4: a tuple (5,1,1,0) becomes (12,12,1,0). | (observed) |
| [`err4f5.textxt:148`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-148) 4f5.263  line 5 of answer 145 (20.07.24) | bug | 2020-07-24 | v4f5:7.2.2.1:ans-145 | typo | Answer 145, line 5: removes a duplicated word ('3 three odd'). | (observed) |
| [`err4f5.textxt:149`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-149) 4f5.267 line 2 of answer 152 (22.07.22) | bug | 2022-07-22 | v4f5:7.2.2.1:ans-152 | answer | Answer 152, line 2: adds a blank pattern of multiplicity 1. | (observed) |
| [`err4f5.textxt:150`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-150) 4f5.268 updated URL for last line of answer 154 (22.07.11) | amendment | 2022-07-11 | v4f5:7.2.2.1:ans-154 | bibliography | Answer 154: updates the URL to erich-friedman.github.io. | (observed) |
| [`err4f5.textxt:151`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-151) 4f5.275 line 3 of answer 176 (22.07.11) | bug | 2022-07-11 | v4f5:7.2.2.1:ans-176 | typo | Answer 176, line 3: adds a space between two option tokens. | (observed) |
| [`err4f5.textxt:152`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-152) 4f5.277 replacement for answer 189{(a)} (19.12.19) | bug | 2019-12-19 | v4f5:7.2.2.1:ans-189(a) | math | Replaces answer 189(a) with corrected moduli of e^{e^z} and e^{-e^z}. | (observed) |
| [`err4f5.textxt:153`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-153) 4f5.278 line 2 of answer 198 (22.07.11) | bug | 2022-07-11 | v4f5:7.2.2.1:ans-198 | math | Answer 198, line 2: an inequality a_j <= s becomes a_j >= s. | (observed) |
| [`err4f5.textxt:154`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-154) 4f5.280 line $-4$ of answer 207 (20.11.06) | amendment | 2020-11-06 | v4f5:7.2.2.1:ans-207 | answer | Answer 207, line -4: revised running time and search-tree size (92 G-mems, 54 meganodes). | (observed) |
| [`err4f5.textxt:155`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-155) 4f5.280 line 7 of answer 208 (21.11.17) | bug | 2021-11-17 | v4f5:7.2.2.1:ans-208 | algorithm | Answer 208, line 7: corrects the list of items inserted (V_ij first, H_ij added). | (observed) |
| [`err4f5.textxt:156`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-156) 4f5.281 in answer 215 (22.02.17) | bug | 2022-02-17 | v4f5:7.2.2.1:ans-215 | answer | Answer 215: rewrites part (e) on line 11 and corrects a count factor on line 15. | (observed) |
| [`err4f5.textxt:157`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-157) 4f5.284 replacement for answer 232 (20.10.18) | bug | 2020-10-18 | v4f5:7.2.2.1:ans-232 | answer | Replaces answer 232: rounding errors make Algorithm X$ find wrong minimum-cost solutions; the figure was prepared with scaled integer costs. | (observed) |
| [`err4f5.textxt:158`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-158) 4f5.286 in answer 239 (19.11.26) | bug | 2019-11-26 | v4f5:7.2.2.1:ans-239 | math | Answer 239: an exponent i becomes j on line 3 and a book title gains its final 's' on line 9. | (observed) |
| [`err4f5.textxt:159`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-159) 4f5.286 line 8 of answer 239 (19.11.28) | improvement | 2019-11-28 | v4f5:7.2.2.1:ans-239 | wording | Answer 239, line 8: clarifies 'smaller additional cost'. | (observed) |
| [`err4f5.textxt:160`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-160) 4f5.288 line 3 of answer 249 (20.01.26) | bug | 2020-01-26 | v4f5:7.2.2.1:ans-249 | notation | Answer 249, line 3: equalities become assignments. | (observed) |
| [`err4f5.textxt:161`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-161) 4f5.288 line 4 of answer 249 (21.12.08) | bug | 2021-12-08 | v4f5:7.2.2.1:ans-249 | algorithm | Answer 249, line 4: adds an initialisation y <- 0. | (observed) |
| [`err4f5.textxt:162`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-162) 4f5.290 line 2 of answer {261(b)} (22.07.11) | bug | 2022-07-11 | v4f5:7.2.2.1:ans-261(b) | math | Answer 261(b): index bound k becomes m in two sets. | (observed) |
| [`err4f5.textxt:163`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-163) 4f5.293 lines 1 and 2 (20.08.28) | bug | 2020-08-28 | v4f5:p293:l1 | wording | Lines 1-2 of page 293: 'exact problem' becomes 'exact cover problem'. | (observed) |
| [`err4f5.textxt:164`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-164) 4f5.294 line 5 of answer 270 (21.12.19) | bug | 2021-12-19 | v4f5:7.2.2.1:ans-270 | notation | Answer 270, line 5: '90 rotated' becomes '90-degree-rotated'. | (observed) |
| [`err4f5.textxt:165`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-165) 4f5.294 line 2 of answer 271  (21.12.19) | bug | 2021-12-19 | v4f5:7.2.2.1:ans-271 | math | Answer 271, line 2: a count 1152 becomes 152. | (observed) |
| [`err4f5.textxt:166`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-166) 4f5.298 line 2 of answer 283 (20.09.02) | bug | 2020-09-02 | v4f5:7.2.2.1:ans-283 | cross-ref | Answer 283, line 2: reference 365(b) becomes 282(b). | (observed) |
| [`err4f5.textxt:167`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-167) 4f5.301 line 6 needs a 42-cell container (21.12.27) | bug | 2021-12-27 | v4f5:p301:l6 | figure | Line 6 of page 301: an inline picture should show a 42-cell container. | (observed) |
| [`err4f5.textxt:168`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-168) 4f5.302 line $-5$ of answer 298 (21.05.25) | amendment | 2021-05-25 | v4f5:7.2.2.1:ans-298 | bibliography | Answer 298, line -5: fuller citation for a 1936 Supplement (volume 2, issue 16). | (observed) |
| [`err4f5.textxt:169`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-169) 4f5.303 last paragraph of answer 300 (21.12.28) | improvement | 2021-12-28 | v4f5:7.2.2.1:ans-300 | wording | Answer 300: 'shadow(s)' becomes 'ghost(s)' in three places. | (observed) |
| [`err4f5.textxt:170`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-170) 4f5.303 updated URL for last line of answer 300 (21.12.27) | amendment | 2021-12-27 | v4f5:7.2.2.1:ans-300 | bibliography | Answer 300: updates the final URL to erich-friedman.github.io. | (observed) |
| [`err4f5.textxt:171`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-171) 4f5.304 replacement for first paragraph of answer 303 (20.02.06) | bug | 2020-02-06 | v4f5:7.2.2.1:ans-303 | answer | Replaces the first paragraph of answer 303: a bijection from nested parentheses to parallominoes via boundary steps. | (observed) |
| [`err4f5.textxt:172`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-172) 4f5.304 replacement for lines 6, 7, 8 of part {(b)} (20.01.19) | bug | 2020-01-19 | v4f5:7.2.2.1:ans-303 | math | Answer 303(b), lines 6-8: corrected example and continued-fraction form for G(w,x,y). | (observed) |
| [`err4f5.textxt:173`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-173) 4f5.306 four lines after the first display (21.08.21) | bug | 2021-08-21 | v4f5:p306 | wording | Page 306: start a new paragraph for the answer to part (e). | (observed) |
| [`err4f5.textxt:174`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-174) 4f5.307 line 2--4 of answer 308 (22.01.24) | amendment | 2022-01-24 | v4f5:7.2.2.1:ans-308 | math | Answer 308, lines 2-4: corrected coordinate maps for triangles and normalisation of the shape. | (observed) |
| [`err4f5.textxt:175`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-175) 4f5.312 and many nearby pages (22.06.13) | amendment | 2022-06-13 | v4f5:p312 | notation | Page 312 and nearby: a convention note that solution counts are written y.x with y the amplification factor; affects many answers (e.g. 2.236 not 236.2). | (observed) |
| [`err4f5.textxt:176`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-176) 4f5.313 lines $-3$ and $-2$ of answer 322 (21.05.25) | bug | 2021-05-25 | v4f5:7.2.2.1:ans-322 | history | Answer 322: drops 'in the 1940s' after Dawson. | (observed) |
| [`err4f5.textxt:177`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-177) 4f5.314 line 2 of answer 325 (22.03.11) | improvement | 2022-03-11 | v4f5:7.2.2.1:ans-325 | wording | Answer 325, line 2: rewords how the tee and claw are restricted. | (observed) |
| [`err4f5.textxt:178`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-178) 4f5.314 line 19 of answer 325 (21.11.11) | amendment | 2021-11-11 | v4f5:7.2.2.1:ans-325 | cross-ref | Answer 325, line 19: refines Section 7.1.4 to 7.1.4.2. | (observed) |
| [`err4f5.textxt:179`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-179) 4f5.314 last lines of answer 325 (21.06.30) | amendment | 2021-06-30 | v4f5:7.2.2.1:ans-325 | answer | Answer 325, last lines: five special cases become seven, with two added labels. | (observed) |
| [`err4f5.textxt:180`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-180) 4f5.315 in last paragraph of answer 327 (19.12.22) | amendment | 2019-12-22 | v4f5:7.2.2.1:ans-327 | answer | Answer 327: adds 'piano' to the lists of shapes credited to Hall and Morgan. | (observed) |
| [`err4f5.textxt:181`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-181) 4f5.318 in answer 337 (22.06.07) | amendment | 2022-06-07 | v4f5:7.2.2.1:ans-337 | figure | Answer 337: two new rear-view illustrations to clarify the first paragraph. | (observed) |
| [`err4f5.textxt:182`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-182) 4f5.318 line $-6$ of answer 337 (19.12.14) | amendment | 2019-12-14 | v4f5:7.2.2.1:ans-337 | figure | Answer 337, line -6: illustrations made darker (thicker lines). | (observed) |
| [`err4f5.textxt:183`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-183) 4f5.322 line 7 (19.12.25) | bug | 2019-12-25 | v4f5:p322:l7 | bibliography | Corrects a journal-name spelling (Budapestinensis). | (observed) |
| [`err4f5.textxt:184`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-184) 4f5.322 lines $-3$ and $-2$ of answer 346 (19.12.14) | amendment | 2019-12-14 | v4f5:7.2.2.1:ans-346 | bibliography | Answer 346: 'online 18 June 2018' becomes the published volume 61 (2019), 271-284. | (observed) |
| [`err4f5.textxt:185`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-185) 4f5.322 replacement for line $-2$ of answer 349 (20.10.18) | amendment | 2020-10-18 | v4f5:7.2.2.1:ans-349 | figure | Answer 349: line -2 replaced by a row of pictures. | (observed) |
| [`err4f5.textxt:186`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-186) 4f5.322 replacement for line $-3$ of answer 350 (20.10.18) | amendment | 2020-10-18 | v4f5:7.2.2.1:ans-350 | figure | Answer 350: line -3 replaced by a row of pictures. | (observed) |
| [`err4f5.textxt:187`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-187) 4f5.325 line 13 (20.09.25) | bug | 2020-09-25 | v4f5:p325:l13 | typo | 'planar places' becomes 'planar pieces'. | (observed) |
| [`err4f5.textxt:188`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-188) 4f5.326 replacement for the display after line 3 of part {(d)} (22.04.14) | bug | 2022-04-14 | v4f5:p326 | math | Page 326: replaces the display after line 3 of part (d) with corrected arrays. | (observed) |
| [`err4f5.textxt:189`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-189) 4f5.326 line 4 of answer 357 (20.09.28) | bug | 2020-09-28 | v4f5:7.2.2.1:ans-357 | typo | Answer 357: restores 'if' in 'if and only if'. | (observed) |
| [`err4f5.textxt:190`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-190) 4f5.330 and 331, replacement for answer 372 (21.09.18) | amendment | 2021-09-18 | v4f5:7.2.2.1:ans-372 | answer | Replaces answer 372 (pages 330-331) to match the new floorplan exercise: diagonal and antidiagonal orders, bound counts from descents and ascents. | (observed) |
| [`err4f5.textxt:191`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-191) 4f5.332 and 333, in answer 375 (20.02.10) | amendment | 2020-02-10 | v4f5:7.2.2.1:ans-375 | wording | Answer 375 (pages 332-333): 'perimeter' becomes 'semiperimeter' throughout. | (observed) |
| [`err4f5.textxt:192`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-192) 4f5.333 in answer 375{(b)} (20.02.10) | bug | 2020-02-10 | v4f5:7.2.2.1:ans-375(b) | math | Answer 375(b): h_4 becomes h_5 in four places. | (observed) |
| [`err4f5.textxt:193`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-193) 4f5.333 line 4 of answer 376 (20.02.09) | bug | 2020-02-09 | v4f5:7.2.2.1:ans-376 | math | Answer 376, line 4: corrects the formula for d in terms of w. | (observed) |
| [`err4f5.textxt:194`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-194) 4f5.333 line 3 of answer 378 (21.08.21) | improvement | 2021-08-21 | v4f5:7.2.2.1:ans-378 | wording | Answer 378, line 3: 'a subset' becomes 'a finite subset'. | (observed) |
| [`err4f5.textxt:195`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-195) 4f5.334 in answer 379 (21.05.25) | bug | 2021-05-25 | v4f5:7.2.2.1:ans-379 | math | Answer 379: h becomes 5 on line 2 and a disjunct is deleted on lines 6-7. | (observed) |
| [`err4f5.textxt:196`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-196) 4f5.335 line 4 of answer 383 (19.11.30) | improvement | 2019-11-30 | v4f5:7.2.2.1:ans-383 | wording | Answer 383: specifies the dissection is of a 92x92x92 cube. | (observed) |
| [`err4f5.textxt:197`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-197) 4f5.336 lines 5 and 8 (21.05.25) | amendment | 2021-05-25 | v4f5:p336 | figure | Page 336, lines 5 and 8: illustrations made darker. | (observed) |
| [`err4f5.textxt:198`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-198) 4f5.340 last line of answer 398 (20.03.30) | amendment | 2020-03-30 | v4f5:7.2.2.1:ans-398 | history | Answer 398: the publisher named is Ryuoh Yano, not Tatsuo Yano. | (observed) |
| [`err4f5.textxt:199`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-199) 4f5.341 lines 2 and 5 of answer 401 (21.05.25) | amendment | 2021-05-25 | v4f5:7.2.2.1:ans-401 | figure | Answer 401: illustrations made darker. | (observed) |
| [`err4f5.textxt:200`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-200) 4f5.344 replacement for answer 413 (19.12.23) | amendment | 2019-12-23 | v4f5:7.2.2.1:ans-413 | answer | Replaces answer 413 (simplified by Molinari): MATE and INNER fields and a fragment counter for building paths with exact cover. | (observed) |
| [`err4f5.textxt:201`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-201) 4f5.346 additional material for answer 416 (21.12.21) | amendment | 2021-12-21 | v4f5:7.2.2.1:ans-416 | answer | Answer 416: adds Beluhov's upper bound 11/16 for beta(2) and Mebane's 24-clue 2-homogeneous puzzle. | (observed) |
| [`err4f5.textxt:202`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-202) 4f5.346 replacement for answer 420 (21.12.20) | amendment | 2021-12-20 | v4f5:7.2.2.1:ans-420 | answer | Replaces answer 420 with Mebane's parity proof (each 2 has exactly two inside neighbours). | (observed) |
| [`err4f5.textxt:203`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-203) 4f5.346 {(originally page 347)} line $-3$ of answer 421 (20.03.30) | amendment | 2020-03-30 | v4f5:7.2.2.1:ans-421 | history | Answer 421, line -3: Ryuoh Yano, not Tatsuo Yano. | (observed) |
| [`err4f5.textxt:204`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-204) 4f5.346 {(originally page 347)} last line of answer 421 (19.12.24) | bug | 2019-12-24 | v4f5:7.2.2.1:ans-421 | bibliography | Answer 421, last line: volume 89 becomes 90. | (observed) |
| [`err4f5.textxt:205`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-205) 4f5.348 in answer 424 (22.03.30) | bug | 2022-03-30 | v4f5:7.2.2.1:ans-424 | answer | Answer 424: corrects a signature count (93659 to 93859, with a sharper condition) and a 24-bit example. | (observed) |
| [`err4f5.textxt:206`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-206) 4f5.348 replacement for lines 3--5 of answer 425 (19.12.25) | amendment | 2019-12-25 | v4f5:7.2.2.1:ans-425 | answer | Answer 425, lines 3-5: existence results for k=2..6 (credits to Ho and Goh) and Goh's constructions for k=7..10. | (observed) |
| [`err4f5.textxt:207`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-207) 4f5.348 lines 4 and 5 of answer 426 (20.03.30) | improvement | 2020-03-30 | v4f5:7.2.2.1:ans-426 | answer | Answer 426: drops the second forbidden configuration. | (observed) |
| [`err4f5.textxt:208`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-208) 4f5.349 in Fig.~A--5 (22.03.30) | bug | 2022-03-30 | v4f5:7.2.2.1:fig-A-5 | figure | Fig. A-5: flip diagrams (ii) and (iii) vertically so their clues are subsets of (i). | (observed) |
| [`err4f5.textxt:209`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-209) 4f5.349 replacement for {(xx), (xxi), (xxii)} in Fig.~A--5 (19.12.24) | bug | 2019-12-24 | v4f5:7.2.2.1:fig-A-5 | figure | Fig. A-5: replaces diagrams (xx)-(xxii). | (observed) |
| [`err4f5.textxt:210`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-210) 4f5.353 last line of answer 438 (21.11.11) | amendment | 2021-11-11 | v4f5:7.2.2.1:ans-438 | cross-ref | Answer 438: refines Section 7.1.4 to 7.1.4.2. | (observed) |
| [`err4f5.textxt:211`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-211) 4f5.355 line 14 of answer 445 (19.12.04) | bug | 2019-12-04 | v4f5:7.2.2.1:ans-445 | typo | Answer 445: fixes the font span on 'MCC problem'. | (observed) |
| [`err4f5.textxt:212`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-212) 4f5.356 three new lines for the end of answer 449 (20.02.07) | amendment | 2020-02-07 | v4f5:7.2.2.1:ans-449 | answer | Answer 449: adds McDonald's 2019 record literary hitori nugget (12x5, from Martin Chuzzlewit). | (observed) |
| [`err4f5.textxt:213`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-213) 4f5.359 two new answers for exercise 416 (21.12.21) | amendment | 2021-12-21 | v4f5:7.2.2.1:ans-416 | answer | Page 359: two new answers (pictures) for exercise 416. | (observed) |
| [`err4f5.textxt:214`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-214) 4f5.360 include a missing answer (21.05.25) | amendment | 2021-05-25 | v4f5:p360 | figure | Page 360: includes a missing answer picture, captioned with a pointer to answer 431; which answer it belongs to is not stated. | (provisional) |
| [`err4f5.textxt:40`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-40) 4f5.64 line 2 before {\eq(5)} (20.08.17) | amendment | 2020-08-17 | v4f5:7.2.2.1:eq-5 | wording | Line 2 before (5): the task is to find all subsets rather than a subset (of options forming an exact cover). | (observed) |
| [`err4f5.textxt:41`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-41) 4f5.65, replacement for the third bullet point in {\eq(9)} (20.08.17) | amendment | 2020-08-17 | v4f5:7.2.2.1:eq-9 | algorithm | Replaces the third bullet of the recursive exact-cover procedure (9): for each deleted option containing i, cover its other items and recursively extend solutions. | (observed) |
| [`err4f5.textxt:42`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-42) 4f5.66 just before Table 1 (20.01.01) | improvement | 2020-01-01 | v4f5:7.2.2.1:table-1 | wording | Just before Table 1: unused fields 'can contain anything'. | (observed) |
| [`err4f5.textxt:43`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-43) 4f5.66 first line of cover$(i)$ (20.01.01) | improvement | 2020-01-01 | v4f5:p66 | wording | First line of the cover(i) routine: rewords the note on local variables (undeclared variables like p, l, r are local). | (observed) |
| [`err4f5.textxt:44`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-44) 4f5.71 line 6 (19.11.29) | improvement | 2019-11-29 | v4f5:p71:l6 | wording | 'amendment of' becomes 'amendment to'. | (observed) |
| [`err4f5.textxt:45`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-45) 4f5.78 line 6 before {\eq(37)} (20.11.21) | improvement | 2020-11-21 | v4f5:7.2.2.1:eq-37 | wording | Line 6 before (37): specifies consecutive letters from O to Z. | (observed) |
| [`err4f5.textxt:46`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-46) 4f5.84 line 24 (21.06.22) | bug | 2021-06-22 | v4f5:p84:l24 | math | Corrects one digit group in a displayed string (000 becomes 001). | (observed) |
| [`err4f5.textxt:47`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-47) 4f5.84 line $-2$ (19.12.21) | amendment | 2019-12-21 | v4f5:p84:l-2 | cross-ref | Widens a cross-reference range from exercises 325-345 to 324-350. | (observed) |
| [`err4f5.textxt:48`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-48) 4f5.87 line 4 after {\eq(49)} (20.03.27) | amendment | 2020-03-27 | v4f5:7.2.2.1:eq-49 | cross-ref | Line 4 after (49): a field is never examined except in printouts (pointing to answer 12). | (observed) |
| [`err4f5.textxt:49`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-49) 4f5.87 line 7 of Table 2 (21.09.19) | amendment | 2021-09-19 | v4f5:7.2.2.1:table-2 | table | Table 2, line 7: the LEN(x) row label also names TOP(x). | (observed) |
| [`err4f5.textxt:50`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-50) 4f5.87 new line for nodes $x=0, 1, 2, 3, 4, 5, 6$ in Table 2 (20.03.27) | amendment | 2020-03-27 | v4f5:7.2.2.1:table-2 | table | Table 2: adds a COLOR(x) row for header nodes 0-6 (dashes, with 0 for node 6). | (observed) |
| [`err4f5.textxt:51`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-51) 4f5.88 in first line of {\eq(55)} (20.03.27) | amendment | 2020-03-27 | v4f5:7.2.2.1:eq-55 | algorithm | Equation (55), first line: adds setting COLOR(i) to c before following DLINK(i). | (observed) |
| [`err4f5.textxt:52`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-52) 4f5.88 third line of step C5 (20.07.15) | amendment | 2020-07-15 | v4f5:7.2.2.1:alg-C | wording | Algorithm C step C5: 'covers' becomes 'commits'. | (observed) |
| [`err4f5.textxt:53`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-53) 4f5.88 third line of step C6 (20.07.15) | amendment | 2020-07-15 | v4f5:7.2.2.1:alg-C | wording | Algorithm C step C6: 'uncovers' becomes 'uncommits'. | (observed) |
| [`err4f5.textxt:54`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-54) 4f5.96 line 1 (20.07.15) | amendment | 2020-07-15 | v4f5:p96:l1 | wording | 'partially covers' becomes 'commits', in line with the new term. | (observed) |
| [`err4f5.textxt:55`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-55) 4f5.96 line 4 of step M7 (20.07.15) | amendment | 2020-07-15 | v4f5:7.2.2.1:alg-M | wording | Algorithm M step M7: 'uncovers' becomes 'uncovers or uncommits'. | (observed) |
| [`err4f5.textxt:56`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-56) 4f5.100 line 9 (22.07.11) | bug | 2022-07-11 | v4f5:p100:l9 | cross-ref | Corrects a cross-reference from exercise 188 to 189. | (observed) |
| [`err4f5.textxt:57`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-57) 4f5.102 line 6 (21.07.10) | bug | 2021-07-10 | v4f5:p102:l6 | typo | Spelling: 'evenually' becomes 'eventually'. | (observed) |
| [`err4f5.textxt:58`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-58) 4f5.107 line 19 (20.03.07) | bug | 2020-03-07 | v4f5:p107:l19 | wording | Deletes a sentence claiming further simplifications arise. | (observed) |
| [`err4f5.textxt:59`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-59) 4f5.110 line 1 after {\eq(108)} (21.12.23) | amendment | 2021-12-23 | v4f5:7.2.2.1:eq-108 | wording | Line 1 after (108): the period ending a statement about Sigma_1 and Sigma_2 becomes an exclamation mark. | (observed) |
| [`err4f5.textxt:60`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-60) 4f5.113 line 7 (22.02.26) | bug | 2022-02-26 | v4f5:p113:l7 | typo | 'belongs of' becomes 'belongs to'. | (observed) |
| [`err4f5.textxt:61`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-61) 4f5.122 last two lines of exercise 2 (20.10.24) | improvement | 2020-10-24 | v4f5:7.2.2.1:ex-2 | exercise | Exercise 2: rewords its last two lines to say the deleted elements a_1..a_k are undeleted in exactly the same order. | (observed) |
| [`err4f5.textxt:62`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-62) 4f5.126 in exercise 49 (21.08.09) | bug | 2021-08-09 | v4f5:7.2.2.1:ex-49 | figure | Exercise 49: the bipartite graph in the illustration should have an edge between u_7 and v_1. | (observed) |
| [`err4f5.textxt:63`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-63) 4f5.127 last sentence of exercise 53 (22.03.21) | amendment | 2022-03-21 | v4f5:7.2.2.1:ex-53 | exercise | Exercise 53: makes the final request precise: show that exactly 13 essentially different 4-clue shidoku puzzles have a unique solution. | (observed) |
| [`err4f5.textxt:64`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-64) 4f5.127 line 1 of exercise 57 (21.09.10) | bug | 2021-09-10 | v4f5:7.2.2.1:ex-57 | math | Exercise 57: a count stated as exactly 27 becomes 'at most'. | (observed) |
| [`err4f5.textxt:65`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-65) 4f5.130 last line of exercise 76 (21.09.19) | amendment | 2021-09-19 | v4f5:7.2.2.1:ex-76 | wording | Exercise 76: 'an identity element' becomes 'the identity element 0'. | (observed) |
| [`err4f5.textxt:66`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-66) 4f5.130 an additional sentence in exercise 77 (20.03.02) | amendment | 2020-03-02 | v4f5:7.2.2.1:ex-77 | new-text | Exercise 77: adds a sentence defining when graph G is said to be embedded in H. | (observed) |
| [`err4f5.textxt:67`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-67) 4f5.133 in exercise {103(b) } (22.03.30) | amendment | 2022-03-30 | v4f5:7.2.2.1:ex-103(b) | wording | Exercise 103(b): asks for the number of inequivalent solutions. | (observed) |
| [`err4f5.textxt:68`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-68) 4f5.135 line 1 of exercise 116 (21.05.25) | amendment | 2021-05-25 | v4f5:7.2.2.1:ex-116 | wording | Exercise 116, line 1: names the graph G. | (observed) |
| [`err4f5.textxt:69`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-69) 4f5.135 better illustrations in exercise 116 (20.02.19) | amendment | 2020-02-19 | v4f5:7.2.2.1:ex-116 | figure | Exercise 116: better illustrations for the patterns M_2, M_3, M_4. | (observed) |
| [`err4f5.textxt:70`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-70) 4f5.136 in exercise 123 (21.12.23) | bug | 2021-12-23 | v4f5:7.2.2.1:ex-123 | math | Exercise 123: 'into m parts' becomes 'into parts', and a missing plus sign is restored in a sum of Stirling-number terms. | (observed) |
| [`err4f5.textxt:71`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-71) 4f5.144 correction to puzzle {(ii)} in exercise 173 (19.12.04) | bug | 2019-12-04 | v4f5:7.2.2.1:ex-173 | figure | Exercise 173: corrects puzzle diagram (ii) and the stated counts of given and deducible cells. | (observed) |
| [`err4f5.textxt:72`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-72) 4f5.144 rewording of exercise 177 (21.11.17) | bug | 2021-11-17 | v4f5:7.2.2.1:ex-177 | exercise | Exercise 177 [M21] reworded: generate partitions (and distinct-part multipartitions) of a multiset with s singletons and t doubletons via Algorithm 7.2.1.5M. | (observed) |
| [`err4f5.textxt:73`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-73) 4f5.148 in exercise 208 (21.12.19) | improvement | 2021-12-19 | v4f5:7.2.2.1:ex-208 | wording | Exercise 208: swaps the order in which two example option strings are listed. | (observed) |
| [`err4f5.textxt:74`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-74) 4f5.150 in exercise 225 (21.12.08) | amendment | 2021-12-08 | v4f5:7.2.2.1:ex-225 | wording | Exercise 225: specifies the 'one-sided' 6x15 case. | (observed) |
| [`err4f5.textxt:75`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-75) 4f5.150 in exercise 235 (20.10.18) | bug | 2020-10-18 | v4f5:7.2.2.1:ex-235 | math | Exercise 235: a cost formula gains a factor 4 ($4d(i,j)^4). | (observed) |
| [`err4f5.textxt:76`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-76) 4f5.152 line 2 of exercise 252 (22.07.25) | bug | 2022-07-25 | v4f5:7.2.2.1:ex-252 | algorithm | Exercise 252, line 2: ROOT(0) becomes RLINK(0). | (observed) |
| [`err4f5.textxt:77`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-77) 4f5.155 line 1 of exercise 281 (20.09.02) | bug | 2020-09-02 | v4f5:7.2.2.1:ex-281 | typo | Exercise 281: restores a missing parenthesis in (2n+1)x(2n+1). | (observed) |
| [`err4f5.textxt:78`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-78) 4f5.155 line 3 of exercise 284 (21.05.25) | improvement | 2021-05-25 | v4f5:7.2.2.1:ex-284 | exercise | Exercise 284: the two named pentomino sets change to {O,P,U,V} and {P,R,T,U}. | (observed) |
| [`err4f5.textxt:79`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-79) 4f5.161 replacement for lines 4--6 of exercise 139 (22.02.08) | bug | 2022-02-08 | v4f5:7.2.2.1:ex-319 | figure | Polyaboloes exercise on page 161 (its head says exercise 139; page and draft show exercise 319): replaces lines 4-6 with corrected diabolo pictures and notes that each n-abolo scaled by sqrt 2 is a 2n-abolo. | (observed) |
| [`err4f5.textxt:80`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-80) 4f5.161 changes to exercise 322 (22.06.07) | amendment | 2022-06-07 | v4f5:7.2.2.1:ex-322 | figure | Exercise 322: new wording counting monosticks, disticks and tristicks shown in white around the sixteen tetrasticks, with a recoloured illustration. | (observed) |
| [`err4f5.textxt:81`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-81) 4f5.164 in exercise 337 (22.03.17) | bug | 2022-03-17 | v4f5:7.2.2.1:ex-337 | wording | Exercise 337: swaps 'right-handed' and 'left-handed' on lines 4-5. | (observed) |
| [`err4f5.textxt:82`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-82) 4f5.165 the illustrations in exercise {341(a)} and 345 (21.05.25) | bug | 2021-05-25 | v4f5:7.2.2.1:ex-341(a) | figure | Exercises 341(a) and 345: darker cubies should be much darker in the illustrations (as in the colour draft). | (observed) |
| [`err4f5.textxt:83`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-83) 4f5.169 and 170, replacement for exercise 372 (21.09.10) | amendment | 2021-09-10 | v4f5:7.2.2.1:ex-372 | new-exercise | Replaces exercise 372 with an M35 exercise on floorplans: adjacency relations of rooms and bounds, and the twin-tree representation. | (observed) |
| [`err4f5.textxt:84`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-84) 4f5.170 and 171, in exercise 375 (20.02.10) | amendment | 2020-02-10 | v4f5:7.2.2.1:ex-375 | wording | Exercise 375 (pages 170-171): 'perimeter' becomes 'semiperimeter (height plus width)'. | (observed) |
| [`err4f5.textxt:85`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-85) 4f5.172, append new sentence to exercise 387 (20.10.27) | amendment | 2020-10-27 | v4f5:7.2.2.1:ex-387 | new-text | Exercise 387: adds that mirror reflection is not a legal polycube symmetry (L-twist differs from R-twist). | (observed) |
| [`err4f5.textxt:86`](https://spin-arb.github.io/knuth-fascicles/errata/#err4f5-textxt-86) 4f5.180 corrected diagram in exercise 433 (21.05.25) | bug | 2021-05-25 | v4f5:7.2.2.1:ex-433 | figure | Exercise 433: corrected diagram. | (observed) |

← [§7.2.2 Backtrack programming](@works/v4f5/7.2.2/) · [v4f5 contents](@works/v4f5/#contents)
