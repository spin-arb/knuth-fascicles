# §7.2.1.4 Generating all partitions · v4f3

> Section 7.2.1.4, Generating all partitions, in Volume 4, Fascicle 3 (v4f3) of The Art of Computer Programming: 2 algorithms, 5 theorems, 5 figures, 3 tables, 72 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 3, §7.2.1.4, pp. 36-61. Inventory record v4f3:7.2.1.4: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/

- **Record**: `v4f3:7.2.1.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f3/7.2.1.4.toml))
- **Pages**: pp. 36–61
- **Exercises**: pp. 53–61
- **Answers**: pp. 110–124
- **Edition**: v4f3 printed fascicle 2005 (err4f3 page keys; errata to 2010)
- **Incorporated into**: v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4a/7.2.1.4/) — provisional; Fascicles 0-4 became Volume 4A (2011); err4f3 rows mark changes 'v4a 1st printing'
- **Standing**: (provisional)
- **Evidence**: [err4f3.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-err4f3-textxt); [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc3b-ps-gz); [`research/inventory/v4f3-printed-units/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/page-zones.tsv); [`research/inventory/v4f3-printed-units/data/errata-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/errata-anchors.tsv); [`research/inventory/v4f3-printed-units/data/item-alignment.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-printed-units/data/item-alignment.tsv)

Printed v4f3 Generating all partitions: located through the pf3b draft (pf3b zeroth printing (revision 15), 31 Mar 2005) with page offsets measured by err4f3 anchors (text +36; answers 51-65 +59 (observed); 67 exact anchors, 1 divergence(s)). 91 err4f3 rows locate in this unit. Item lettering and pages are the draft's carried over by offset unless an erratum names the item; the printed text was not read. Divergence kept: err4f3.textxt:67 keys 'new rating for exercise 19' to p.54, while the draft has exercise 19 on folio 19 (p.55 by +36) and :66 and :68 put exercises 18 and 21 on p.55; not explained. Answer 72 (Bulgarian solitaire, :173) is a later-printing insertion that renumbers the old 72 to 73 (:174 'formerly 72', matched against draft answer 72 on p.124); the first printing follows the draft's 72.

