# Second moment principle

> Pr(X > 0) >= (E X)^2/E(X^2): a lower bound on the probability that a count is positive, valid for real nonnegative X and even for X with negative values provided E X >= 0. It yields Cantelli's one-sided inequality and the Paley-Zygmund inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/second-moment-principle/

Concept `second-moment-principle`, type theorem.

# Second moment principle

Pr(X > 0) >= (E X)^2/E(X^2): a lower bound on the probability that a count is positive, valid for real nonnegative X and even for X with negative values provided E X >= 0. It yields Cantelli's one-sided inequality and the Paley-Zygmund inequality.

- **Record**: `second-moment-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/second-moment-principle.toml))
- **Type**: theorem
- **Aliases**: Pr(X > 0) >= (E X)^2 / E X^2

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(X \> 0) \>= (E X)^2/E(X^2) for nonnegative integer-valued X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz) p.4
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/mpr/), p. 5 (draft pagination); observed): The bound holds for nonnegative real X (exercise 46), and for X with arbitrary negative values provided E X \>= 0 (exercise 47); see also exercise 118.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz) p.5
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/mpr/exercises/), p. 16 (draft pagination); observed): For independent zero-mean X1..Xn with variances sigma_k^2 it gives the one-sided estimate Pr(X1 + ... + Xn \>= a) \<= (sum sigma_k^2)/(a^2 + sum sigma_k^2) for a \>= 0, better than Chebyshev's.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz) p.16 (exercise 48)
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/mpr/), p. 5 (draft pagination); observed): E X^2 = E(X^2 | X \> 0) Pr(X \> 0) \>= (E(X | X \> 0))^2 Pr(X \> 0) = (E X)^2/Pr(X \> 0).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz)): proof by conditioning on X > 0 |
| ← required by | [Cantelli's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cantelli-inequality/) | (observed) | pf5a:mpr p.34 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz)): answer 48 derives it from exercise 47 |
| ← required by | [Paley-Zygmund inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/paley-zygmund-inequality/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz)): exercise 118 asks for a proof from it |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05D40`](https://zbmath.org/classification/?q=cc%3A05D40) Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.) | broader external class | (observed) | code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: the second moment method of the probabilistic method; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Probabilistic methods in extremal combinatorics, including polynomial methods (combinatorial Nullstellensatz, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: 'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | related | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: 'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003625` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: used to bound combinatorial counts; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Discrete mathematics → Combinatorics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: 'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q7443739`](https://www.wikidata.org/wiki/Q7443739) | close match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Second moment method' is about Q7443739 ('second moment method') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's method rests on the same bound Pr(X>0) >= (E X)^2/E X^2; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q7443739 returned as second moment method (enwiki 'Second moment method'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: 'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | `en:Second moment method` | close match | (observed) | article title confirmed as the enwiki sitelink of Q7443739 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q7443739 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: 'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2; match judged agree (match strength remains a classification judgement) |
