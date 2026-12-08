# §5.3.4 Networks for Sorting · v3

> Section 5.3.4, Networks for Sorting, in Volume 3 (v3) of The Art of Computer Programming: 1 algorithm, 3 theorems, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 3, §5.3.4, pp. 219-248. Inventory record v3:5.3.4: https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/

- **Record**: `v3:5.3.4` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/5.3.4.toml))
- **Pages**: pp. 219–248
- **Edition**: unknown (the sheet is undated; registry Last-Modified 2011-01-07)
- **Parent**: v3 [§5.3 Optimum Sorting](https://spin-arb.github.io/knuth-fascicles/works/v3/5.3/)
- **Incorporated into**: none (a hardcover volume)
- **Standing**: (observed)
- **Evidence**: [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-3-appc-ps-gz); [v3-contents-scan](https://spin-arb.github.io/knuth-fascicles/sources/#src-v3-contents-scan)

Item list from Knuth's "Index to Algorithms and Theorems" for this volume. Every algorithm, program and theorem the index names for this section is listed; items the index omits (and the section title and span) are unknown from this source. Update 8 December 2026: Title, parent and printed span from the Volume 3 contents pages (scan pinned as v3-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm T](https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/#alg-T) | – | 238 | – | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-3-appc-ps-gz) (Appendix C index) |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem A](https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/#thm-A) | – | 233–234 | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-3-appc-ps-gz) (Appendix C index) |
| [Theorem F](https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/#thm-F) | – | 230 | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-3-appc-ps-gz) (Appendix C index) |
| [Theorem Z](https://spin-arb.github.io/knuth-fascicles/works/v3/5.3.4/#thm-Z) | – | 223 | (observed) | [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-3-appc-ps-gz) (Appendix C index) |

## Cited from

| Section | Reference as printed |
|---|---|
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) | section 5.3.4 |
| pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/works/pf0c/7.1.2/) | section 5.3.4 |
| pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/) | section 5.3.4 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) | section 5.3.4 |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/pf6a/7.2.2.2/) | theorem 5.3.4Z |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) | section 5.3.4 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/works/v4f6/7.2.2.2/) | theorem 5.3.4Z |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all3-pre.ps.gz:38`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-38) Page 224 replacement for Fig. 48 and for lines 4--5 following (2) (01 May 2021) | amendment | 2021-05-01 | v3:5.3.4:fig-48 | figure | Fig. 48 is redrawn as the odd-even merge with m=7 and n=4, and the following lines name Batcher's (m,n)-merging network and remark on harmless placements of some outputs. | (observed) |
| [`all3-pre.ps.gz:39`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-39) Page 226 lines 5 and 6 after (11) (12 Aug 2016) | amendment | 2016-08-12 | v3:p226 | history | After (11), the statement that values of S-hat(n) beyond n=8 are unknown now cites Codish, Cruz-Filipe, Frank and Schneider-Kamp (2016), who verified the values through n=10. | (observed) |
| [`all3-pre.ps.gz:40`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-40) Page 226 amendment to that amendment (22 Jun 2020) | amendment | 2020-06-22 | v3:p226 | history | An amendment to the previous amendment adds that J. Harder settled n=11 and n=12 in a 2020 preprint. | (observed) |
| [`all3-pre.ps.gz:41`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-41) Page 229 line -5 (16 Nov 2013) | amendment | 2013-11-16 | v3:p229:l-5 | wording | The claim about values for n<=10 is replaced: all values given are now known to be exact, citing the answer to exercise 4 (paired with answer 4's new last lines on p.666, same day). | (observed) |
| [`all3-pre.ps.gz:42`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-42) Page 234 lines 5--7 before the exercises (30 Nov 2014) | amendment | 2014-11-30 | v3:p234:l5 | history | The account of Andrew Yao's asymptotics for the t-th largest selection network is rewritten with its SICOMP 1980 citation and explicit formulas for t=3 and general fixed t. | (observed) |
| [`all3-pre.ps.gz:43`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-43) Page 240 line 4 of exercise 37 (21 Apr 2019) | improvement | 2019-04-21 | v3:5.3.4:ex-37 | wording | Exercise 37 says performed in alternation instead of performed alternatively. | (observed) |
| [`all3-pre.ps.gz:44`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-44) Page 241 exercise 44 (01 May 2021) | amendment | 2021-05-01 | v3:5.3.4:ex-44 | exercise | Exercise 44's range is changed from some n>8 to some n>12. | (observed) |
| [`all3-pre.ps.gz:45`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-45) Page 242 last line of exercise 52 (08 Apr 2015) | amendment | 2015-04-08 | v3:5.3.4:ex-52 | typo | The complexity class is written coNP-complete without a hyphen. | (observed) |
| [`all3-pre.ps.gz:118`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-118) Page 666 last three lines of answer 4 (16 Nov 2013) | amendment | 2013-11-16 | v3:5.3.4:ans-4 | answer | The last three lines of answer 4 are replaced: further values have been found by Bundala and Zavodny by satisfiability encoding (Section 7.2.2.2), and one value remains unknown (paired with the p.229 change citing this answer, same day). | (observed) |
| [`all3-pre.ps.gz:119`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-119) Page 667 line 7 of answer 13 (21 Apr 2019) | improvement | 2019-04-21 | v3:5.3.4:ans-13 | wording | Answer 13 says alternately rather than alternatively. | (observed) |
| [`all3-pre.ps.gz:120`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-120) Page 668 line 2 of answer 24 (30 Nov 2014) | bug | 2014-11-30 | v3:5.3.4:ans-24 | cross-ref | Answer 24 cites exercise 22(a) instead of exercise 21. | (provisional) |
| [`all3-pre.ps.gz:121`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-121) Page 669 line -3 of answer 27 (18 Dec 2011) | amendment | 2011-12-18 | v3:5.3.4:ans-27 | bibliography | Answer 27 adds a citation of B. E. Tenner (Annals of Combinatorics 11, 2007). | (provisional) |
| [`all3-pre.ps.gz:122`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-122) Page 669 append to the end of answer 32 (16 Dec 2015) | amendment | 2015-12-16 | v3:5.3.4:ans-32 | bibliography | Answer 32 gains a citation in the Princeton Conference on Information Sciences and Systems 6 (1972). | (provisional) |
| [`all3-pre.ps.gz:123`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-123) Page 669 line -3 of answer 35 (02 Apr 2016) | improvement | 2016-04-02 | v3:5.3.4:ans-35 | wording | Answer 35 says remove instead of strike out. | (provisional) |
| [`all3-pre.ps.gz:124`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-pre-ps-gz-124) Page 670 replacement for line 11 of answer 38 (10 Jan 2019) | bug | 2019-01-10 | v3:5.3.4:ans-38 | answer | Line 11 of answer 38 is replaced by a corrected pair of tableaux P and Q. | (provisional) |
| [`all3-prepre.ps.gz:133`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-133) Page 224 line 4 before (3) (21 Sep 2001) | bug | 2001-09-21 | v3:p224 | math | A sequence before (3) runs y_1, ..., y_n rather than to y_m. | (observed) |
| [`all3-prepre.ps.gz:134`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-134) Page 225 line -13 (02 Jun 1998) | bug | 1998-06-02 | v3:p225:l-13 | typo | "needed in an" becomes "needed in a". | (observed) |
| [`all3-prepre.ps.gz:135`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-135) Page 225 line -8 (21 Jan 2000) | improvement | 2000-01-21 | v3:p225:l-8 | wording | A problem described as still unknown is now said to be known only in a very weak sense. | (observed) |
| [`all3-prepre.ps.gz:136`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-136) Page 225 line -5 (09 Oct 2009) | bug | 2009-10-09 | v3:p225:l-5 | history | The initials of O'Connor (sorting-network patent history) are corrected to D. G. | (observed) |
| [`all3-prepre.ps.gz:137`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-137) Page 226 line -7 (30 Jun 1999) | bug | 1999-06-30 | v3:p226:l-7 | history | The name Hughes is corrected to Hugues. | (observed) |
| [`all3-prepre.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-138) Page 227 replacement for bottom part of Fig. 49 (10 Aug 1998) | improvement | 1998-08-10 | v3:5.3.4:fig-49 | figure | The bottom part of Fig. 49 is replaced by a 16-element sorting network with 60 modules and delay 10. | (observed) |
| [`all3-prepre.ps.gz:139`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-139) Page 229 new sorting networks for Fig. 51 (11 Oct 2001) | amendment | 2001-10-11 | v3:5.3.4:fig-51 | figure | Fig. 51 gets new sorting networks for n = 9 (25 modules, delay 7) and n = 11 (35 modules, delay 8). | (observed) |
| [`all3-prepre.ps.gz:140`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-140) Page 229 line -10 (11 Oct 2001) | amendment | 2001-10-11 | v3:p229:l-10 | wording | The list of sizes now reads n = 6, n = 9 and n = 11. | (observed) |
| [`all3-prepre.ps.gz:141`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-141) Page 229 replacement for the bottom two lines (11 Oct 2001) | amendment | 2001-10-11 | v3:p229 | history | The bottom lines of p.229 now credit Shapiro (n = 6, 12) and Van Voorhis (n = 10, 16) in 1969-1971, and Loren Schwiebert's genetic search in 2001 (n = 9, 11). | (observed) |
| [`all3-prepre.ps.gz:142`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-142) Page 230 line 22 (21 Sep 2001) | bug | 2001-09-21 | v3:p230:l22 | notation | Sets of variables z are written with braces instead of angle brackets. | (observed) |
| [`all3-prepre.ps.gz:143`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-143) Page 231 line -5 (23 Dec 2002) | improvement | 2002-12-23 | v3:p231:l-5 | wording | "(m,n) merging" is hyphenated as "(m,n)-merging". | (observed) |
| [`all3-prepre.ps.gz:144`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-144) Page 232 line -22 (24 Jan 2003) | improvement | 2003-01-24 | v3:p232:l-22 | wording | "(1,n) merging" is hyphenated as "(1,n)-merging". | (observed) |
| [`all3-prepre.ps.gz:145`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-145) Page 235 notation change, four lines before exercise 1 (08 Aug 2005) | amendment | 2005-08-08 | v3:p235 | notation | Four lines before exercise 1 the componentwise order is written with a subset-style sign (twice). | (observed) |
| [`all3-prepre.ps.gz:146`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-146) Page 238 replacement for exercise 20 (12 Sep 2003) | amendment | 2003-09-12 | v3:5.3.4:ex-20 | exercise | Exercise 20 is replaced: prove V-hat_3(5) = 7 and U-hat_4(n) <= 3n - 10 for n >= 6, rated [28]. | (observed) |
| [`all3-prepre.ps.gz:147`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-147) Page 238 notation change in line 2 of exercise 22 (08 Aug 2005) | amendment | 2005-08-08 | v3:5.3.4:ex-22 | notation | Exercise 22 uses the new order sign in its implication. | (observed) |
| [`all3-prepre.ps.gz:148`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-148) Page 240 line -5 (27 Aug 1998) | bug | 1998-08-27 | v3:p240:l-5 | math | A bound on r becomes 4n^2 + O(n^(3/2) log n). | (observed) |
| [`all3-prepre.ps.gz:149`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-149) Page 241 line 1 of exercise 43 (23 Dec 2002) | improvement | 2002-12-23 | v3:5.3.4:ex-43 | wording | Exercise 43 hyphenates "(m,n)-merging". | (observed) |
| [`all3-prepre.ps.gz:150`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-150) Page 241 two lines above Fig. 59 (30 Aug 2004) | bug | 2004-08-30 | v3:5.3.4:fig-59 | wording | Two lines above Fig. 59, the construction replaces each comparison by a merge network with M-hat(m,m) modules. | (observed) |
| [`all3-prepre.ps.gz:151`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-151) Page 242 lines -3, -13, -17 (17 Aug 1998) | improvement | 1998-08-17 | v3:p242:l-3 | cross-ref | Three references on p.242 are to Fig. 60, not Fig. 61. | (observed) |
| [`all3-prepre.ps.gz:152`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-152) Page 246 line 2 of exercise 66 (05 Oct 1999) | bug | 1999-10-05 | v3:5.3.4:ex-66 | cross-ref | Exercise 66 refers to exercise 64, not 63. | (observed) |
| [`all3-prepre.ps.gz:153`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-153) Page 246 lines -1, -3 (17 Aug 1998) | improvement | 1998-08-17 | v3:p246:l-1 | cross-ref | Two references on p.246 are to Fig. 61, not Fig. 60. | (observed) |
| [`all3-prepre.ps.gz:154`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-154) Page 247 line 4 (29 Oct 1999) | bug | 1999-10-29 | v3:p247:l4 | math | A range becomes 1 < i <= N. | (observed) |
| [`all3-prepre.ps.gz:423`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-423) Page 666 new sentence for answer 7 (16 Jun 2002) | amendment | 2002-06-16 | v3:5.3.4:ans-7 | answer | A sentence is added to answer 7 noting that the modified network has delay 8. | (provisional) |
| [`all3-prepre.ps.gz:424`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-424) Page 668 new answer (12 Sep 2003) | amendment | 2003-09-12 | v3:5.3.4:ans-20 | answer | New answer 20: V-hat_3(n) >= V-hat_3(n-1) + 2 and V-hat_3(5) <= 7; M. W. Green's construction for part (b) (paired with the replaced exercise 20). | (observed) |
| [`all3-prepre.ps.gz:425`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-425) Page 669 last three lines of answer 31 (01 Nov 2005) | amendment | 2005-11-01 | v3:5.3.4:ans-31 | answer | Answer 31's ending is replaced by the asymptotic formula of Korshunov and Sapozhenko for the number of monotone Boolean functions (Russian Math. Surveys 2003). | (provisional) |
| [`all3-prepre.ps.gz:426`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-426) Page 669 notation change in answer 32 (08 Aug 2005) | amendment | 2005-08-08 | v3:5.3.4:ans-32 | notation | Answer 32 uses the new subset-style order sign. | (provisional) |
| [`all3-prepre.ps.gz:427`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-427) Page 669 line 4 of answer 32 (05 Oct 1999) | bug | 1999-10-05 | v3:5.3.4:ans-32 | notation | GT becomes G_t in answer 32. | (provisional) |
| [`all3-prepre.ps.gz:428`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-428) Page 669 last line of answer 32 (08 Aug 2005) | improvement | 2005-08-08 | v3:5.3.4:ans-32 | notation | A subscripted z in the last line of answer 32 is reformatted. | (provisional) |
| [`all3-prepre.ps.gz:429`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-429) Page 669 answer 35 (05 Oct 1999) | bug | 1999-10-05 | v3:5.3.4:ans-35 | math | Answer 35 fixes spacing in "and [n-1:n]" and has (k-1)D_(k+1). | (provisional) |
| [`all3-prepre.ps.gz:430`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-430) Page 670 last line of answer 37 (28 Jan 2001) | amendment | 2001-01-28 | v3:5.3.4:ans-37 | bibliography | Answer 37 adds a citation of Dudeney in Strand 46 (1913). | (provisional) |
| [`all3-prepre.ps.gz:431`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-431) Page 670 line -11 (22 Aug 2002) | improvement | 2002-08-22 | v3:p670:l-11 | bibliography | A citation is reordered as (I) 295 (Paris, 1982). | (provisional) |
| [`all3-prepre.ps.gz:432`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-432) Page 671 line 3 of answer 40 (27 Oct 1998) | bug | 1998-10-27 | v3:5.3.4:ans-40 | math | Answer 40 has t = 4n^2 + n ln n. | (provisional) |
| [`all3-prepre.ps.gz:433`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-433) Page 671 replacement for lines 4--7 of answer 40 (28 Oct 1998) | bug | 1998-10-28 | v3:5.3.4:ans-40 | answer | Lines 4-7 of answer 40 are replaced: expected time to reach any primitive sorting network is about 2n^2, and Stanley and Fomin's nonuniform choice gives exactly (n choose 2) H_(n choose 2). | (provisional) |
| [`all3-prepre.ps.gz:434`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-434) Page 671 line 1 of answer 45 (03 Feb 2005) | bug | 2005-02-03 | v3:5.3.4:ans-45 | math | Answer 45 has at most 2^l, with a period. | (provisional) |
| [`all3-prepre.ps.gz:435`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-435) Page 671 lines 7 and 8 of answer 46 (03 Feb 2005) | bug | 2005-02-03 | v3:5.3.4:ans-46 | math | Lines 7-8 of answer 46 restate the two cases with conditions k <= l and k >= l + m. | (provisional) |
| [`all3-prepre.ps.gz:436`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-436) Page 671 line 4 of answer 49 (05 Oct 1999) | bug | 1999-10-05 | v3:5.3.4:ans-49 | typo | A stray parenthesis is removed in answer 49. | (provisional) |
| [`all3-prepre.ps.gz:437`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-437) Page 672 line -11 (11 May 1999) | improvement | 1999-05-11 | v3:p672:l-11 | typo | "consists of two" becomes "consist of two". | (provisional) |
| [`all3-prepre.ps.gz:438`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-438) Page 676 lines 1 and 2 of answer 66 (14 Feb 2005) | amendment | 2005-02-14 | v3:5.3.4:ans-66 | answer | Answer 66 now says every pair sequence beginning (1,2)(2,3)(3,4)(4,5)(1,5) avoids at least one later comparison. | (provisional) |
| [`all3-prepre.ps.gz:439`](https://spin-arb.github.io/knuth-fascicles/errata/#all3-prepre-ps-gz-439) Page 676 replacement for answer 67 (14 Feb 2005) | amendment | 2005-02-14 | v3:5.3.4:ans-67 | answer | Answer 67 is replaced: the restricted case reduces to minimizing a weighted sum, and Gil Kalai showed the achievable vectors are lexicographically at least (N-1, ..., 2, 1). | (provisional) |
| [`err3.textxt:17`](https://spin-arb.github.io/knuth-fascicles/errata/#err3-textxt-17) 3.224 line 1 below Fig.\ 48 [only in 2021 and 2022 printings] (23.03.17) | bug | 2023-03-17 | v3:p224:l1 | typo | A word misspelled in the line below Figure 48 is corrected; the entry says only the 2021 and 2022 printings had the error. | (observed) |
| [`err3.textxt:18`](https://spin-arb.github.io/knuth-fascicles/errata/#err3-textxt-18) 3.246 new rating for exercise 67 (24.02.22) | amendment | 2024-02-22 | v3:5.3.4:ex-67 | exercise | The difficulty rating of exercise 67 is lowered from M48 to M46; page 246 is after the last 5.3.4 item page and before the first 5.4.1 item page. | (observed) |

← [§5.3.3 Minimum-Comparison Selection](@works/v3/5.3.3/) · [v3 contents](@works/v3/#contents) · [§5.4 External Sorting](@works/v3/5.4/) →
