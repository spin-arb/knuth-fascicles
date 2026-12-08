# §1.2.6 Binomial Coefficients · v1

> Section 1.2.6, Binomial Coefficients, in Volume 1 (v1) of The Art of Computer Programming: its recorded locators, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/v1/1.2.6/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 1, §1.2.6, pp. 52-75. Inventory record v1:1.2.6: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/v1/1.2.6/

- **Record**: `v1:1.2.6` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v1/1.2.6.toml))
- **Pages**: pp. 52–75
- **Edition**: unknown
- **Parent**: v1 [§1.2 Mathematical Preliminaries](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/v1/1.2/)
- **Standing**: (provisional)
- **Evidence**: [`research/errata/err1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1/README.md); [v1-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-v1-contents-scan)

Stub created so that errata rows of err1.textxt have a unit to point at. Title from the publisher section list (informit.com), which gives no pages. Span and contents unknown; no text is free. Update 8 December 2026: Title, parent and printed span from the Volume 1 contents pages (scan pinned as v1-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Cited from

| Section | Reference as printed |
|---|---|
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf5a/mpr/) | exercise 1.2.6-47 |
| pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf5a/mpr/) | exercise 1.2.6-48 |
| pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf0b/7.1.1/) | section 1.2.6 |
| pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf3a/7.2.1.3/) | exercise 1.2.6-60 |
| pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf5b/7.2.2/) | exercise 1.2.6-67 |

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err1.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-20) 1.57 six lines after {\eq(13)} (22.08.11) | amendment | 2022-08-11 | v1:p57 | math | Explains that the binomial coefficient is treated as strongly zero outside 0..r, strong enough to cancel negative powers of 0. | (observed) |
| [`err1.textxt:21`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-21) 1.59 in {\eq(26)} (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:eq-26 | math | In equation (26) the sum over k at least 0 becomes an unrestricted sum over k. | (observed) |
| [`err1.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-22) 1.60 line $-1$ (23.01.19) | bug | 2023-01-19 | v1:p60 | wording | The condition k at least 0 is given as the reason rather than an assumption. | (observed) |
| [`err1.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-23) 1.62 and 63, throughout Example 4 (25.09.05) | amendment | 2025-09-05 | v1:p62 | notation | Throughout Example 4 the products nt, kt and (n-k)t are written tn, tk and t(n-k) (25 places). | (observed) |
| [`err1.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-24) 1.63 line $-10$ (22.08.11) | bug | 2022-08-11 | v1:p63 | math | A sum over k gets the explicit range k at least 0. | (observed) |
| [`err1.textxt:25`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-25) 1.63 lines $-3$ and $-2$ (22.08.11) | bug | 2022-08-11 | v1:p63 | math | A sum over n gets the explicit range n at least 0. | (observed) |
| [`err1.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-26) 1.64 in {\eq(35)} (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:eq-35 | notation | In equation (35) kt becomes tk. | (observed) |
| [`err1.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-27) 1.66 line 2 of the caption (26.04.05) | bug | 2026-04-05 | v1:p66 | bibliography | A stray page-number prefix in a figure caption's citation is removed. | (observed) |
| [`err1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-28) 1.68 in {\eq(56)} (26.05.16) | amendment | 2026-05-16 | v1:1.2.6:eq-56 | math | In equation (56) the summation range k at most n becomes k from 0 to n, twice. | (observed) |
| [`err1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-29) 1.70 in exercise 22 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ex-22 | notation | Exercise 22 writes nt as tn. | (observed) |
| [`err1.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-30) 1.70 in exercise 25 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ex-25 | notation | Exercise 25 writes jt as tj twice. | (observed) |
| [`err1.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-31) 1.70 append a new line to exercise 25 (22.08.09) | bug | 2022-08-09 | v1:1.2.6:ex-25 | math | A clause is appended to exercise 25 stating that the left side is again regarded as a polynomial in r, with a punctuation fix before it. | (observed) |
| [`err1.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-134) 1.485 line 3 of answer 22 (23.01.19) | bug | 2023-01-19 | v1:1.2.6:ans-22 | math | A sign exponent is corrected from k-1 to k. | (provisional) |
| [`err1.textxt:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-135) 1.485 line 2 of answer 24 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ans-24 | notation | nt becomes tn in answer 24. | (provisional) |
| [`err1.textxt:136`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-136) 1.485 in answers 25 and 26 (25.09.05) | amendment | 2025-09-05 | v1:1.2.6:ans-25 | notation | jt becomes tj nine times across answers 25 and 26. | (provisional) |
| [`err1.textxt:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-137) 1.486 replacement for answer 30 (23.03.29) | amendment | 2023-03-29 | v1:1.2.6:ans-30 | math | Answer 30 is replaced by a derivation applying equations (6), (19) and (26), valid for n at least 0 and all integer m. | (observed) |
| [`err1.textxt:138`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-138) 1.486 line 2 of answer 31 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-31 | bibliography | A page range changes from 38-57 to 37-57. | (provisional) |
| [`err1.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-139) 1.489 line 1 of answer 58 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-58 | bibliography | A cited journal gains its volume number 2. | (provisional) |
| [`err1.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/errata/#err1-textxt-140) 1.490 line 8 of answer 62 (23.03.29) | bug | 2023-03-29 | v1:1.2.6:ans-62 | bibliography | A page range changes from 285-289 to 284-289. | (provisional) |

← [§1.2.5 Permutations and Factorials](@works/v1/1.2.5/) · [v1 contents](@works/v1/#contents) · [§1.2.7 Harmonic Numbers](@works/v1/1.2.7/) →
