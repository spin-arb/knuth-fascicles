# §3.4.2 Random Sampling and Shuffling · v2

> Section 3.4.2, Random Sampling and Shuffling, in Volume 2 (v2) of The Art of Computer Programming: 3 algorithms, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §3.4.2, pp. 142-149. Inventory record v2:3.4.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/

- **Record**: `v2:3.4.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/3.4.2.toml))
- **Pages**: pp. 142–149
- **Edition**: unknown (the sheet is undated; registry Last-Modified 2011-01-07)
- **Parent**: v2 [§3.4 Other Types of Random Quantities](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (observed)
- **Evidence**: [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz); [v2-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v2-contents-scan)

Item list from Knuth's "Index to Algorithms and Theorems" for this volume. Every algorithm, program and theorem the index names for this section is listed; items the index omits (and the section title and span) are unknown from this source. Update 8 December 2026: Title, parent and printed span from the Volume 2 contents pages (scan pinned as v2-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm P](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/#alg-P) | – | 145 | – | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/#alg-R) | – | 144 | – | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Algorithm S](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.4.2/#alg-S) | – | 142 | – | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz) (Appendix C index) |

## Cited from

| Section | Reference as printed |
|---|---|
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) | section 3.4.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) | algorithm 3.4.2S |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all2-pre.ps.gz:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-34) Page 145 line 25 (23 Feb 2012) | improvement | 2012-02-23 | v2:p145:l25 | notation | A collection X1, ..., Xt is described as a sequence (X1, X2, ..., Xt) rather than a set. | (observed) |
| [`all2-pre.ps.gz:125`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-125) Page 591 lines 6 and 7 of answer 8 (17 Sep 2011) | improvement | 2011-09-17 | v2:3.4.2:ans-8 | math | A ratio in answer 8 is written with explicit parentheses, ((N-j-k)/(N-j)). | (provisional) |
| [`all2-prepre.ps.gz:80`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-80) Page 145 lines -13 and -12 (20 Aug 2001) | improvement | 2001-08-20 | v2:p145 | wording | The advice on computing k is restated as not taking a remainder modulo j, rather than not using division by j. | (observed) |
| [`all2-prepre.ps.gz:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-81) Page 146 line 14 (17 Mar 2001) | bug | 2001-03-17 | v2:p146:l14 | cross-ref | A reference to Algorithm S is corrected to Algorithm P. | (observed) |
| [`all2-prepre.ps.gz:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-82) Page 147 line 1 of exercise 14 (09 Mar 2001) | bug | 2001-03-09 | v2:3.4.2:ex-14 | typo | A missing article is inserted in exercise 14: "to a sequence". | (observed) |
| [`all2-prepre.ps.gz:83`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-83) Page 148 new exercise (26 May 2010) | amendment | 2010-05-26 | v2:3.4.2:ex-18 | new-exercise | New exercise 18 (M32): the naive shuffle that swaps each X_j with a uniformly random X_{k_j}; characterize the digraphs j -> k_j yielding three given permutations and conclude their probabilities differ wildly. | (observed) |
| [`all2-prepre.ps.gz:84`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-84) Page 148 another new exercise (12 Jan 2009) | amendment | 2009-01-12 | v2:3.4.2:ex-19 | new-exercise | New exercise 19 (M28) on priority sampling: weights w_k, keys q_k = U_k/w_k, threshold estimators; prove unbiasedness of products, zero covariance, and a one-pass reservoir method with a priority queue of size n. | (observed) |
| [`all2-prepre.ps.gz:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-85) Page 148 quotation to follow the exercises (24 Mar 2006) | amendment | 2006-03-24 | v2:p148 | new-text | A quotation from Cervantes' Don Quixote (1605), about judging the ball of yarn by a sample of thread, is added after the exercises of Section 3.4.2. | (observed) |
| [`all2-prepre.ps.gz:394`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-394) Page 591 lines -3 and -2 of answer 8 (29 Jun 1999) | bug | 1999-06-29 | v2:3.4.2:ans-8 | algorithm | Answer 8 sets n to n - 1 and N to N - X - 1 instead of decreasing both by 1. | (provisional) |
| [`all2-prepre.ps.gz:395`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-395) Page 592 line 2 of answer 13 (01 Jan 2008) | bug | 2008-01-01 | v2:3.4.2:ans-13 | math | A factor (x+1) is corrected to (x-1) in answer 13. | (provisional) |
| [`all2-prepre.ps.gz:396`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-396) Page 592 new answer (22 Nov 2003) | amendment | 2003-11-22 | v2:3.4.2:ans-18 | answer | New answer 18 to the naive shuffle exercise: (a) merging oriented trees, (b) collections of 1- and 2-cycles, (c) binary search trees, with counts, citing Robbins-Bolker (1981) and Goldstein-Moews (2003). | (provisional) |
| [`all2-prepre.ps.gz:397`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-397) Page 593 another new answer (12 Jan 2009) | amendment | 2009-01-12 | v2:3.4.2:ans-19 | answer | New answer 19 cites Duffield, Lund and Thorup (JACM 54, 2007) for priority sampling. | (observed) |

← [§3.4.1 Numerical Distributions](@works/v2/3.4.1/) · [v2 contents](@works/v2/#contents) · [§3.5 What Is a Random Sequence?](@works/v2/3.5/) →
