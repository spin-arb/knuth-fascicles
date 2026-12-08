# §7.2.1.5 Generating all set partitions · v4f3

> Section 7.2.1.5, Generating all set partitions, in Volume 4, Fascicle 3 (v4f3) of The Art of Computer Programming: 2 algorithms, 4 figures, 1 table, 82 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 3, §7.2.1.5, pp. 61-86. Inventory record v4f3:7.2.1.5: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/

- **Record**: `v4f3:7.2.1.5` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f3/7.2.1.5.toml))
- **Pages**: pp. 61–86
- **Exercises**: pp. 77–86
- **Answers**: pp. 124–143
- **Edition**: v4f3 printed fascicle 2005 (err4f3 page keys; errata to 2010)
- **Incorporated into**: v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f3 rows mark changes 'v4a 1st printing'
- **Drafted in**: pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f3.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f3-textxt); [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz); [`research/inventory/v4f3-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/page-zones.tsv); [`research/inventory/v4f3-printed-units/data/errata-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/errata-anchors.tsv); [`research/inventory/v4f3-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/item-alignment.tsv)

Printed v4f3 Generating all set partitions: located through the pf3b draft (pf3b zeroth printing (revision 15), 31 Mar 2005) with page offsets measured by err4f3 anchors (text +36; answers 65-84 +59 (observed); 17 exact anchors, 0 divergence(s)). 37 err4f3 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. The illustration in exercise 28 (draft folios 44-45, captioned 'Fig. 35' a second time in the draft and missing from the pf3b record) is the figure err4f3.textxt:99-101 and :178 renumber to 56 (36 in first-printing numbering); it is located at pp.80-81 here as v4f3:7.2.1.5:fig-56.

Same section number in other works: pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/), v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 63 | Gray codes for set partitions  | draft pf3b p.27; zone offset +36 (observed zone 7.2.1.5:text) |
| 64 | The number of set partitions  | draft pf3b p.28; zone offset +36 (observed zone 7.2.1.5:text) |
| 65 | ‡ Asymptotic estimates (starred)  | draft pf3b p.29; zone offset +36 (observed zone 7.2.1.5:text) |
| 72 | ‡ Random set partitions (starred)  | draft pf3b p.36; zone offset +36 (observed zone 7.2.1.5:text) |
| 74 | ‡ Partitions of a multiset (starred)  | draft pf3b p.38; zone offset +36 (observed zone 7.2.1.5:text) |
| 77 | Exercises  | draft pf3b p.41; zone offset +36 (observed zone 7.2.1.5:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#alg-H) | Restricted growth strings in lexicographic order | 62 | H1–H6 (6 steps) | (provisional) | draft pf3b:7.2.1.5:alg-H p.26; zone offset +36 (observed zone 7.2.1.5:text) |
| [Algorithm M](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#alg-M) | Multipartitions in decreasing lexicographic order | 75 | M1–M6 (6 steps) | (observed) | draft pf3b:7.2.1.5:alg-M p.39; errata err4f3.textxt:97 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#fig-53) | Fig. 33 in the first printing (provisional); Fig. 53 after err4f3.textxt:21 | 66 | (provisional) | draft pf3b:7.2.1.5:fig-33 p.30; zone offset +36 (observed zone 7.2.1.5:text) |
| [Fig. 54](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#fig-54) | Fig. 34 in the first printing (provisional); Fig. 54 after err4f3.textxt:21 | 70 | (provisional) | draft pf3b:7.2.1.5:fig-34 p.34; zone offset +36 (observed zone 7.2.1.5:text) |
| [Fig. 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#fig-55) | Fig. 35 in the first printing (provisional); Fig. 55 after err4f3.textxt:21 | 73 | (provisional) | draft pf3b:7.2.1.5:fig-35 p.37; zone offset +36 (observed zone 7.2.1.5:text) |
| [Fig. 56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#fig-56) | Fig. 36 in the first printing (provisional); Fig. 56 after err4f3.textxt:21 | 81 | (observed) | draft pf3b:7.2.1.5 folios 44-45 (not in the draft record) p.45; errata err4f3.textxt:99, err4f3.textxt:100, err4f3.textxt:101 |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/#table-1) | – | 77 | (provisional) | draft pf3b:7.2.1.5:table-1 p.41; zone offset +36 (observed zone 7.2.1.5:text) |

## Exercises

- **Count**: unknown
- **Ranges**: 1-82

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5h/), [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5m/), [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bell-number/), [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-partition/), [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/random-set-partition/), [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/restricted-growth-string/), [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/), [Gray codes for set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition-gray-code/), [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-subset-number/)
- **Uses**: [z-nomial (Gaussian binomial) coefficient](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/gaussian-binomial-coefficient/), [Stirling's approximation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stirling-approximation/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | exercise 7.2.1.5-63 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | section 7.2.1.5 |
| pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) | section 7.2.1.5 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4a/7.2.1.6/) | exercise 7.2.1.5-12 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.5H |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | algorithm 7.2.1.5M |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.5-27 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 7.2.1.5-35 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 7.2.1.5M |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | exercise 7.2.1.5-29 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | section 7.2.1.5 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.2.1.5 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.2.1.5 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.2.1.5 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.2.1.5 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) | exercise 7.2.1.5-51 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f3.textxt:175`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-175) 4f3.125 line 4 of answer 7 (07.04.25) | amendment | 2007-04-25 | v4f3:7.2.1.5:ans-7 | bibliography | Citation in answer 7 completed with Discrete Math. volume and pages. | (observed) |
| [`err4f3.textxt:176`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-176) 4f3.131 lines 5--7 (07.04.25) | amendment | 2007-04-25 | v4f3:p131:l5 | bibliography | Replaces a forthcoming preprint citation by the Transactions AMS reference. | (observed) |
| [`err4f3.textxt:177`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-177) 4f3.131 line $-2$ of answer 27 (05.11.05) | amendment | 2005-11-05 | v4f3:7.2.1.5:ans-27 | bibliography | Adds Berele (1986) before Fomin in answer 27. | (observed) |
| [`err4f3.textxt:178`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-178) 4f3.132 line 3 of answer 29 (08.06.06) | bug | 2008-06-06 | v4f3:7.2.1.5:ans-29 | figure | Reference to a figure changes from 35 to 56. | (observed) |
| [`err4f3.textxt:179`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-179) 4f3.132 line 23 of answer 29 (06.06.27) | bug | 2006-06-27 | v4f3:7.2.1.5:ans-29 | wording | Adds an emphasized "Notes:" label before a remark. | (observed) |
| [`err4f3.textxt:180`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-180) 4f3.134 last line of answer 35 (08.10.19) | bug | 2008-10-19 | v4f3:7.2.1.5:ans-35 | bibliography | Journal year 1954 corrected to 1952. | (observed) |
| [`err4f3.textxt:181`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-181) 4f3.138 line $-4$ of answer 53 (08.06.06) | bug | 2008-06-06 | v4f3:7.2.1.5:ans-53 | bibliography | Opening bracket added before Chebyshev's citation. | (observed) |
| [`err4f3.textxt:182`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-182) 4f3.141 lines 2 and 3 of answer 68 (07.01.18) | amendment | 2007-01-18 | v4f3:7.2.1.5:ans-68 | new-text | Replaces the maximum-level statement with the values of l+1 and b at the maximum and advises ordering multiplicities. | (observed) |
| [`err4f3.textxt:183`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-183) 4f3.142 bottom line of answer 76 (10.06.17) | bug | 2010-06-17 | v4f3:7.2.1.5:ans-76 | cross-ref | Exercise 75 becomes 73. | (observed) |
| [`err4f3.textxt:184`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-184) 4f3.143 replacement for domino displays in answer 82 (05.09.17) | bug | 2005-09-17 | v4f3:7.2.1.5:ans-82 | figure | Replacement for domino displays in answer 82. | (observed) |
| [`err4f3.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-82) 4f3.62 line 18 (05.10.30) | improvement | 2005-10-30 | v4f3:p62:l18 | wording | Adds "of nonnegative integers" to a description of the sequences. | (observed) |
| [`err4f3.textxt:83`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-83) 4f3.63 an explanatory sentence to follow \eq(9) (08.02.09) | amendment | 2008-02-09 | v4f3:7.2.1.5:eq-9 | new-text | Adds a sentence explaining how the sequence starts and which two forms alternate as j decreases. | (observed) |
| [`err4f3.textxt:84`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-84) 4f3.64 line $-9$ (10.10.09) | amendment | 2010-10-09 | v4f3:p64:l-9 | bibliography | A journal citation gains its series designation (2). | (observed) |
| [`err4f3.textxt:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-85) 4f3.67 line 2 (08.11.30) | amendment | 2008-11-30 | v4f3:p67:l2 | math | The complex-norm expression is changed to use absolute values of the real and imaginary parts. | (observed) |
| [`err4f3.textxt:86`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-86) 4f3.67 lines 6 and 7 (10.11.08) | bug | 2010-11-08 | v4f3:p67:l6 | math | The approximation criterion is restated with absolute-value sums over B and C and the sum over A union C. | (observed) |
| [`err4f3.textxt:87`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-87) 4f3.67 line 14 (05.08.23) | bug | 2005-08-23 | v4f3:p67:l14 | math | The sign of an exponent in an error term is corrected. | (observed) |
| [`err4f3.textxt:88`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-88) 4f3.67 line $-3$ (08.11.30) | amendment | 2008-11-30 | v4f3:p67:l-3 | math | A big-O exponent is tightened to 9epsilon-2. | (observed) |
| [`err4f3.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-89) 4f3.68 on the line following {\eq(23)} (05.09.17) | improvement | 2005-09-17 | v4f3:7.2.1.5:eq-23 | wording | Clarifies that the saddle point is for the new integrand. | (observed) |
| [`err4f3.textxt:90`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-90) 4f3.69 line $-2$ (10.06.17) | improvement | 2010-06-17 | v4f3:p69:l-2 | math | A list of coefficients is replaced by scaled forms b_k/n^k. | (observed) |
| [`err4f3.textxt:91`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-91) 4f3.72 line $-20$ (09.05.14) | bug | 2009-05-14 | v4f3:p72:l-20 | cross-ref | Cross-reference moves from equation (47) to (46). | (observed) |
| [`err4f3.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-92) 4f3.74 line 18 (09.05.14) | improvement | 2009-05-14 | v4f3:p74:l18 | wording | Phrase "k-block partition" replaced by "set partition that has k blocks". | (observed) |
| [`err4f3.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-93) 4f3.74 line $-8$ (10.10.18) | amendment | 2010-10-18 | v4f3:p74:l-8 | wording | Phrase "different multisets" becomes "types of multisets". | (observed) |
| [`err4f3.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-94) 4f3.75 line 22 (08.02.08) | improvement | 2008-02-08 | v4f3:p75:l22 | wording | "Simple" softened to "fairly simple". | (observed) |
| [`err4f3.textxt:95`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-95) 4f3.75 replacement for {\eq(57)} (07.01.18) | bug | 2007-01-18 | v4f3:7.2.1.5:eq-57 | table | Replacement for the worked table (57) of Algorithm M values. | (observed) |
| [`err4f3.textxt:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-96) 4f3.75 line $-2$ (07.01.18) | bug | 2007-01-18 | v4f3:p75:l-2 | math | Index ranges of c, u, v are extended from n to mn. | (observed) |
| [`err4f3.textxt:97`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-97) 4f3.76 restatement of step M2 (08.02.09) | amendment | 2008-02-09 | v4f3:7.2.1.5:alg-M | algorithm | Restates step M2 as an explicit loop with a flag for the case u_k = 0. | (observed) |
| [`err4f3.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-98) 4f3.76 line 25 (07.01.18) | amendment | 2007-01-18 | v4f3:p76:l25 | cross-ref | Adds a pointer to exercise 68. | (observed) |
| [`err4f3.textxt:99`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-99) 4f3.80 line $-3$ (08.06.06) | bug | 2008-06-06 | v4f3:7.2.1.5:fig-56 | figure | A figure number inside the text of the exercises changes from 35 to 56. | (provisional) |
| [`err4f3.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-100) 4f3.81 caption to the illustration (08.06.06) | bug | 2008-06-06 | v4f3:7.2.1.5:fig-56 | figure | Caption of the same figure changes from 35 to 56. | (provisional) |
| [`err4f3.textxt:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-101) 4f3.81 line 3 after the illustration (08.06.06) | bug | 2008-06-06 | v4f3:7.2.1.5:fig-56 | figure | A reference to the figure after it changes from 35 to 56. | (provisional) |
| [`err4f3.textxt:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-102) 4f3.81 line 7 after the illustration (10.06.17) | improvement | 2010-06-17 | v4f3:p81:l7 | wording | "Ferrers diagram" is replaced by "tableau shape". | (observed) |
| [`err4f3.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-103) 4f3.81 in exercise 29 (10.06.06) | bug | 2010-06-06 | v4f3:7.2.1.5:ex-29 | exercise | Two corrections in exercise 29: a nonnegativity condition on the last part and the exponent of y. | (observed) |
| [`err4f3.textxt:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-104) 4f3.82 bottom line of exercise 29 (10.05.14) | bug | 2010-05-14 | v4f3:7.2.1.5:ex-29 | exercise | Multisets in exercise 29's last line are rewritten with shifts a_j+j instead of a_j+m-j+1. | (observed) |
| [`err4f3.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-105) 4f3.85 line 3 of exercise 63 (06.07.01) | bug | 2006-07-01 | v4f3:7.2.1.5:ex-63 | exercise | A factor (1-z) in exercise 63 becomes (z-1). | (observed) |
| [`err4f3.textxt:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-106) 4f3.85 line 1 of exercise 68 (07.01.18) | amendment | 2007-01-18 | v4f3:7.2.1.5:ex-68 | exercise | Exercise 68 now asks how large variables l and b get, rated 21 rather than the stack size. | (observed) |
| [`err4f3.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-107) 4f3.85 line 1 of exercise 69 (08.02.09) | amendment | 2008-02-09 | v4f3:7.2.1.5:ex-69 | exercise | Rating of exercise 69 raised. | (observed) |
| [`err4f3.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-108) 4f3.86 replacement for dominoes in exercise 82 (05.09.17) | bug | 2005-09-17 | v4f3:7.2.1.5:ex-82 | figure | Replacement for the domino displays in exercise 82. | (observed) |

← [§7.2.1.4 Generating all partitions](@works/v4f3/7.2.1.4/) · [v4f3 contents](@works/v4f3/#contents)
