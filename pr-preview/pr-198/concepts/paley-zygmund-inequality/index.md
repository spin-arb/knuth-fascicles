# Paley-Zygmund inequality

> Pr(X >= x) >= (E X - x)^2/E X^2 for 0 <= x <= E X, a consequence of the second moment principle; answer 118 sharpens it and doubts the attribution.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/paley-zygmund-inequality/

Concept `paley-zygmund-inequality`, type theorem.

# Paley-Zygmund inequality

Pr(X >= x) >= (E X - x)^2/E X^2 for 0 <= x <= E X, a consequence of the second moment principle; answer 118 sharpens it and doubts the attribution.

- **Record**: `paley-zygmund-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/paley-zygmund-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): Pr(X \>= x) \>= (E X - x)^2/E(X^2) when 0 \<= x \<= E X.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.24 (exercise 118 (M20))
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) p. 46 (draft pagination); observed): Apply the second moment principle to Y = X - x, with exercise 47, obtaining the stronger bound (E X - x)^2/(E X^2 - x(2 E X - x)).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.46 (answer 118)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/) p. 46 (draft pagination); observed): The answer calls the attribution to Paley and Zygmund somewhat dubious.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz) p.46 (answer 118)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Second moment principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/second-moment-principle/) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): exercise 118 asks for a proof from it |
| → attributed-to | `person:r-e-a-c-paley` (no concept record yet) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): named in exercise 118 |
| → attributed-to | `person:a-zygmund` (no concept record yet) | (observed) | pf5a:mpr p.24 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz)): named in exercise 118 |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 118 proves the Paley-Zygmund inequality from the second moment principle; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 118 proves the Paley-Zygmund inequality from the second moment principle; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q2718608`](https://www.wikidata.org/wiki/Q2718608) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Paley–Zygmund inequality' is about Q2718608 ('Paley–Zygmund inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q2718608 returned as Paley–Zygmund inequality (enwiki 'Paley–Zygmund inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 118 proves the Paley-Zygmund inequality from the second moment principle; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | `en:Paley–Zygmund inequality` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q2718608 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q2718608 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.24: exercise 118 proves the Paley-Zygmund inequality from the second moment principle; match judged agree (match strength remains a classification judgement) |
