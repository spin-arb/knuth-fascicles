# §1.2.6 Binomial Coefficients · v1

> Section 1.2.6, Binomial Coefficients, in Volume 1 (v1) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/works/v1/1.2.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, §1.2.6, pp. 52-75. Inventory record v1:1.2.6: https://spin-arb.github.io/knuth-fascicles/works/v1/1.2.6/

- **Record**: `v1:1.2.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1/1.2.6.toml))
- **Pages**: pp. 52–75
- **Edition**: unknown
- **Parent**: v1 [§1.2 Mathematical Preliminaries](https://spin-arb.github.io/knuth-fascicles/works/v1/1.2/)
- **Standing**: (provisional)
- **Evidence**: [`research/errata/err1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/README.md); [v1-contents-scan](https://spin-arb.github.io/knuth-fascicles/sources/#src-v1-contents-scan)

Stub created so that errata rows of err1.textxt have a unit to point at. Title from the publisher section list (informit.com), which gives no pages. Span and contents unknown; no text is free. Update 8 December 2026: Title, parent and printed span from the Volume 1 contents pages (scan pinned as v1-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/works/pf5a/mpr/) | exercise 1.2.6-47 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/works/pf5a/mpr/) | exercise 1.2.6-48 |
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/works/pf0b/7.1.1/) | section 1.2.6 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/works/pf3a/7.2.1.3/) | exercise 1.2.6-60 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/works/pf5b/7.2.2/) | exercise 1.2.6-67 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`all1-pre.ps.gz:47`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-47) Page 53 line -3 thru line 1 of the text on page 54 (19 Apr 2021) | amendment | 2021-04-19 | v1:p53 | history | The history of binomial coefficients is rewritten to begin with Virahanka in India about 700 and his source Pingala, citing Halayudha's tenth-century commentary and G. Chakravarti (1932). | (observed) |
| [`all1-pre.ps.gz:48`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-48) Page 55 replacement for displayed equation (5) (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:eq-5 | math | Definition (5) of binomial coefficients by factorials is replaced with its range of validity, r at least an integer k at least 0. | (observed) |
| [`all1-pre.ps.gz:49`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-49) Page 56 in (10) (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:eq-10 | math | The condition n >= 0 in (10) is dropped so the identity holds for all n. | (observed) |
| [`all1-pre.ps.gz:50`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-50) Page 56 line -8 (04 Oct 2021) | amendment | 2021-10-04 | v1:p56:l-8 | math | A derivation's reference to two applications of Eq. (6) is changed to a single use alongside another identity. | (observed) |
| [`all1-pre.ps.gz:51`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-51) Page 60 lines -3, -7, and -11 (04 Oct 2021) | bug | 2021-10-04 | v1:p60:l-3 | math | Three summations on p.60 get the explicit lower limit k >= 0. | (observed) |
| [`all1-pre.ps.gz:52`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-52) Page 61 lines 11, 15, and 16 (04 Oct 2021) | bug | 2021-10-04 | v1:p61:l11 | math | Three summations on p.61 get the explicit lower limit k >= 0. | (observed) |
| [`all1-pre.ps.gz:53`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-53) Page 61 replacement for the bottom 7 lines (16 Nov 2016) | amendment | 2016-11-16 | v1:p61 | math | The bottom of p.61 is rewritten: since Eq. (20) no longer applies, the worked example replaces a binomial by a sum and invokes Eq. (25) with stated substitutions. | (observed) |
| [`all1-pre.ps.gz:54`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-54) Page 62 replacement for the top 18 lines (04 Oct 2021) | amendment | 2021-10-04 | v1:p62 | math | The top of p.62 is rewritten to finish that worked example through a new display (29), ending with the binomial (n-1 choose m-1) and pointing to exercise 30 for a shorter route via Eq. (26). | (observed) |
| [`all1-pre.ps.gz:55`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-55) Page 63 insert a remark on line 4 (04 Oct 2021) | amendment | 2021-10-04 | v1:p63 | math | A remark is inserted on p.63 assuming nt different from r+s. | (observed) |
| [`all1-pre.ps.gz:56`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-56) Page 63 lines -1, -2, -3, and -10 (04 Oct 2021) | bug | 2021-10-04 | v1:p63:l-1 | math | Four summations on p.63 get the lower limit k >= 0, and one also the condition m >= 0. | (observed) |
| [`all1-pre.ps.gz:57`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-57) Page 65 in (40) (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:eq-40 | math | Equation (40) adds the condition that k is an integer at least 0. | (observed) |
| [`all1-pre.ps.gz:58`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-58) Page 65 second line after (40) (04 Oct 2021) | bug | 2021-10-04 | v1:p65 | wording | The second line after (40) speaks of each factor rather than each term. | (observed) |
| [`all1-pre.ps.gz:59`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-59) Page 69 line 1 of exercise 10 (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:ex-10 | exercise | Exercise 10 adds that n is an integer. | (observed) |
| [`all1-pre.ps.gz:60`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-60) Page 70 in exercise 25 (07 Oct 2013) | improvement | 2013-10-07 | v1:1.2.6:ex-25 | exercise | Exercise 25 gets two rewordings: a reference now names Example 4 and Eq. (30), and the identity is described as multiples of a special case of (34). | (observed) |
| [`all1-pre.ps.gz:61`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-61) Page 70 line 2 of exercise 25 (07 Oct 2013) | bug | 2013-10-07 | v1:1.2.6:ex-25 | exercise | Exercise 25 corrects its convergence condition to x close enough to 1 instead of z small enough. | (observed) |
| [`all1-pre.ps.gz:62`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-62) Page 74 line 3 of exercise 67 (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:ex-67 | exercise | Exercise 67's range becomes n >= k > 0. | (observed) |
| [`all1-pre.ps.gz:136`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-136) Page 484 lines 4 and 5 of answer 10 (28 May 2018) | bug | 2018-05-28 | v1:1.2.6:ans-10 | answer | Two occurrences of terms become factors in answer 10. | (provisional) |
| [`all1-pre.ps.gz:137`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-137) Page 485 replacement for answer 22 (10 Sep 2013) | amendment | 2013-09-10 | v1:1.2.6:ans-22 | answer | Answer 22 is replaced by a proof that the sum vanishes because the summand is a polynomial of degree n-1 in k, by Eq. (34). | (provisional) |
| [`all1-pre.ps.gz:138`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-138) Page 485 lines 2 and 3 of answer 25 (07 Oct 2013) | amendment | 2013-10-07 | v1:1.2.6:ans-25 | answer | Lines 2-3 of answer 25 replace an alternative argument with a condition for small w. | (observed) |
| [`all1-pre.ps.gz:139`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-139) Page 486 last line of answer 30 (19 Sep 2021) | bug | 2021-09-19 | v1:1.2.6:ans-30 | answer | The last line of answer 30 adds a sign factor to the answer. | (observed) |
| [`all1-pre.ps.gz:140`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-140) Page 490 line 5 of answer 62 (04 Oct 2021) | improvement | 2021-10-04 | v1:1.2.6:ans-62 | answer | Line 5 of answer 62 speaks of factorial factors instead of factorial signs. | (provisional) |
| [`all1-pre.ps.gz:141`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-141) Page 491 line 2 of answer 64 (04 Oct 2021) | amendment | 2021-10-04 | v1:1.2.6:ans-64 | answer | Line 2 of answer 64 moves the base case from n = 1 to n = 0. | (provisional) |
| [`all1-pre.ps.gz:142`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-142) Page 491 line 2 of answer 66 (17 Apr 2015) | improvement | 2015-04-17 | v1:1.2.6:ans-66 | answer | Line 2 of answer 66 changes a strict inequality y > n-1 to y >= n-1. | (provisional) |
| [`all1-pre.ps.gz:143`](https://spin-arb.github.io/knuth-fascicles/errata/#all1-pre-ps-gz-143) Page 491 replacement for last line of answer 67 (18 Feb 2012) | amendment | 2012-02-18 | v1:1.2.6:ans-67 | answer | The last line of answer 67 adds a sharper but less memorable lower bound for a binomial coefficient. | (provisional) |
| [`err1.textxt:20`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-20) 1.57 six lines after {\eq(13)} (22.08.11) | amendment | 2022-08-11 | v1:p57 | math | Explains that the binomial coefficient is treated as strongly zero outside 0..r, strong enough to cancel negative powers of 0. | (observed) |
| [`err1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-21) 1.59 in {\eq(26)} (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:eq-26 | math | In equation (26) the sum over k at least 0 becomes an unrestricted sum over k. | (observed) |
| [`err1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-22) 1.60 line $-1$ (23.01.19) | bug | 2023-01-19 | v1:p60 | wording | The condition k at least 0 is given as the reason rather than an assumption. | (observed) |
| [`err1.textxt:23`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-23) 1.62 and 63, throughout Example 4 (25.09.05) | amendment | 2025-09-05 | v1:p62 | notation | Throughout Example 4 the products nt, kt and (n-k)t are written tn, tk and t(n-k) (25 places). | (observed) |
| [`err1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-24) 1.63 line $-10$ (22.08.11) | bug | 2022-08-11 | v1:p63 | math | A sum over k gets the explicit range k at least 0. | (observed) |
| [`err1.textxt:25`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-25) 1.63 lines $-3$ and $-2$ (22.08.11) | bug | 2022-08-11 | v1:p63 | math | A sum over n gets the explicit range n at least 0. | (observed) |
| [`err1.textxt:26`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-26) 1.64 in {\eq(35)} (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:eq-35 | notation | In equation (35) kt becomes tk. | (observed) |
| [`err1.textxt:27`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-27) 1.66 line 2 of the caption (26.04.05) | bug | 2026-04-05 | v1:p66 | bibliography | A stray page-number prefix in a figure caption's citation is removed. | (observed) |
| [`err1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-28) 1.68 in {\eq(56)} (26.05.16) | amendment | 2026-05-16 | v1:1.2.6:eq-56 | math | In equation (56) the summation range k at most n becomes k from 0 to n, twice. | (observed) |
| [`err1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-29) 1.70 in exercise 22 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ex-22 | notation | Exercise 22 writes nt as tn. | (observed) |
| [`err1.textxt:30`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-30) 1.70 in exercise 25 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ex-25 | notation | Exercise 25 writes jt as tj twice. | (observed) |
| [`err1.textxt:31`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-31) 1.70 append a new line to exercise 25 (22.08.09) | bug | 2022-08-09 | v1:1.2.6:ex-25 | math | A clause is appended to exercise 25 stating that the left side is again regarded as a polynomial in r, with a punctuation fix before it. | (observed) |
| [`err1.textxt:134`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-134) 1.485 line 3 of answer 22 (23.01.19) | bug | 2023-01-19 | v1:1.2.6:ans-22 | math | A sign exponent is corrected from k-1 to k. | (provisional) |
| [`err1.textxt:135`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-135) 1.485 line 2 of answer 24 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ans-24 | notation | nt becomes tn in answer 24. | (provisional) |
| [`err1.textxt:136`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-136) 1.485 in answers 25 and 26 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ans-25 | notation | jt becomes tj nine times across answers 25 and 26. | (observed) |
| [`err1.textxt:137`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-137) 1.486 replacement for answer 30 (23.03.29) | amendment | 2023-03-29 | v1:1.2.6:ans-30 | math | Answer 30 is replaced by a derivation applying equations (6), (19) and (26), valid for n at least 0 and all integer m. | (observed) |
| [`err1.textxt:138`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-138) 1.486 line 2 of answer 31 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-31 | bibliography | A page range changes from 38-57 to 37-57. | (provisional) |
| [`err1.textxt:139`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-139) 1.489 line 1 of answer 58 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-58 | bibliography | A cited journal gains its volume number 2. | (provisional) |
| [`err1.textxt:140`](https://spin-arb.github.io/knuth-fascicles/errata/#err1-textxt-140) 1.490 line 8 of answer 62 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-62 | bibliography | A page range changes from 285-289 to 284-289. | (provisional) |

← [§1.2.5 Permutations and Factorials](@works/v1/1.2.5/) · [v1 contents](@works/v1/#contents) · [§1.2.7 Harmonic Numbers](@works/v1/1.2.7/) →
