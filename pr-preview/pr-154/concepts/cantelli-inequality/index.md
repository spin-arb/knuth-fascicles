# Cantelli's inequality

> Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/cantelli-inequality/

Concept `cantelli-inequality`, type theorem.

# Cantelli's inequality

Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

- **Record**: `cantelli-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cantelli-inequality.toml))
- **Type**: theorem
- **Aliases**: one-sided estimate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) p. 34 (draft pagination); observed): Pr(X \>= E X + a) \<= var(X)/(var(X) + a^2) for a \>= 0; the single-variable case of the one-sided estimate of exercise 48.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.34 (answer 48)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) p. 34 (draft pagination); observed): Apply the extended second moment principle (exercise 47) to a - X1 - ... - Xn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) p. 34 (draft pagination); observed): Cantelli, Atti del Congresso Internazionale dei Matematici 6 (Bologna, 1928), 47-59, sections 6-7; the sum form was already known to Chebyshev, J. Math. Pures et Appl. (2) 19 (1874), 157-160.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): answer 48 derives it from exercise 47 |
| → generalises | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.16 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): exercise 48 calls it a better one-sided estimate than Chebyshev's |
| → attributed-to | `person:f-p-cantelli` (no concept record yet) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): answer 48 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q3711841`](https://www.wikidata.org/wiki/Q3711841) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Cantelli's inequality' is about Q3711841 ('Cantelli's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikipedia/) | `en:Cantelli's inequality` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q3711841 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
