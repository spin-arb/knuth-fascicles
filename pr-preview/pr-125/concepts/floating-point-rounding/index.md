# Floating-point rounding and relative error

> The Volume 2 p.234 correction bounds a nearest-rounding error using the smaller of the exact and rounded magnitudes. The model and consequences below explicitly exclude range failures and separate source statements from derivations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/floating-point-rounding/

Concept `floating-point-rounding`, type mathematical-object.

# Floating-point rounding and relative error

The Volume 2 p.234 correction bounds a nearest-rounding error using the smaller of the exact and rounded magnitudes. The model and consequences below explicitly exclude range failures and separate source statements from derivations.

- **Record**: `floating-point-rounding` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/floating-point-rounding.toml))
- **Type**: mathematical-object
- **Aliases**: round-to-nearest error, unit roundoff

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): Use integer radix b\>=2 and precision p\>=1. A positive normalized p-digit value has the form m\*b^(e-p+1), with integers e and b^(p-1)\<=m\<b^p. Include negatives and zero. Within the binade \[b^e,b^(e+1)), spacing is b^(e-p+1); epsilon0=b^(1-p) is a relative precision parameter, not the same absolute spacing at every exponent.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §5; model making the correction locally explicit
- **assumption** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): For the bound below, round(x) is a nearest representable value; ties may choose either neighbour. Use the normalized model away from overflow and underflow, or an unbounded exponent model. Subnormal underflow is not covered by the relative bound.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §5; explicit sufficient hypotheses for [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-err2-textxt); bug 2.234 (2026-05-15), replacement following equation (37)

### Results

- **theorem** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): Put u=epsilon0/2. For x!=0 in this model, round(x)=x\*(1+delta) with |delta|\<=u. For a nonzero rounded result r, the inverse representation x=r\*(1+eta) also satisfies |eta|\<=u. Both follow from the minimum in the corrected bound.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §6, derived from [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-err2-textxt); bug 2.234 (2026-05-15), replacement following equation (37)
- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; observed): The corrected statement sets epsilon0=b^(1-p) and gives |x-round(x)|=|rho(x)| \<= (epsilon0/2)\*min(|x|,|round(x)|).
  Evidence: [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-err2-textxt); bug 2.234 (2026-05-15), replacement following equation (37)
- **formula** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): If each exact intermediate result stays in the rounding model, a sequence of n multiplications or divisions introduces a factor product(i=1..n)(1+delta_i) or its reciprocals. For a product of factors alone, |product(1+delta_i)-1| \<= (1+u)^n-1 \<= n\*u/(1-n\*u) when n\*u\<1; the last expression is a sufficient bound, not an exact error.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §6; elementary consequence; reciprocal factors require their own accounting
- **proof** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): For adjacent positive representable values a\<c, their gap is at most epsilon0\*a. The worst error relative to the smaller of x and its chosen rounded neighbour occurs at their midpoint, where the error is (c-a)/2\<=epsilon0\*a/2. Reflection handles negative x; zero is exact. This also covers exponent-boundary neighbours.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §5; derivation, not a transcription of Knuth’s proof

### Examples

- **example** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): With binary radix and precision p=53, epsilon0=2^-52 and u=2^-53. This supplies the normal-range nearest-rounding model used in the binary64 variance experiment; it does not extend that relative model to every subnormal result.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §5; substitution in [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-err2-textxt); bug 2.234 (2026-05-15), replacement following equation (37)

### Limitations

- **limitation** ([v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) p. 234; provisional): A small error bound for each final rounding does not protect an ill-conditioned expression from earlier errors. In a-b, perturbations of size at most u\*|a| and u\*|b| can already contribute u\*(|a|+|b|) absolute error before the subtraction is rounded, giving a large relative effect when |a-b| is small.
  Evidence: [`research/inventory/v2-stable-statistics/derivations.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v2-stable-statistics/derivations.md) §7; independently derived error propagation

## Where it is treated

| How | Section |
|---|---|
| defined | v2 [§4.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/4.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Online mean and variance](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/online-mean-and-variance/) | (provisional) | Interpretive dependency: the rounded operations in [err2.textxt](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/sources/#src-err2-textxt); amendment 2.232 (2024-09-23), equations (15)-(16) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err2.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/errata/#err2-textxt-39) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) | p. 232, replacement for {\eq(15), \eq(16)} and the following reference | math | Equations (15) and (16), the running mean and sum-of-squares recurrences, are replaced with versions written in rounded operations, citing Welford and van Reeken. | (provisional) |
| [`err2.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/errata/#err2-textxt-40) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) | p. 234, replacement for the two lines following {\eq(37)} | math | The two lines after (37) are replaced by a bound abs(x-round(x)) <= half an ulp times min(abs(x),abs(round(x))). | (provisional) |
| [`err2.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/errata/#err2-textxt-113) | [v2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/works/v2/) | p. 734, new entry {(after $x\approx y$)} | index | A new notation entry for round(x) is added, referring to 4.2.2 and 4.5.1. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [Volume 2 stable statistics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/research/inventory/v2-stable-statistics/) | `research/inventory/v2-stable-statistics/` | 2 observation, 1 counterexample, 1 unknown | – |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/msc2020/) | [`65G50`](https://zbmath.org/classification/?q=cc%3A65G50) Roundoff error | broader external class | (observed) | code and label 'Roundoff error' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: the Volume 2 4.2.2 correction bounds a rounding error; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/msc2020/) | [`65Y04`](https://zbmath.org/classification/?q=cc%3A65Y04) Numerical algorithms for computer arithmetic, etc. | related | (observed) | code and label 'Numerical algorithms for computer arithmetic, etc.' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: floating-point arithmetic as a computer arithmetic; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/acm-ccs-2012/) | `10002950.10003714.10003715` | broader external class | (observed) | concept 'Mathematics of computing → Mathematical analysis → Numerical analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: numerical analysis; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/wikidata/) | [`Q2145211`](https://www.wikidata.org/wiki/Q2145211) | broader external class | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Round-off error' is about Q2145211 ('round-off error') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: round-off error; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/wikidata/) | [`Q117879`](https://www.wikidata.org/wiki/Q117879) | related | (observed) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Floating-point arithmetic' is about Q117879 ('floating point') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: floating point; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/classifications/wikipedia/) | `en:Round-off error` | broader external class | (observed) | article title confirmed as the enwiki sitelink of Q2145211 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q2145211; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
