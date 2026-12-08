# §7.1.1 Boolean basics (with the opening of Section 7.1) · v4f0

> Section 7.1.1, Boolean basics (with the opening of Section 7.1), in Volume 4, Fascicle 0 (v4f0) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 4, Fascicle 0, §7.1.1, pp. 47-79. Inventory record v4f0:7.1.1: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7.1.1/

- **Record**: `v4f0:7.1.1` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f0/7.1.1.toml))
- **Pages**: pp. 47–79
- **Exercises**: pp. 79–96
- **Answers**: pp. 156–180
- **Edition**: v4f0 printed fascicle 2008 (err4f0 page keys, final errata 2010-11)
- **Incorporated into**: v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/) — provisional; section-number match
- **Drafted in**: pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/) (provisional)
- **Standing**: (provisional)
- **Evidence**: [err4f0.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-err4f0-textxt); [`research/inventory/v4f0-published-unit-records/data/page-zones.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f0-published-unit-records/data/page-zones.tsv)

Printed zone from pf0b offset 46 (text) and 103-104 (answers); 16 errata entries on pages 49-92 and 10 on answers pages 166-180.

Same section number in other works: pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0b/7.1.1/), v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.1/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Concepts

- **Defines**: [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-1c/), [Algorithm E (Find maximal subcubes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-1e/), [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-1-1h/), [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-function-classification/), [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-normal-forms/), [Corollary C (convex hulls from labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-1c/), [Corollary F (comparators suffice for AND/OR-closed labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-1f/), [Corollary Q (recognising a monotone prime form)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7-1-1q/), [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/horn-function/), [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/krom-function/), [Lemma M (intervals of a median algebra)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7-1-1m/), [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/median-algebra/), [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/median-graph/), [Multilinear representation (Zhegalkin polynomial)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multilinear-representation/), [Prime implicants as a ZDD family](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/prime-implicant/), [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/self-dual-boolean-function/), [Subcubes of the n-cube (wildcard strings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subcube/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/symmetric-boolean-function/), [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1c/), [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1f/), [Theorem G (median algebras are connected median graphs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1g/), [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1h/), [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1k/), [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1p/), [Theorem Q (shortest DNF of a monotone function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1q/), [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1s/), [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-1-1t/), [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/threshold-function/), [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/implication-digraph/), [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/two-sat/)
- **Uses**: [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/strong-component/), [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/union-find/)

Basis of the list: derived from and checked against the concept records (research/inventory/unit-concept-backfill/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| pf0b:7.1.1 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5a/mpr/) | exercise 7.1.1-12 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | exercise 7.1.1-125 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | exercise 7.1.1-132 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | exercise 7.1.1-32 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | section 7.1.1 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | table 7.1.1-1 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0c/7.1.2/) | table 7.1.1-5 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | exercise 7.1.1-30 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | section 7.1.1 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1b/7.1.4/) | section 7.1.1 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | theorem 7.1.1S |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | algorithm 7.1.1C |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | section 7.1.1 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) | theorem 7.1.1K |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | algorithm 7.1.1C |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | section 7.1.1 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) | theorem 7.1.1K |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | algorithm 7.1.1C |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 7.1.1 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.1.1H |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.1.1P |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | theorem 7.1.1Q |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | algorithm 7.1.1C |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 7.1.1 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.1.1H |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.1.1P |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | theorem 7.1.1Q |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err4f0.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-63) 4f0.166 replacement for answer 68 (08.08.25) | amendment | 2008-08-25 | v4f0:7.1.1:ans-68 | answer | Answer 68 is replaced: a new 15-stone example with 59 black stones, and the list of optimum counts for n=1..15 (2 to 59), noting ZDDs represent the prime implicants compactly. | (observed) |
| [`err4f0.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-64) 4f0.168 line 1 of answer 81 (09.12.13) | amendment | 2009-12-13 | v4f0:7.1.1:ans-81 | math | Subgraph becomes induced subgraph in answer 81. | (observed) |
| [`err4f0.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-65) 4f0.169 replacement for answer 83 (10.01.18) | bug | 2010-01-18 | v4f0:7.1.1:ans-83 | answer | Answer 83 is replaced by a new construction of an optimum recursive function that is self-dual and monotone, so Theorem P applies to median graphs. | (observed) |
| [`err4f0.textxt:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-66) 4f0.173 replacement for answer 109(d) (08.05.02) | amendment | 2008-05-02 | v4f0:7.1.1:ans-109 | answer | Part (d) of answer 109 is replaced: a distributive mixed-radix majorization lattice, with Stanley's observation that the figure is the order-ideal lattice of a triangular grid. | (observed) |
| [`err4f0.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-67) 4f0.174 line 2 (09.02.14) | improvement | 2009-02-14 | v4f0:p174:l2 | wording | A connective at the top of the page ("Then") becomes "Thus". | (observed) |
| [`err4f0.textxt:68`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-68) 4f0.174 line 7 of answer 111{(c)} (09.02.14) | amendment | 2009-02-14 | v4f0:7.1.1:ans-111 | wording | Part (c) clarifies that the function is derived from larger probabilities as in part (a). | (observed) |
| [`err4f0.textxt:69`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-69) 4f0.174 line 11 of answer 111{(c)} (08.09.23) | bug | 2008-09-23 | v4f0:7.1.1:ans-111 | typo | A missing comma in F_k(p,...,p) is restored. | (observed) |
| [`err4f0.textxt:70`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-70) 4f0.177 lines 11--12 of answer 121 (09.02.14) | improvement | 2009-02-14 | v4f0:7.1.1:ans-121 | wording | Rephrases the introduction of the ten cases for m=3, n=6. | (observed) |
| [`err4f0.textxt:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-71) 4f0.179 replacement for answer 132{(c)} (10.03.12) | amendment | 2010-03-12 | v4f0:7.1.1:ans-132 | answer | Part (c) of answer 132 is replaced by a new proof that a bent function's Fourier/Hadamard transform is bent, and of the converse. | (observed) |
| [`err4f0.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-72) 4f0.180 in the final paragraph of answer 132 (10.03.12) | amendment | 2010-03-12 | v4f0:7.1.1:ans-132 | math | Final paragraph of answer 132: an exponent and an operand are corrected and a later result by Kavut and Yucel (n=9) is cited. | (observed) |
| [`err4f0.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-31) 4f0.49 in the heading line of Table 1 (08.06.12) | improvement | 2008-06-12 | v4f0:7.1.1:table-1 | table | Heading of Table 1 (the sixteen two-variable operations) now announces new and old notations. | (observed) |
| [`err4f0.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-32) 4f0.49 in Table 1 (09.01.08) | amendment | 2009-01-08 | v4f0:7.1.1:table-1 | table | Table 1 gains the names first dictator and second dictator for the left and right projection rows. | (observed) |
| [`err4f0.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-33) 4f0.52 lines 16--17 (08.12.17) | amendment | 2008-12-17 | v4f0:p52:l16 | notation | The multilinear representation is also named the exclusive normal form. | (observed) |
| [`err4f0.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-34) 4f0.55 line 7 (08.10.07) | improvement | 2008-10-07 | v4f0:p55:l7 | wording | Best disjunctive normal form becomes "shortest". | (observed) |
| [`err4f0.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-35) 4f0.55 line 8 (09.08.03) | improvement | 2009-08-03 | v4f0:p55:l8 | wording | A complexity claim is softened from NP-complete to NP-hard. | (observed) |
| [`err4f0.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-36) 4f0.56 line 11 (08.04.21) | bug | 2008-04-21 | v4f0:p56:l11 | typo | 2^n truth tables corrected to 2^n-bit truth tables. | (observed) |
| [`err4f0.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-37) 4f0.60 line 22 and 23 (08.07.19) | amendment | 2008-07-19 | v4f0:p60:l22 | bibliography | A single vague journal reference on linear-time Horn satisfiability is replaced by two named papers (Dowling and Gallier 1984; Scutella 1990). | (observed) |
| [`err4f0.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-38) 4f0.61 in {\eq(42)} (08.10.07) | improvement | 2008-10-07 | v4f0:7.1.1:eq-42 | notation | Adds sentence-ending punctuation after the second u in formula (42). | (observed) |
| [`err4f0.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-39) 4f0.62 line $-10$ (10.02.01) | bug | 2010-02-01 | v4f0:p62:l-10 | bibliography | A cited publication year is corrected (1993 to 1994). | (observed) |
| [`err4f0.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-40) 4f0.62 {(not an error)} (08.06.03) | amendment | 2008-06-03 | v4f0:p62 | wording | New bracketed note explaining the pun on co-medians that the index records as resisted on this page. | (observed) |
| [`err4f0.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-41) 4f0.63 lines 16 and 17 (08.06.18) | improvement | 2008-06-18 | v4f0:p63:l16 | wording | Rephrases a conditional clause ("if that was our preference" becomes "if we wanted to"). | (observed) |
| [`err4f0.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-42) 4f0.75 line 21 (09.03.02) | bug | 2009-03-02 | v4f0:p75:l21 | typo | Spelling of McCulloch (of the McCulloch-Pitts threshold model) corrected. | (observed) |
| [`err4f0.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-43) 4f0.90 line 1 of exercise 79 (09.12.13) | amendment | 2009-12-13 | v4f0:7.1.1:ex-79 | math | The subgraph in the definition becomes an induced subgraph. | (observed) |
| [`err4f0.textxt:44`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-44) 4f0.90 line 6 of exercise 80 (09.12.13) | amendment | 2009-12-13 | v4f0:7.1.1:ex-80 | math | The requested subgraph becomes an induced subgraph. | (observed) |
| [`err4f0.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-45) 4f0.91 the rating of exercise 83 (10.01.18) | amendment | 2010-01-18 | v4f0:7.1.1:ex-83 | exercise | Difficulty rating of exercise 83 raised from 28 to 38. | (observed) |
| [`err4f0.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f0-textxt-46) 4f0.92 line $-2$ (08.05.02) | improvement | 2008-05-02 | v4f0:p92:l-2 | math | A range of k is tightened from all k>=0 to 0<=k<=n. | (observed) |

← [§7 Introduction to combinatorial searching](@works/v4f0/7/) · [v4f0 contents](@works/v4f0/#contents) · [§7.1.2 Boolean evaluation](@works/v4f0/7.1.2/) →
