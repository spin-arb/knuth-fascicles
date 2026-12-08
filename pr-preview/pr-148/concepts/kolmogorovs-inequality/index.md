# Kolmogorov's inequality

> For sums of independent zero-mean variables with total variance sigma^2, all partial sums stay below t sigma in absolute value with probability at least 1 - 1/t^2; the maximal inequality applied to the squared partial-sum martingale, strengthening Chebyshev.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/kolmogorovs-inequality/

Concept `kolmogorovs-inequality`, type theorem.

# Kolmogorov's inequality

For sums of independent zero-mean variables with total variance sigma^2, all partial sums stay below t sigma in absolute value with probability at least 1 - 1/t^2; the maximal inequality applied to the squared partial-sum martingale, strengthening Chebyshev.

- **Record**: `kolmogorovs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/kolmogorovs-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/), p. 9 (draft pagination); observed): If Zn = X1 + ... + Xn with independent Xk, E Xk = 0, var Xk = sigma_k^2 and sigma^2 = sigma_1^2 + ... + sigma_n^2, then Pr(|X1| \< t sigma, |X1 + X2| \< t sigma, ..., |X1 + ... + Xn| \< t sigma) \>= 1 - 1/t^2.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.9

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/), p. 9 (draft pagination); observed): A. N. Kolmogorov, Math. Annalen 99 (1928), 309-311.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz)): the squared-martingale case of the maximal inequality |
| → generalises | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz)): bounds every partial sum, not just the last |
| → attributed-to | `person:a-n-kolmogorov` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz)): Kolmogorov 1928 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikidata/) | [`Q1747439`](https://www.wikidata.org/wiki/Q1747439) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Kolmogorov's inequality' is about Q1747439 ('Kolmogorov's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikipedia/) | `en:Kolmogorov's inequality` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q1747439 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`60G50`](https://zbmath.org/classification/?q=cc%3A60G50) Sums of independent random variables; random walks | related | (provisional) | code and label 'Sums of independent random variables; random walks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a bound on partial sums of independent random variables |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
