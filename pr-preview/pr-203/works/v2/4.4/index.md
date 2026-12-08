# §4.4 Radix Conversion · v2

> Section 4.4, Radix Conversion, in Volume 2 (v2) of The Art of Computer Programming: 1 algorithm, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §4.4, pp. 319-330. Inventory record v2:4.4: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.4/

- **Record**: `v2:4.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/4.4.toml))
- **Pages**: pp. 319–330
- **Edition**: unknown (the sheet is undated; registry Last-Modified 2011-01-07)
- **Parent**: v2 [§4 Arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (observed)
- **Evidence**: [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz); [v2-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v2-contents-scan)

Item list from Knuth's "Index to Algorithms and Theorems" for this volume. Every algorithm, program and theorem the index names for this section is listed; items the index omits (and the section title and span) are unknown from this source. Update 8 December 2026: Title, parent and printed span from the Volume 2 contents pages (scan pinned as v2-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/4.4/#alg-A) | – | 636 | – | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-2-appc-ps-gz) (Appendix C index) |

## Cited from

| Section | Reference as printed |
|---|---|
| v1f1 [§1.3.2´ The MMIX Assembly Language](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1f1/1.3.2-prime/) | section 4.4 |
| pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) | exercise 4.4-9 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all2-pre.ps.gz:71`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-71) Page 323 replacement for the bottom 19 lines (10 Jul 2018) | amendment | 2018-07-10 | v2:p323 | new-text | The bottom 19 lines of p.323 are replaced by a hand method for converting octal integers to decimal by repeated doubling with a radix point, with a worked example. | (observed) |
| [`all2-pre.ps.gz:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-72) Page 324 lines 5 and 6 (10 Jul 2018) | amendment | 2018-07-10 | v2:p324 | math | A check-sum example on p.324 is recomputed to match the new worked example. | (observed) |
| [`all2-pre.ps.gz:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-73) Page 324 replacement for lines 15--34 (10 Jul 2018) | amendment | 2018-07-10 | v2:p324 | new-text | Lines 15-34 of p.324 are replaced by the reverse hand method from decimal to octal, with a worked example and a note that digits 8 and 9 may appear during the octal arithmetic. | (observed) |
| [`all2-pre.ps.gz:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-74) Page 327 new paragraph before the exercises (02 May 2021) | amendment | 2021-05-02 | v2:p327 | bibliography | A new paragraph before the exercises of Section 4.4 cites Granlund and Montgomery (1994) for converting binary integers to decimal without division. | (observed) |
| [`all2-pre.ps.gz:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-75) Page 328 replacement for exercise 11 (11 Jul 2018) | amendment | 2018-07-11 | v2:4.4:ex-11 | exercise | Exercise 11 of Section 4.4 is replaced by a conversion of an octal number to decimal and back (paired with the replaced answer 11 on p.637, same day). | (observed) |
| [`all2-pre.ps.gz:76`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-76) Page 329 exercise 19 is now \recommended" (06 Sep 2013) | amendment | 2013-09-06 | v2:4.4:ex-19 | exercise | Exercise 19 of Section 4.4 is marked as recommended. | (observed) |
| [`all2-pre.ps.gz:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-142) Page 635 line 1 of answer 3 (19 Feb 2011) | amendment | 2011-02-19 | v2:4.4:ans-3 | typo | A name in answer 3 is printed Jon L White without the period. | (provisional) |
| [`all2-pre.ps.gz:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-143) Page 637 replacement for answer 11 (11 Jul 2018) | amendment | 2018-07-11 | v2:4.4:ans-11 | answer | Answer 11 is replaced by the two worked conversions for the new exercise 11. | (observed) |
| [`all2-prepre.ps.gz:207`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-207) Page 322 line -14 (18 Oct 2006) | amendment | 2006-10-18 | v2:p322:l-14 | cross-ref | A reference to Section 7.1 is narrowed to Section 7.1.3. | (observed) |
| [`all2-prepre.ps.gz:208`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-208) Page 324 line -7 (10 Nov 2002) | bug | 2002-11-10 | v2:p324:l-7 | notation | A hexadecimal constant is corrected from CE-11 to EC-11. | (observed) |
| [`all2-prepre.ps.gz:209`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-209) Page 325 line 23 (25 Oct 1999) | bug | 1999-10-25 | v2:p325:l23 | math | Two digits of a decimal expansion are transposed (.95246 to .95264). | (observed) |
| [`all2-prepre.ps.gz:210`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-210) Page 328 replacement for exercise 9 (14 May 2006) | bug | 2006-05-14 | v2:4.4:ex-9 | exercise | Exercise 9 is replaced (M29): computing floor(u/10) with shifts and additions via iterates v_k(u), asking for the smallest u where the approximation fails. | (observed) |
| [`all2-prepre.ps.gz:211`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-211) Page 329 in exercise 19 (19 May 2005) | amendment | 2005-05-19 | v2:4.4:ex-19 | notation | Exercise 19 writes bitwise and as & rather than a wedge, on lines 3 and 4. | (observed) |
| [`all2-prepre.ps.gz:448`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-448) Page 635 line 2 of answer 1 (08 Apr 2002) | improvement | 2002-04-08 | v2:4.4:ans-1 | notation | "Bj system" becomes "BJ system" in answer 1. | (provisional) |
| [`all2-prepre.ps.gz:449`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-449) Page 636 replacement for answer 9 (14 May 2006) | bug | 2006-05-14 | v2:4.4:ans-9 | answer | Answer 9 is replaced by a proof for the new exercise 9, giving minimal counterexamples for the shift-and-add division by 10, based on R. A. Vowels (1992). | (observed) |
| [`all2-prepre.ps.gz:450`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-450) Page 638 last two lines of answer 18 (15 Apr 1999) | amendment | 1999-04-15 | v2:4.4:ans-18 | answer | An open question at the end of answer 18 is replaced by the smallest example, found by Fred J. Tydeman. | (provisional) |
| [`err2.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-52) 2.324 line 10 (24.09.25) | amendment | 2024-09-25 | v2:p324:l10 | new-text | Adds a worked check by casting out nines (three steps checked modulo 9) after a sentence asserting a result is correct. | (observed) |
| [`err2.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-53) 3.327 line 3 (26.01.10) | bug | 2026-01-10 | v2:p327:l3 | history | A year in a historical sentence changes from 1946 to 1947. | (observed) |
| [`err2.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-54) 3.328 last line of exercise 9 (24.07.29) | bug | 2024-07-29 | v2:4.4:ex-9 | math | In the last line of exercise 9 the bracket notation v_k[u] becomes v_k(u). | (observed) |

← [§4.3.3 How Fast Can We Multiply?](@works/v2/4.3.3/) · [v2 contents](@works/v2/#contents) · [§4.5 Rational Arithmetic](@works/v2/4.5/) →