Same section number in other works: pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.4/), v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4a/7.2.1.4/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 37 | Generating all partitions of an integer  | draft pf3b p.1; zone offset +36 (observed zone 7.2.1.4:text) |
| 39 | Other representations of partitions  | draft pf3b p.3; zone offset +36 (observed zone 7.2.1.4:text) |
| 41 | The number of partitions  | draft pf3b p.5; zone offset +36 (observed zone 7.2.1.4:text) |
| 45 | The number of parts  | draft pf3b p.9; zone offset +36 (observed zone 7.2.1.4:text) |
| 49 | Analysis of the algorithms  | draft pf3b p.13; zone offset +36 (observed zone 7.2.1.4:text) |
| 51 | ‡ A Gray code for partitions (starred)  | draft pf3b p.15; zone offset +36 (observed zone 7.2.1.4:text) |
| 53 | Exercises  | draft pf3b p.17; zone offset +36 (observed zone 7.2.1.4:text) |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#alg-P) | Partitions in reverse lexicographic order | 38 | P1–P6 (6 steps) | (observed) | draft pf3b:7.2.1.4:alg-P p.2; errata err4f3.textxt:34, err4f3.textxt:35 |
| [Algorithm H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#alg-H) | Partitions into m parts | 38 | H1–H6 (6 steps) | (observed) | draft pf3b:7.2.1.4:alg-H p.2; errata err4f3.textxt:36, err4f3.textxt:37 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#thm-D) | – | 44 | (provisional) | draft pf3b:7.2.1.4:thm-D p.8; zone offset +36 (observed zone 7.2.1.4:text) |
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#thm-E) | – | 46 | (provisional) | draft pf3b:7.2.1.4:thm-E p.10; zone offset +36 (observed zone 7.2.1.4:text) |
| [Theorem C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#thm-C) | – | 49 | (provisional) | draft pf3b:7.2.1.4:thm-C p.13; zone offset +36 (observed zone 7.2.1.4:text) |
| [Theorem H](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#thm-H) | – | 50 | (provisional) | draft pf3b:7.2.1.4:thm-H p.14; zone offset +36 (observed zone 7.2.1.4:text) |
| [Theorem S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#thm-S) | – | 53 | (provisional) | draft pf3b:7.2.1.4:thm-S p.17; zone offset +36 (observed zone 7.2.1.4:text) |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 48](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#fig-48) | Fig. 28 in the first printing (provisional); Fig. 48 after err4f3.textxt:21 | 40 | (provisional) | draft pf3b:7.2.1.4:fig-28 p.4; zone offset +36 (observed zone 7.2.1.4:text) |
| [Fig. 49](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#fig-49) | Fig. 29 in the first printing (provisional); Fig. 49 after err4f3.textxt:21 | 47 | (provisional) | draft pf3b:7.2.1.4:fig-29 p.11; zone offset +36 (observed zone 7.2.1.4:text) |
| [Fig. 50](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#fig-50) | Fig. 30 in the first printing (provisional); Fig. 50 after err4f3.textxt:21 | 48 | (provisional) | draft pf3b:7.2.1.4:fig-30 p.12; zone offset +36 (observed zone 7.2.1.4:text) |
| [Fig. 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#fig-51) | Fig. 31 in the first printing (provisional); Fig. 51 after err4f3.textxt:21 | 48 | (provisional) | draft pf3b:7.2.1.4:fig-31 p.12; zone offset +36 (observed zone 7.2.1.4:text) |
| [Fig. 52](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#fig-52) | Fig. 32 in the first printing (provisional); Fig. 52 after err4f3.textxt:21 | 59 | (provisional) | draft pf3b:7.2.1.4:fig-32 p.23; zone offset +36 (observed zone 7.2.1.4:text) |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#table-1) | – | 36 | (provisional) | draft pf3b:7.2.1.4:table-1 p.0; zone offset +36 (observed zone 7.2.1.4:text) |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#table-2) | – | 46 | (observed) | draft pf3b:7.2.1.4:table-2 p.10; errata err4f3.textxt:52 |
| [Table 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/#table-3) | – | 51 | (observed) | draft pf3b:7.2.1.4:table-3 p.15; errata err4f3.textxt:59 |

## Exercises

- **Count**: unknown
- **Ranges**: 1-72

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f3/7.2.1.4/exercises/).

## Concepts

- **Concept records locating it here**: [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/algorithm-7-2-1-4h/), [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/algorithm-7-2-1-4p/), [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/conjugate-partition/), [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/ferrers-diagram/), [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/integer-partition/), [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/majorization/), [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/partition-function/), [Gray codes for integer partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/partition-gray-code/), [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/partition-into-m-parts/), [Euler's pentagonal number theorem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/pentagonal-number-theorem/), [Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4c/), [Theorem 7.2.1.4D (Dedekind's functional equation for P(z))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4d/), [Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4e/), [Theorem 7.2.1.4H (cost bound for Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4h/), [Theorem 7.2.1.4S (Savage's Gray paths for partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-2-1-4s/)

Basis of the list: concepts are recorded against the draft unit pf3b:7.2.1.4; not restated here

## Cited from

| Section | Reference as printed |
|---|---|
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf0a/7/) | exercise 7.2.1.4-55 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf0a/7/) | exercise 7.2.1.4-57 |
| pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf0a/7/) | section 7.2.1.4 |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.5/) | exercise 7.2.1.4-55 |
| pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf3b/7.2.1.5/) | section 7.2.1.4 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4a/7.2.1.6/) | exercise 7.2.1.4-47 |
| pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4a/7.2.1.6/) | exercise 7.2.1.4-55 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4b/7.2.1.7/) | algorithm 7.2.1.4H |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4b/7.2.1.7/) | algorithm 7.2.1.4P |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4b/7.2.1.7/) | exercise 7.2.1.4-31 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4b/7.2.1.7/) | section 7.2.1.4 |
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf4b/7.2.1.7/) | table 7.2.1.4-1 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf5b/7.2.2/) | exercise 7.2.1.4-68 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf5c/7.2.2.1/) | section 7.2.1.4 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf6a/7.2.2.2/) | section 7.2.1.4 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/v4f6/7.2.2.2/) | section 7.2.1.4 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f3.textxt:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-136) 4f3.110 in the running headline (05.08.27) | bug | 2005-08-27 | v4f3:p110 | typo | Running headline on page 110 says 7.2.1.3; it should say 7.2.1.4. | (observed) |
| [`err4f3.textxt:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-137) 4f3.110 line 1 of answer 4 (10.06.11) | improvement | 2010-06-11 | v4f3:7.2.1.4:ans-4 | answer | Answer 4 now starts by assuming 1<=r<=n. | (observed) |
| [`err4f3.textxt:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-138) 4f3.110 simplification of step C4 in answer 5 (10.06.18) | improvement | 2010-06-18 | v4f3:7.2.1.4:ans-5 | algorithm | Step C4 of answer 5 is simplified with a bracket expression and a typo (c2 to c_2) fixed. | (observed) |
| [`err4f3.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-139) 4f3.110 improved answer 6 (10.09.27) | amendment | 2010-09-27 | v4f3:7.2.1.4:ans-6 | answer | Answer 6 is rewritten as an algorithm walking the rim of the diagram, with running-time remark. | (observed) |
| [`err4f3.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-140) 4f3.110 last line of answer 8 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ans-8 | math | Last line of answer 8 now names the conjugate of the partition. | (observed) |
| [`err4f3.textxt:141`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-141) 4f3.111 line 3 of answer 11 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-11 | math | Answer 11 says infinite product with explicit factors for 10^k, 2*10^k, 5*10^k. | (observed) |
| [`err4f3.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-142) 4f3.111 replacement for answer 13 (10.09.26) | amendment | 2010-09-26 | v4f3:7.2.1.4:ans-13 | answer | Replacement answer 13: an explicit bijection with a worked example and 1882 citation. | (observed) |
| [`err4f3.textxt:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-143) 4f3.111 line 2 of answer 14 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-14 | wording | Wording fix about odd parts being centered in answer 14. | (observed) |
| [`err4f3.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-144) 4f3.111 replacement for second paragraph of answer 14 (08.06.18) | amendment | 2008-06-18 | v4f3:7.2.1.4:ans-14 | answer | Second paragraph of answer 14 is replaced with a Durfee-rectangle parametrisation of distinct parts. | (observed) |
| [`err4f3.textxt:145`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-145) 4f3.112 line 10 of answer 17 (06.10.23) | amendment | 2006-10-23 | v4f3:7.2.1.4:ans-17 | bibliography | Citation of a survey now gives volume and pages in Ramanujan Journal. | (observed) |
| [`err4f3.textxt:146`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-146) 4f3.112 line $-3$ of answer 17 (10.06.18) | bug | 2010-06-18 | v4f3:7.2.1.4:ans-17 | math | A variable r=0 becomes s=0. | (observed) |
| [`err4f3.textxt:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-147) 4f3.112 line $-3$ of answer 17 (06.07.31) | bug | 2006-07-31 | v4f3:7.2.1.4:ans-17 | typo | Stray punctuation after b_1<t removed. | (observed) |
| [`err4f3.textxt:148`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-148) 4f3.113 replacement for first paragraph of answer 23 (10.06.18) | amendment | 2010-06-18 | v4f3:7.2.1.4:ans-23 | answer | Replacement for the first paragraph of answer 23 (solution by Marc van Leeuwen) with a product identity. | (observed) |
| [`err4f3.textxt:149`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-149) 4f3.114 line 2 of answer 24 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-24 | math | The summation range in answer 24 limits k to nonnegative. | (observed) |
| [`err4f3.textxt:150`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-150) 4f3.114 line 7 of answer 24 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-24 | math | An exponent is added in a denominator in answer 24. | (observed) |
| [`err4f3.textxt:151`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-151) 4f3.114 line 4 of answer 26 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-26 | math | Exponent of e in answer 26 is corrected. | (observed) |
| [`err4f3.textxt:152`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-152) 4f3.114 Replacement for answer 27 (10.09.27) | amendment | 2010-09-27 | v4f3:7.2.1.4:ans-27 | answer | Replacement answer 27 proving the Gaussian-integral formula (28) used in the text. | (observed) |
| [`err4f3.textxt:153`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-153) 4f3.115 answer 28 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-28 | math | Variable n becomes k and an exponent condition changes from =1 to >1 in answer 28. | (observed) |
| [`err4f3.textxt:154`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-154) 4f3.115 line 7 of answer 31 (10.04.18) | improvement | 2010-04-18 | v4f3:7.2.1.4:ans-31 | notation | Subscript f_{pq} written as f_{p,q}. | (observed) |
| [`err4f3.textxt:155`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-155) 4f3.115 line 7 of answer 31 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-31 | math | A bound m/q is replaced by its floor. | (observed) |
| [`err4f3.textxt:156`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-156) 4f3.115 line 2 of answer 33 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-33 | math | m=sqrt n becomes m=floor of sqrt n. | (observed) |
| [`err4f3.textxt:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-157) 4f3.116 last line of answer 37 (06.08.26) | bug | 2006-08-26 | v4f3:7.2.1.4:ans-37 | bibliography | Italian journal name is corrected in answer 37. | (observed) |
| [`err4f3.textxt:158`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-158) 4f3.116 new answer 40 (10.09.28) | amendment | 2010-09-28 | v4f3:7.2.1.4:ans-40 | new-text | New answer 40 (generating function via a q-binomial and theorem C). | (observed) |
| [`err4f3.textxt:159`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-159) 4f3.117 new answer 43 (10.06.18) | amendment | 2010-06-18 | v4f3:7.2.1.4:ans-43 | new-text | New answer 43: the number is p(n minus k(k-1)/2). | (observed) |
| [`err4f3.textxt:160`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-160) 4f3.118 part {(e)} of answer 50 (10.05.30) | improvement | 2010-05-30 | v4f3:7.2.1.4:ans-50 | answer | Part (e) of answer 50 now explicitly continues the previous exercise. | (observed) |
| [`err4f3.textxt:161`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-161) 4f3.118 last line of answer 53 (07.02.07) | bug | 2007-02-07 | v4f3:7.2.1.4:ans-53 | math | A listed partition in answer 53 is missing an 8; one is added. | (observed) |
| [`err4f3.textxt:162`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-162) 4f3.118 part {(b)} of answer 54 (05.11.05) | bug | 2005-11-05 | v4f3:7.2.1.4:ans-54 | math | n-kl becomes n+kl in three places. | (observed) |
| [`err4f3.textxt:163`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-163) 4f3.118 line 3 of answer 54 (10.06.18) | bug | 2010-06-18 | v4f3:7.2.1.4:ans-54 | math | Subscript a'_k becomes a'_l in line 3. | (observed) |
| [`err4f3.textxt:164`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-164) 4f3.118 the end of answer 54{(c)} (05.11.05) | bug | 2005-11-05 | v4f3:7.2.1.4:ans-54 | math | Replaces the inequality chain at the end of part (c) by a corrected min-based chain. | (observed) |
| [`err4f3.textxt:165`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-165) 4f3.118 in part {(f)} of answer 54 (10.06.18) | bug | 2010-06-18 | v4f3:7.2.1.4:ans-54 | math | Part (f) is specialised to the join and illustrated with an example from Fig. 52. | (observed) |
| [`err4f3.textxt:166`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-166) 4f3.118 and 119, simplification of answer {55(a)} (10.06.11) | amendment | 2010-06-11 | v4f3:7.2.1.4:ans-55 | algorithm | Simplifies answer 55(a): defines k, l and m directly and gives the two cases for c. | (observed) |
| [`err4f3.textxt:167`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-167) 4f3.120 line $-3$ of answer 57 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-57 | cross-ref | Page range 40-70 becomes 49-70. | (observed) |
| [`err4f3.textxt:168`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-168) 4f3.121 line $-1$ of answer 59 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-59 | cross-ref | Reference to exercise 16 becomes exercise 15. | (observed) |
| [`err4f3.textxt:169`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-169) 4f3.122 line $-2$ of answer 64 (09.07.23) | amendment | 2009-07-23 | v4f3:7.2.1.4:ans-64 | bibliography | Adds an arXiv reference for a forthcoming paper. | (observed) |
| [`err4f3.textxt:170`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-170) 4f3.122 line $-7$ of answer 66 (08.09.22) | improvement | 2008-09-22 | v4f3:7.2.1.4:ans-66 | wording | Clarifies the count refers to the number of such objects. | (observed) |
| [`err4f3.textxt:171`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-171) 4f3.123 line 5 of answer 68 (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:ans-68 | math | Adds the hypothesis n>1. | (observed) |
| [`err4f3.textxt:172`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-172) 4f3.124 lines 12--13 (09.09.11) | amendment | 2009-09-11 | v4f3:p124:l12 | history | Records that the Bulgarian solitaire problem is said to come from Russia via Bulgaria and Sweden. | (observed) |
| [`err4f3.textxt:173`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-173) 4f3.124 new answer (09.09.11) | amendment | 2009-09-11 | v4f3:7.2.1.4:ans-72 | new-text | New answer 72 for the Bulgarian solitaire exercise, with a Hopkins-Sellers reference; former 72 becomes 73. | (observed) |
| [`err4f3.textxt:174`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-174) 4f3.124 line 1 of answer 73 {(formerly 72)} (07.08.21) | amendment | 2007-08-21 | v4f3:7.2.1.4:ans-73 | history | Credits R. Stanley (1972, unpublished) in answer 73, formerly 72. | (observed) |
| [`err4f3.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-30) 4f3.36 line 4 (07.08.21) | amendment | 2007-08-21 | v4f3:p36:l4 | history | Adds the source of the twelvefold table: a lecture series by Gian-Carlo Rota. | (observed) |
| [`err4f3.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-31) 4f3.37 line 12 (08.09.22) | amendment | 2008-09-22 | v4f3:p37:l12 | wording | Set partitions are said to be into nonempty, disjoint subsets. | (observed) |
| [`err4f3.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-32) 4f3.37 bottom line (05.10.24) | amendment | 2005-10-24 | v4f3:p37:l-1 | bibliography | Adds a pointer to Zoghbi and Stojmenovic (1998) for padding the array with 1s. | (observed) |
| [`err4f3.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-33) 4f3.38 line 3 (06.05.29) | amendment | 2006-05-29 | v4f3:p38:l3 | notation | Adds that a_0 is set to zero. | (observed) |
| [`err4f3.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-34) 4f3.38 replacement for step P1 (05.10.24) | amendment | 2005-10-24 | v4f3:7.2.1.4:alg-P | algorithm | Replacement text for step P1: sets a_m to 1 for m>1, then m to 1 and a_0 to 0. | (observed) |
| [`err4f3.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-35) 4f3.38 replacement for step P4 (05.10.24) | amendment | 2005-10-24 | v4f3:7.2.1.4:alg-P | algorithm | Replacement for step P4: sets a_q to 1, decrements q, increments m, returns to P3, and notes the resulting tail of ones. | (observed) |
| [`err4f3.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-36) 4f3.38 line 3 of Algorithm H (10.05.30) | amendment | 2010-05-30 | v4f3:7.2.1.4:alg-H | algorithm | Adds the remark that a sentinel value is stored just past the last part. | (observed) |
| [`err4f3.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-37) 4f3.38 better way to state step H4 (09.08.04) | improvement | 2009-08-04 | v4f3:7.2.1.4:alg-H | algorithm | Step H4 is restated as a while loop with an explanatory parenthetical about what s and j hold afterwards. | (observed) |
| [`err4f3.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-38) 4f3.39 line $-16$ (08.09.22) | improvement | 2008-09-22 | v4f3:p39:l-16 | wording | Clarifies "n-multicombinations of N" as "of N things". | (observed) |
| [`err4f3.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-39) 4f3.40 line 5 before {\eq(11)} (10.06.14) | improvement | 2010-06-14 | v4f3:p40:l-5 | wording | Replaces rows-and-columns transposition by reflecting the Ferrers diagram about its main diagonal. | (observed) |
| [`err4f3.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-40) 4f3.40 line 6 after {\eq(11)} (08.09.22) | amendment | 2008-09-22 | v4f3:p40:l6 | math | The conjugate formula gets the side condition m<n. | (observed) |
| [`err4f3.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-41) 4f3.40 line 3 before {\eq(13)} (07.08.25) | amendment | 2007-08-25 | v4f3:p40:l-3 | bibliography | Adds Comet (1959) as a reference for the representation just defined. | (observed) |
| [`err4f3.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-42) 4f3.41 line 1 (08.09.22) | amendment | 2008-09-22 | v4f3:p41:l1 | math | A path is stated to have length 2n. | (observed) |
| [`err4f3.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-43) 4f3.41 lines 10 and 11 (10.06.14) | improvement | 2010-06-14 | v4f3:p41:l10 | wording | Rephrases the definition of t as the number of distinct parts. | (observed) |
| [`err4f3.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-44) 4f3.41 line 18 (10.08.23) | amendment | 2010-08-23 | v4f3:p41:l18 | typo | A given name is respelled (Philipp becomes Philippe). | (observed) |
| [`err4f3.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-45) 4f3.42 line 1 (10.09.26) | improvement | 2010-09-26 | v4f3:p42:l1 | history | Specifies that the Jacobi identity was published in 1829. | (observed) |
| [`err4f3.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-46) 4f3.42 the line after {\eq(21)} (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:eq-21 | math | Adds the condition t>0 to the substitution z=e^{-t}. | (observed) |
| [`err4f3.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-47) 4f3.42 in {\eq(23)} (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:eq-23 | math | Equation (23) is extended to show its right-hand side as an explicit sum. | (observed) |
| [`err4f3.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-48) 4f3.43 lines 10 and 11 (10.06.14) | amendment | 2010-06-14 | v4f3:p43:l10 | wording | Lines 10-11 about a rectangle contour are replaced (new text not on the head line). | (observed) |
| [`err4f3.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-49) 4f3.43 line 15 (10.06.11) | bug | 2010-06-11 | v4f3:p43:l15 | cross-ref | The cited theorem number in an outside reference is corrected. | (observed) |
| [`err4f3.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-50) 4f3.43 replacement for lines $-11$ through $-2$ (10.09.27) | amendment | 2010-09-27 | v4f3:p43:l-11 | new-text | Replacement passage deriving the partition generating function via Poisson summation with an explicit Gaussian integral (27)-(29). | (observed) |
| [`err4f3.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-51) 4f3.45 line 3 before {\eq(40)} (06.04.18) | improvement | 2006-04-18 | v4f3:p45:l3 | wording | "By considering" becomes "by transposing". | (observed) |
| [`err4f3.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-52) 4f3.46 line 2 below Table 2 (08.03.24) | improvement | 2008-03-24 | v4f3:7.2.1.4:table-2 | notation | Spelling of Erdos adjusted to match the cited paper. | (observed) |
| [`err4f3.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-53) 4f3.47 line 2 before {\eq(47)} (08.09.22) | bug | 2008-09-22 | v4f3:7.2.1.4:eq-47 | math | Adds an error term to the stated approximation. | (observed) |
| [`err4f3.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-54) 4f3.48 line 2 after the top illustration (08.09.22) | bug | 2008-09-22 | v4f3:p48 | math | Error bound is changed to include a triple-log factor. | (observed) |
| [`err4f3.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-55) 4f3.48 the line after {\eq(50)} (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:eq-50 | math | The size condition now applies to both m and n. | (observed) |
| [`err4f3.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-56) 4f3.49 two lines before {\eq(52)} (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:eq-52 | wording | Clarifies where the comparison happens in steps P2 and P6. | (observed) |
| [`err4f3.textxt:57`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-57) 4f3.49 line $-1$ (09.05.14) | bug | 2009-05-14 | v4f3:p49:l-1 | math | A constant in an asymptotic bound is corrected. | (observed) |
| [`err4f3.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-58) 4f3.50 line 10 (08.09.22) | amendment | 2008-09-22 | v4f3:p50:l10 | math | The conjugate formula gets the side condition m<n. | (observed) |
| [`err4f3.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-59) 4f3.51 line 4 after Table~3 (10.05.30) | improvement | 2010-05-30 | v4f3:7.2.1.4:table-3 | notation | Subscript range of the partition notation is replaced by an open-ended form. | (observed) |
| [`err4f3.textxt:60`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-60) 4f3.53 bottom line (06.12.08) | bug | 2006-12-08 | v4f3:p53:l-1 | math | List of indices l_2 l_4 l_5 l_7 is missing l_6. | (observed) |
| [`err4f3.textxt:61`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-61) 4f3.54 new wording for exercise 8 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-8 | exercise | Rewords exercise 8 as asking for the rim representation of the conjugate partition. | (observed) |
| [`err4f3.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-62) 4f3.54 new wording for exercise 13 (10.09.26) | bug | 2010-09-26 | v4f3:7.2.1.4:ex-13 | exercise | Rewords exercise 13 (Franklin, 1882) as a bijection between partitions with k repeated parts and with k even parts, with an example. | (observed) |
| [`err4f3.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-63) 4f3.54 new rating for exercise 14 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-14 | exercise | Rating of exercise 14 raised. | (observed) |
| [`err4f3.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-64) 4f3.54 new wording for exercise 16 (08.09.22) | improvement | 2008-09-22 | v4f3:7.2.1.4:ex-16 | exercise | Reformulates exercise 16 as asking for a generating function in two variables of partitions by trace. | (observed) |
| [`err4f3.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-65) 4f3.55 new sentence for end of exercise {17(b)} (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-17 | exercise | Adds an example answer for t=2 at the end of part (b). | (observed) |
| [`err4f3.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-66) 4f3.55 replacement for the last line of exercise 18 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-18 | exercise | Replaces the last line of exercise 18 by a two-sided generating-function identity. | (observed) |
| [`err4f3.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-67) 4f3.54 new rating for exercise 19 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-19 | exercise | Rating of exercise 19 changed by one. | (observed) |
| [`err4f3.textxt:68`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-68) 4f3.55 line 1 of exercise 21 (08.09.22) | amendment | 2008-09-22 | v4f3:7.2.1.4:ex-21 | exercise | Exercise 21 states that the partitions are of n. | (observed) |
| [`err4f3.textxt:69`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-69) 4f3.56 in exercise 27 (10.09.27) | amendment | 2010-09-27 | v4f3:7.2.1.4:ex-27 | exercise | Exercise 27 is changed to prove (28) and its rating lowered. | (observed) |
| [`err4f3.textxt:70`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-70) 4f3.57 new wording for exercise 38 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-38 | exercise | Rewords exercise 38 as enumerating partitions with m parts and largest part l; points to (51). | (observed) |
| [`err4f3.textxt:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-71) 4f3.57 new rating for exercise 40 (10.09.28) | amendment | 2010-09-28 | v4f3:7.2.1.4:ex-40 | exercise | Rating of exercise 40 lowered. | (observed) |
| [`err4f3.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-72) 4f3.57 line 1 of exercise 40 (10.09.28) | improvement | 2010-09-28 | v4f3:7.2.1.4:ex-40 | exercise | Exercise 40 now continues exercise 38; a note says exercises 39 and 40 swap in Volume 4A. | (provisional) |
| [`err4f3.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-73) 4f3.57 new rating for exercise 43 (10.06.18) | amendment | 2010-06-18 | v4f3:7.2.1.4:ex-43 | exercise | Rating of exercise 43 lowered. | (observed) |
| [`err4f3.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-74) 4f3.57 in exercise 47 (07.02.23) | amendment | 2007-02-23 | v4f3:7.2.1.4:ex-47 | exercise | In exercise 47, a list is made open-ended and a sum's upper limit becomes infinity. | (observed) |
| [`err4f3.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-75) 4f3.58 line 3 of exercise 50 (08.09.22) | amendment | 2008-09-22 | v4f3:7.2.1.4:ex-50 | exercise | Exercise 50's condition becomes for all m>=0. | (observed) |
| [`err4f3.textxt:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-76) 4f3.58 line 1 of exercise 54 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-54 | exercise | Exercise 54 now defines majorization of one partition by another before using it. | (observed) |
| [`err4f3.textxt:77`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-77) 4f3.58 line 9 of exercise 55 (10.06.11) | bug | 2010-06-11 | v4f3:7.2.1.4:ex-55 | exercise | A condition in exercise 55 is strengthened with a second inequality. | (observed) |
| [`err4f3.textxt:78`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-78) 4f3.59 the rating of exercise 56 (07.01.21) | amendment | 2007-01-21 | v4f3:7.2.1.4:ex-56 | exercise | Rating of exercise 56 raised. | (observed) |
| [`err4f3.textxt:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-79) 4f3.60 line 2 of exercise 57 (10.06.14) | amendment | 2010-06-14 | v4f3:7.2.1.4:ex-57 | exercise | Exercise 57 adds that rows and columns can be permuted into nonincreasing order. | (observed) |
| [`err4f3.textxt:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-80) 4f3.60 line 2 of exercise 59 (06.10.26) | bug | 2006-10-26 | v4f3:7.2.1.4:ex-59 | exercise | Grammar fix in exercise 59 ("the conjugate"). | (observed) |
| [`err4f3.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/errata/#err4f3-textxt-81) 4f3.61 new exercise (09.09.11) | amendment | 2009-09-11 | v4f3:7.2.1.4:ex-72 | new-exercise | New exercise 72 (Bulgarian solitaire: partitions with no predecessor); the old 72 becomes 73. | (observed) |

← [§7.2.1.3 Generating all combinations](@works/v4f3/7.2.1.3/) · [v4f3 contents](@works/v4f3/#contents) · [§7.2.1.5 Generating all set partitions](@works/v4f3/7.2.1.5/) →
