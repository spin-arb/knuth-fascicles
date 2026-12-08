# Cantelli's inequality

> Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/cantelli-inequality/

Concept `cantelli-inequality`, type theorem.

# Cantelli's inequality

Pr(X >= E X + a) <= var(X)/(var(X) + a^2) for a >= 0: the one-sided sharpening of Chebyshev's bound, obtained from the second moment principle and known to Chebyshev in the sum form.

- **Record**: `cantelli-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cantelli-inequality.toml))
- **Type**: theorem
- **Aliases**: one-sided estimate

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) p. 34 (draft pagination); observed): Pr(X \>= E X + a) \<= var(X)/(var(X) + a^2) for a \>= 0; the single-variable case of the one-sided estimate of exercise 48.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.34 (answer 48)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) p. 34 (draft pagination); observed): Apply the extended second moment principle (exercise 47) to a - X1 - ... - Xn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/) p. 34 (draft pagination); observed): Cantelli, Atti del Congresso Internazionale dei Matematici 6 (Bologna, 1928), 47-59, sections 6-7; the sum form was already known to Chebyshev, J. Math. Pures et Appl. (2) 19 (1874), 157-160.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz) p.34 (answer 48)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz)): answer 48 derives it from exercise 47 |
| → generalises | [Chebyshev's inequality (Bienaymé-Chebyshev)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/chebyshevs-inequality/) | (observed) | pf5a:mpr p.16 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz)): exercise 48 calls it a better one-sided estimate than Chebyshev's |
| → attributed-to | `person:f-p-cantelli` (no concept record yet) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz)): answer 48 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.34: answer 48 names Cantelli's inequality Pr(X >= E X + a) <= var(X)/(var(X) + a^2); match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.34: answer 48 names Cantelli's inequality Pr(X >= E X + a) <= var(X)/(var(X) + a^2); match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q3711841`](https://www.wikidata.org/wiki/Q3711841) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Cantelli's inequality' is about Q3711841 ('Cantelli's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q3711841 returned as Cantelli's inequality (enwiki 'Cantelli's inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.34: answer 48 names Cantelli's inequality Pr(X >= E X + a) <= var(X)/(var(X) + a^2); match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | `en:Cantelli's inequality` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q3711841 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q3711841 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.34: answer 48 names Cantelli's inequality Pr(X >= E X + a) <= var(X)/(var(X) + a^2); match judged agree (match strength remains a classification judgement) |
