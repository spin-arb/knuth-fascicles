# §4.2.2 Accuracy of Floating Point Arithmetic · v2

> Section 4.2.2, Accuracy of Floating Point Arithmetic, in Volume 2 (v2) of The Art of Computer Programming: 5 theorems, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Volume 2, §4.2.2, pp. 229-246. Inventory record v2:4.2.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/

- **Record**: `v2:4.2.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v2/4.2.2.toml))
- **Pages**: pp. 229–246
- **Edition**: unknown (the sheet is undated; registry Last-Modified 2011-01-07)
- **Parent**: v2 [§4.2 Floating Point Arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2/)
- **Standing**: (observed)
- **Evidence**: [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz); [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-err2-textxt) (2.232 and 2.234); [v2-contents-scan](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-v2-contents-scan)

The concept links are provisional section placements based on subject and the neighbouring indexed theorems; the corrections establish pages, not section headings. They additionally condense the published corrections at pp.232 and 234; independently derived explanations in those records are provisional and do not establish unobserved book text. Item list from Knuth's "Index to Algorithms and Theorems" for this volume. Every algorithm, program and theorem the index names for this section is listed; items the index omits (and the section title and span) are unknown from this source. Update 8 December 2026: Title, parent and printed span from the Volume 2 contents pages (scan pinned as v2-contents-scan, research/errata/v1-v3-contents-units); a span that ends on the start page of the next section shares that page with it. Items not listed by this source stay unknown.

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem A](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/#thm-A) | – | 235 | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Theorem B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/#thm-B) | – | 236 | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Theorem C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/#thm-C) | – | 236 | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Theorem D](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/#thm-D) | – | 237 | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz) (Appendix C index) |
| [Lemma T](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/v2/4.2.2/#lemma-T) | – | 235 | (observed) | [2-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-2-appc-ps-gz) (Appendix C index) |

## Concepts

- **Defines**: [Online mean and variance](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/online-mean-and-variance/), [Floating-point rounding and relative error](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/floating-point-rounding/)

## Errata

| Erratum | Kind | Date | Item | Nature | Summary | Standing |
|---|---|---|---|---|---|---|
| [`err2.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/errata/#err2-textxt-39) 2.232 replacement for {\eq(15), \eq(16)} and the following reference (24.09.23) | amendment | 2024-09-23 | v2:4.2.2:eq-15 | math | Equations (15) and (16), the running mean and sum-of-squares recurrences, are replaced with versions written in rounded operations, citing Welford and van Reeken. | (observed) |
| [`err2.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/errata/#err2-textxt-40) 2.234 replacement for the two lines following {\eq(37)} (26.05.15) | bug | 2026-05-15 | v2:4.2.2:eq-37 | math | The two lines after (37) are replaced by a bound abs(x-round(x)) <= half an ulp times min(abs(x),abs(round(x))). | (observed) |
| [`err2.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/errata/#err2-textxt-41) 2.245 line $-6$ of exercise 28 (25.02.12) | improvement | 2025-02-12 | v2:4.2.2:ex-28 | wording | In exercise 28 "precision" becomes "fraction size". | (observed) |

← [§4.2.1 Single-Precision Calculations](@works/v2/4.2.1/) · [v2 contents](@works/v2/#contents) · [§4.2.3 Double-Precision Calculations](@works/v2/4.2.3/) →
