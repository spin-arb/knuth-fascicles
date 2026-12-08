# §3.6 Summary · v2

> Section 3.6, Summary, in Volume 2 (v2) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §3.6, pp. 184-193. Inventory record v2:3.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3.6/

- **Record**: `v2:3.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/3.6.toml))
- **Pages**: pp. 184–193
- **Edition**: Volume 2, third edition, 2002 ninth-printing generator revision; historical author code mirrored by TestU01
- **Parent**: v2 [§3 Random Numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v2/3/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (provisional)
- **Evidence**: [testu01-uknuth.c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-testu01-uknuth-c) lines 404-412,443,588-596,626; [testu01-uknuth.tex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-testu01-uknuth-tex) lines 28-85; [v2-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-v2-contents-scan)

The freely accessible historical author-program copies explicitly name section 3.6 and exercise 3.6-15. They establish the program connection, not the section title, span, complete list of algorithms or exercises. The concept records condense the routines and clearly label editorial invariants, counts and verification. Historical mirrored programs require seeding; the current author copies add a default seed. Unknown page locators are deliberate. Update 8 December 2026: Title, parent and printed span from the Volume 2 contents pages (scan pinned as v2-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Concepts

- **Defines**: [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/subtractive-lagged-fibonacci-generator/), [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/ran-array-generator/), [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lagged-generator-stream-separation/)

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| exercise 3.6-15 | not inventoried |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all2-pre.ps.gz:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-39) Page 185 and possibly 186 (27 Sep 2019) | improvement | 2019-09-27 | v2:p185 | wording | The C code on p.185 (and possibly p.186) is introduced with a colon-ended sentence and followed by a note that X has type long. | (observed) |
| [`all2-pre.ps.gz:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-40) Page 188 lines 2 and 5 of the displayed program (14 Sep 2019) | amendment | 2019-09-14 | v2:p188 | program | In the displayed C program, ran_start(310952) becomes ran_start(310952L) twice. | (observed) |
| [`all2-pre.ps.gz:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-pre-ps-gz-41) Page 189 a new quotation to insert before the exercises (06 Feb 2013) | amendment | 2013-02-06 | v2:p189 | history | A Knuth quotation from the 1969 first edition (almost all good programs contain a random-number generator) is inserted before Section 3.6's exercises. | (observed) |
| [`all2-prepre.ps.gz:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-100) Page 185 near the bottom (18 Feb 2001) | improvement | 2001-02-18 | v2:p185 | program | Two casts to long in the C random-number code near the bottom of p.185 are removed (MM/AA and X/QQ). | (observed) |
| [`all2-prepre.ps.gz:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-101) Page 186 near the top (18 Feb 2001) | improvement | 2001-02-18 | v2:p186 | program | Two casts to long in the C code on p.186 are removed (MMM/AAA and Y/QQQ). | (observed) |
| [`all2-prepre.ps.gz:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-102) Page 186 near the top (05 Jul 2010) | amendment | 2010-07-05 | v2:p186 | program | Lines 12-15 of the C code on p.186 change Z+=MM to Z+=MM-1 and the accompanying comment and modulus (2^31 - 1), as recommended by Liviu Lalescu. | (observed) |
| [`all2-prepre.ps.gz:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-103) Page 186 replacement for line -10 (01 Jan 2002) | improvement | 2002-01-01 | v2:p186 | program | The declaration line of ran_array is replaced, adding a comment that it puts n new values in aa. | (observed) |
| [`all2-prepre.ps.gz:104`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-104) Page 187 line 8 (01 Jan 2002) | improvement | 2002-01-01 | v2:p187:l8 | program | A now-redundant line of the C program is deleted. | (observed) |
| [`all2-prepre.ps.gz:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-105) Page 187 replacement for lines 12--35 (01 Jan 2002) | amendment | 2002-01-01 | v2:p187 | program | Lines 12-35 of p.187 are replaced by a new ran_start initialization (bootstrap buffer from the seed, repeated squaring and multiplying by z, then warm-up), incorporating improvements by Richard Brent and Pedro Gimeno (November 2001). | (observed) |
| [`all2-prepre.ps.gz:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-106) Page 188 line 1 (26 Jan 2001) | improvement | 2001-01-26 | v2:p188:l1 | wording | "different sets" is sharpened to "disjoint sets". | (observed) |
| [`all2-prepre.ps.gz:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-107) Page 188 line 17 (21 Feb 2001) | bug | 2001-02-21 | v2:p188:l17 | program | The test program's void main() is corrected to int main(). | (observed) |
| [`all2-prepre.ps.gz:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-108) Page 188 line 23 (17 Sep 2000) | improvement | 2000-09-17 | v2:p188:l23 | program | The test program adds return 0 at the end of main. | (observed) |
| [`all2-prepre.ps.gz:109`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-109) Page 188 line 25 (01 Jan 2002) | amendment | 2002-01-01 | v2:p188:l25 | program | The expected output value of the test program changes from 461390032 to 995235265, reflecting the new ran_start. | (observed) |
| [`all2-prepre.ps.gz:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-110) Page 189 line -15 (12 Nov 2007) | bug | 2007-11-12 | v2:p189:l-15 | bibliography | A page range is corrected from 125-136 to 125-137. | (observed) |
| [`all2-prepre.ps.gz:111`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-111) Page 191 line -3 (31 May 1999) | improvement | 1999-05-31 | v2:p191:l-3 | wording | An idiom is corrected from "in a shot" to "by a shot". | (observed) |
| [`all2-prepre.ps.gz:112`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-112) Page 193 line 4 of exercise 14 (04 Dec 2000) | improvement | 2000-12-04 | v2:3.6:ex-14 | notation | A separator in the pair (a,200) in exercise 14 is changed to a semicolon. | (observed) |
| [`all2-prepre.ps.gz:400`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-400) Page 599 lines 3 and 4 of answer 7 (10 May 2009) | amendment | 2009-05-10 | v2:3.6:ans-7 | bibliography | Lines 3-4 of answer 7 drop a reference to L. Blum and others, keeping J. Boyar. | (provisional) |
| [`all2-prepre.ps.gz:401`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-401) Page 599 line 1 of answer 9 (26 Jan 2001) | bug | 2001-01-26 | v2:3.6:ans-9 | typo | Answer 9 begins with a part label (a). | (provisional) |
| [`all2-prepre.ps.gz:402`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-402) Page 601 replacement for lines 15--41 (01 Jan 2002) | amendment | 2002-01-01 | v2:p601 | program | Lines 15-41 of p.601 are replaced by the FORTRAN version of the new ran_start initialization (squaring and multiplying by z). | (provisional) |
| [`all2-prepre.ps.gz:403`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-403) Page 602 (now page 601) two new lines before `END' (01 Jan 2002) | amendment | 2002-01-01 | v2:p602 | program | Two new lines warm up the FORTRAN generator by ten calls of RNARRY before END. | (provisional) |
| [`all2-prepre.ps.gz:404`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-404) Page 602 line 8 of answer 11 (01 Jan 2002) | amendment | 2002-01-01 | v2:3.6:ans-11 | program | Answer 11's comment "copy in ul" becomes "copy in x". | (provisional) |
| [`all2-prepre.ps.gz:405`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-405) Page 602 from line 28 of answer 11 to that answer's end (01 Jan 2002) | amendment | 2002-01-01 | v2:3.6:ans-11 | program | The rest of answer 11 from line 28 is replaced by the floating-point ranf_start initialization in C, matching the new integer version. | (provisional) |
| [`all2-prepre.ps.gz:406`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-406) Page 603 last line of answer 12 (26 Dec 2002) | amendment | 2002-12-26 | v2:3.6:ans-12 | math | A value in the last line of answer 12 is corrected from 9387 to 24130. | (provisional) |
| [`all2-prepre.ps.gz:407`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-407) Page 604 fourth-from-last line of the program in answer 15 (29 Mar 2005) | improvement | 2005-03-29 | v2:3.6:ans-15 | program | In the program of answer 15 the buffer is declared with size KK instead of 100. | (provisional) |
| [`all2-prepre.ps.gz:408`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all2-prepre-ps-gz-408) Page 604 insert new line at end of answer 15 (01 Jan 2002) | amendment | 2002-01-01 | v2:3.6:ans-15 | program | A new line at the end of answer 15 says to reset the buffer pointer to the sentinel if ran_start is used again. | (provisional) |
| [`err2.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-22) 2.184 line $-9$ (26.03.30) | improvement | 2026-03-30 | v2:p184:l-9 | wording | Ensures high potency becomes "maximizes the potency". | (provisional) |
| [`err2.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-23) 2.185 line 2 of point {(v)} (24.06.30) | improvement | 2024-06-30 | v2:p185:l2 | wording | Drops the qualifier "when m is the computer's word size" from a gcd-with-m recommendation. | (observed) |
| [`err2.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err2-textxt-24) 2.190 new rating for exercise 5 (23.11.15) | amendment | 2023-11-15 | v2:3.6:ex-5 | exercise | The difficulty rating of exercise 5 is lowered from 46 (research problem) to 45, as a solution is now known. | (observed) |

← [§3.5 What Is a Random Sequence?](@works/v2/3.5/) · [v2 contents](@works/v2/#contents) · [§4 Arithmetic](@works/v2/4/) →
