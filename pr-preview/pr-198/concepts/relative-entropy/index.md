# Relative entropy (Kullback-Leibler divergence)

> For distributions x and y with density rho = y/x, D(y||x) = sum y(t) lg(y(t)/x(t)): the bits of information lost when X is used to approximate Y. Nonnegative; mutual information and conditional entropy are built from it, and it sets the sample size of importance sampling.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/relative-entropy/

Concept `relative-entropy`, type mathematical-object.

# Relative entropy (Kullback-Leibler divergence)

For distributions x and y with density rho = y/x, D(y||x) = sum y(t) lg(y(t)/x(t)): the bits of information lost when X is used to approximate Y. Nonnegative; mutual information and conditional entropy are built from it, and it sets the sample size of importance sampling.

- **Record**: `relative-entropy` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/relative-entropy.toml))
- **Type**: mathematical-object
- **Aliases**: Kullback-Leibler divergence, D(y||x), mutual information, joint entropy

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): With Pr(X = t) = x(t), Pr(Y = t) = y(t) and rho(t) = y(t)/x(t), D(y||x) = E(rho(X) lg rho(X)) = E lg rho(Y) = sum_t y(t) lg(y(t)/x(t)), with 0 lg 0 and 0 lg(0/0) taken as 0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.24 (exercise 121)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): D(y||x) \>= 0 (part b); for x uniform on an m-set it is expressed through the entropy of Y (part d); mutual information I(X,Y) = D(z||w) for the joint z and the independent product w satisfies I = H_W - H_Z, so H(X,Y) \<= H(X) + H(Y); conditioning on more variables does not increase conditional entropy (part f).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.24 (exercise 121, continuing on p.25)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): A loaded die compared with a fair die (exercise 121(a)); D(y||x) as the expected information gained by Bayesian updating between two hypotheses (exercise 123, p.25).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.24 (exercises 121(a), 123)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Random variable](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/random-variable/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): defined for pairs of distributions |
| ← required by | [Importance sampling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/importance-sampling/) | (observed) | pf5a:mpr p.25 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): the sample size is governed by D(y\|\|x) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`94A17`](https://zbmath.org/classification/?q=cc%3A94A17) Measures of information, entropy | broader external class | (observed) | code and label 'Measures of information, entropy' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: measures of information, entropy; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Measures of information, entropy' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`62B10`](https://zbmath.org/classification/?q=cc%3A62B10) Statistical aspects of information-theoretic topics | related | (observed) | code and label 'Statistical aspects of information-theoretic topics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: statistical information-theoretic topics; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Statistical aspects of information-theoretic topics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/acm-ccs-2012/) | `10002950.10003712` | broader external class | (observed) | concept 'Mathematics of computing → Information theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: an information-theoretic quantity; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Information theory' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q255166`](https://www.wikidata.org/wiki/Q255166) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Kullback–Leibler divergence' is about Q255166 ('Kullback–Leibler divergence') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: D(y\|\|x) is the Kullback–Leibler divergence (the record's alias); second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q255166 returned as Kullback–Leibler divergence (enwiki 'Kullback–Leibler divergence'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | `en:Kullback–Leibler divergence` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q255166 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q255166 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1425564`](https://www.wikidata.org/wiki/Q1425564) | related | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Gibbs' inequality' is about Q1425564 ('Gibbs' inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: Gibbs' inequality is the nonnegativity of D(y\|\|x); second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q1425564 returned as Gibbs' inequality (enwiki 'Gibbs' inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y\|\|x) >= 0; match judged agree (match strength remains a classification judgement) |
