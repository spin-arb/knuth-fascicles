# Online mean and variance

> Update a mean and a centered sum of squares after each sample without retaining earlier samples. Knuth’s 2024 correction gives the floating-point recurrence; exact identities, merge formulas and their proof below are separately marked as derivations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/concepts/online-mean-and-variance/

Concept `online-mean-and-variance`, type technique.

# Online mean and variance

Update a mean and a centered sum of squares after each sample without retaining earlier samples. Knuth’s 2024 correction gives the floating-point recurrence; exact identities, merge formulas and their proof below are separately marked as derivations.

- **Record**: `online-mean-and-variance` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/online-mean-and-variance.toml))
- **Type**: technique
- **Aliases**: Welford recurrence, running centered sum of squares

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): For real samples x1,...,xk, let Mk=(x1+...+xk)/k and Sk=sum(i=1..k)(xi-Mk)^2. S is the unnormalised centered sum of squares, not the variance itself. Initialise M0=S0=0; the mean of the empty sample is not thereby defined.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §1; interpretation of [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)
- **contract** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): For a nonempty stream, maintain count k, mean Mk and Sk. Population variance is Sk/k for k\>=1; sample variance is Sk/(k-1) for k\>=2. The latter is unbiased for independent identically distributed samples with finite variance; no independence assumption is needed merely to compute the descriptive statistics.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §1; n-1 denominator in [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)

### How it works

- **method** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; observed): Write fl for the rounding of one arithmetic operation. Starting from M0=S0=0, the corrected update is Mk=fl(M(k-1)+fl(fl(xk-M(k-1))/k)) and Sk=fl(S(k-1)+fl(fl(xk-M(k-1))\*fl(xk-Mk))). Retain the old mean for the first factor and use the new mean for the second. The reported standard deviation is sqrt(Sn/(n-1)).
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)
- **invariant** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): After k\>=1 exact updates, k\*Mk=sum(i=1..k)xi and Sk=sum(i=1..k)(xi-Mk)^2\>=0. The first update yields M1=x1 and S1=0. A division by zero occurs only if an implementation tries to form sample variance before k=2.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §1; check_math.py prefix checks

### Results

- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): In exact arithmetic, with delta=xk-M(k-1), Mk=M(k-1)+delta/k and Sk=S(k-1)+(k-1)\*delta^2/k. Thus the corrected product of two deviations equals delta\*(xk-Mk); this equivalence need not survive different floating-point evaluation orders.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §1, derived from [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)
- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): For two nonempty disjoint blocks with counts n,m, means A,B and centered sums SA,SB, put delta=B-A. Their union has mean A+m\*delta/(n+m) and centered sum SA+SB+n\*m\*delta^2/(n+m). This is an exact merge identity; processing one singleton block recovers the sequential recurrence.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §2; independently derived extension, not asserted to occur on p.232
- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): For any fixed shift c, set yi=xi-c. Then Mn=c+sum(yi)/n and Sn=sum(yi^2)-(sum(yi))^2/n. Choosing c near the data can reduce the scale of the terms, but this identity alone is not a rounding-error guarantee.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §3; alternative representation derived from the invariant
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): Shift the first k-1 residuals from their old mean by -delta/k. Their sum was zero, so the cross term vanishes and their squared norm increases by (k-1)\*delta^2/k^2. The new residual is (k-1)\*delta/k; adding its square gives the increment (k-1)\*delta^2/k.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §1
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): Each block has zero sum of centered residuals. Shifting its center to the union mean therefore adds only its count times the squared center shift. The two additions simplify to n\*m\*(B-A)^2/(n+m).
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §2

### Cost and measurements

- **cost** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): A sequential implementation stores a count and two accumulated values and uses a constant number of arithmetic operations per sample: O(n) operations and O(1) auxiliary storage under unit-cost scalar arithmetic. It does not require storing the sample stream.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §4; operation-count deduction from [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)

### Examples

- **example** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): For binary64 inputs 10^12+1, 10^12+2, 10^12+3, 10^12+4, the exact centered sum of squares is 5 and the corrected update returns 5.0 in the recorded Python run. Direct subtraction sum(xi^2)-(sum(xi))^2/4 returns 0.0; subtracting nearly equal large moments has erased the variation.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §3; check-results.json, independently computed example

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; provisional): Exact nonnegativity and the algebraic merge law do not imply exact floating-point results or order independence. The update can overflow in xk-M(k-1) even when both operands are finite, and no formula can recover distinctions already rounded out of the input. No uniform forward-error bound for this recurrence is established by the cited correction.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §4; scope of [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)

### History

- **history** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) p. 232; observed): The replacement cites B. P. Welford, Technometrics 4 (1962), 419-420, and A. J. van Reeken, CACM 11 (1968), 149-150. These references identify the recurrence’s provenance; neither paper was independently inspected here.
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16)

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/4.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Floating-point rounding and relative error](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/concepts/floating-point-rounding/) | (provisional) | Interpretive dependency: the rounded operations in [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/errata/#err2-textxt-39) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/works/v2/) | p. 232, replacement for {\eq(15), \eq(16)} and the following reference | math | Equations (15) and (16), the running mean and sum-of-squares recurrences, are replaced with versions written in rounded operations, citing Welford and van Reeken. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 stable statistics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/research/inventory/v2-stable-statistics/) | `research/inventory/v2-stable-statistics/` | 2 observation, 1 counterexample, 1 unknown | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/msc2020/) | [`62-08`](https://zbmath.org/classification/?q=cc%3A62-08) Computational methods for problems pertaining to statistics | broader external class | (observed) | code and label 'Computational methods for problems pertaining to statistics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: computational method for a statistic; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/msc2020/) | [`65G50`](https://zbmath.org/classification/?q=cc%3A65G50) Roundoff error | related | (observed) | code and label 'Roundoff error' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: the record's Knuth 2024 correction concerns floating-point behaviour; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/acm-ccs-2012/) | `10002950.10003714.10003715` | related | (observed) | concept 'Mathematics of computing → Mathematical analysis → Numerical analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: numerical analysis; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikidata/) | [`Q4724375`](https://www.wikidata.org/wiki/Q4724375) | broader external class | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Algorithms for calculating variance' is about Q4724375 ('algorithms for calculating variance') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: algorithms for calculating variance, which includes the online (Welford) method; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/classifications/wikipedia/) | `en:Algorithms for calculating variance` | broader external class | (observed) | article title confirmed as the enwiki sitelink of Q4724375 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q4724375; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
