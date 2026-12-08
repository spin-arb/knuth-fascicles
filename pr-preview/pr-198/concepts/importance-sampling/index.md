# Importance sampling

> Estimating E f(Y) by sampling X from a convenient distribution x and averaging rho(Xj) f(Xj), where rho = y/x weights each sample by its importance; MPR shows that about 2^D(y||x) samples are needed: c^4 2^D(y||x) samples with c > 1 give a relatively accurate estimate, and fewer than 2^D(y||x) a poo

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/importance-sampling/

Concept `importance-sampling`, type technique.

# Importance sampling

Estimating E f(Y) by sampling X from a convenient distribution x and averaging rho(Xj) f(Xj), where rho = y/x weights each sample by its importance; MPR shows that about 2^D(y||x) samples are needed: c^4 2^D(y||x) samples with c > 1 give a relatively accurate estimate, and fewer than 2^D(y||x) a poor one.

- **Record**: `importance-sampling` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/importance-sampling.toml))
- **Type**: technique

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): With n = c^4 2^D(y||x) and c \> 1, |E(f) - En(f)| \<= ||f|| (1/c + 2 sqrt(Delta_c)), where ||f|| = (E f(Y)^2)^(1/2) and Delta_c = Pr(rho(Y) \> c^2 2^D(y||x)); with c \< 1, Pr(En(1) \>= a) \<= c^2 + (1 - Delta_c)/a for 0 \< a \< 1.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.25 (exercise 124; read on a 250 dpi page render)
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): E f(Y) = E(rho(X) f(X)); the estimator is En(f) = (rho(X1) f(X1) + ... + rho(Xn) f(Xn))/n with independent Xj distributed as x.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.25 (exercise 124 (HM22))

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 25 (draft pagination); observed): Its 'importance' rho(t) measures the X-value t relative to the Y-value t; useful when x is easy to sample and y is not.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.25 (exercise 124)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Relative entropy (Kullback-Leibler divergence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/relative-entropy/) | (observed) | pf5a:mpr p.25 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): the sample size is governed by D(y\|\|x) |
| ← specialised by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.26: 'special cases of so-called importance sampling' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5b-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | code and label 'Monte Carlo methods' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a Monte Carlo variance-reduction method; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Monte Carlo methods' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`62D05`](https://zbmath.org/classification/?q=cc%3A62D05) Sampling theory, sample surveys | related | (observed) | code and label 'Sampling theory, sample surveys' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: sampling theory; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Sampling theory, sample surveys' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`94A17`](https://zbmath.org/classification/?q=cc%3A94A17) Measures of information, entropy | related | (observed) | code and label 'Measures of information, entropy' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: MPR measures its cost in relative entropy, about 2^D(y\|\|x) samples; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Measures of information, entropy' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/acm-ccs-2012/) | `10002950.10003648.10003671` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probabilistic algorithm; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics → Probabilistic algorithms' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1539564`](https://www.wikidata.org/wiki/Q1539564) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Importance sampling' is about Q1539564 ('importance sampling') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: same method; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q1539564 returned as importance sampling (enwiki 'Importance sampling'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | `en:Importance sampling` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q1539564 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q1539564 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.25: importance sampling, with sample size governed by D(y\|\|x) (exercise 124); match judged agree (match strength remains a classification judgement) |
