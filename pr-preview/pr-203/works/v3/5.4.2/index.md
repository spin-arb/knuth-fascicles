# §5.4.2 The Polyphase Merge · v3

> Section 5.4.2, The Polyphase Merge, in Volume 3 (v3) of The Art of Computer Programming: 3 algorithms, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 3, §5.4.2, pp. 267-288. Inventory record v3:5.4.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4.2/

- **Record**: `v3:5.4.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/5.4.2.toml))
- **Pages**: pp. 267–288
- **Edition**: unknown (the sheet is undated; registry Last-Modified 2011-01-07)
- **Parent**: v3 [§5.4 External Sorting](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (observed)
- **Evidence**: [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-3-appc-ps-gz); [v3-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v3-contents-scan)

Item list from Knuth's "Index to Algorithms and Theorems" for this volume. Every algorithm, program and theorem the index names for this section is listed; items the index omits (and the section title and span) are unknown from this source. Update 8 December 2026: Title, parent and printed span from the Volume 3 contents pages (scan pinned as v3-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4.2/#alg-A) | – | 268 | – | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-3-appc-ps-gz) (Appendix C index) |
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4.2/#alg-B) | – | 267 | – | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-3-appc-ps-gz) (Appendix C index) |
| [Algorithm D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/5.4.2/#alg-D) | – | 270–271 | – | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-3-appc-ps-gz) (Appendix C index) |

## Cited from

| Section | Reference as printed |
|---|---|
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf4b/7.2.1.7/) | exercise 5.4.2-7 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) | section 5.4.2 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) | section 5.4.2 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all3-pre.ps.gz:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-pre-ps-gz-50) Page 268 line 8 (15 Jun 2015) | improvement | 2015-06-15 | v3:p268:l8 | table | A dash is inserted as the contents of tape T3 in Phase 1 of a table. | (observed) |
| [`all3-pre.ps.gz:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-pre-ps-gz-126) Page 681 replacement for first two lines of answer 7 (28 May 2018) | bug | 2018-05-28 | v3:5.4.2:ans-7 | math | The opening of answer 7 is replaced by a derivation via exercise 1.2.6-25 of a convergent series for alpha_p with its asymptotic expansion. | (provisional) |
| [`all3-prepre.ps.gz:164`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-164) Page 268 line 10 (14 Feb 2005) | improvement | 2005-02-14 | v3:p268:l10 | table | In a polyphase table, the entry 2,2,2 on T3 in Phase 3 should be right-justified. | (observed) |
| [`all3-prepre.ps.gz:165`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-165) Page 270 lines 5 and 6 (21 Sep 2004) | amendment | 2004-09-21 | v3:p270 | history | The Fibonacci generalization is named Tribonacci for p = 3, and its first study is credited to Narayana Pandita in 1356 (citing P. Singh, Historia Mathematica 1985). | (observed) |
| [`all3-prepre.ps.gz:166`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-166) Page 271 line 1 of step D1 (06 May 1998) | bug | 1998-05-06 | v3:5.4.2:alg-D | algorithm | Step D1 of Algorithm D sets D[j] <- 1 and TAPE[j] <- j. | (observed) |
| [`all3-prepre.ps.gz:167`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-167) Page 275 equation number in wrong font (14 Nov 1999) | improvement | 1999-11-14 | v3:5.4.2:eq-12 | typo | The equation number (12) is set in the wrong font. | (observed) |
| [`all3-prepre.ps.gz:168`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-168) Page 282 line -10 (14 Nov 1999) | bug | 1999-11-14 | v3:p282:l-10 | math | An expression v_1 + u_0 + v_0 reduces to v_1. | (observed) |
| [`all3-prepre.ps.gz:169`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-169) Page 283 replacement for lines -17 thru -13 (24 May 2008) | amendment | 2008-05-24 | v3:p283 | table | Lines -17 to -13 of p.283 are replaced by a corrected tableau of run counts and merge costs. | (observed) |
| [`all3-prepre.ps.gz:170`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-170) Page 286 line 3 of exercise 14 (14 Nov 1999) | improvement | 1999-11-14 | v3:5.4.2:ex-14 | notation | Exercise 14's subscript is written (n(k)+1)k without the comma. | (observed) |
| [`all3-prepre.ps.gz:171`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-171) Page 287 the running headline (21 Jul 2002) | bug | 2002-07-21 | v3:p287 | typo | The running headline of p.287 is POLYPHASE, not CASCADE. | (observed) |
| [`all3-prepre.ps.gz:445`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-445) Page 681 line 4 of answer 6 (10 Jan 2003) | bug | 2003-01-10 | v3:5.4.2:ans-6 | math | A formula in answer 6 has its parenthesization and exponents corrected. | (provisional) |
| [`all3-prepre.ps.gz:446`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all3-prepre-ps-gz-446) Page 681 lines -3 and -2 (29 Nov 2009) | amendment | 2009-11-29 | v3:p681 | history | A remark is added that this number system was implicitly known in 14th-century India (see Section 7.2.1.7). | (provisional) |

← [§5.4.1 Multiway Merging and Replacement Selection](@works/v3/5.4.1/) · [v3 contents](@works/v3/#contents) · [§5.4.3 The Cascade Merge](@works/v3/5.4.3/) →
