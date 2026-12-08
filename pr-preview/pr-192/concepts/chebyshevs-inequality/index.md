# Chebyshev's inequality (Bienaymé-Chebyshev)

> Pr(|X - E X| >= r) <= var(X)/r^2: Markov's inequality with f(x) = (x - E X)^2. Kolmogorov's maximal inequality strengthens it for partial sums.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/chebyshevs-inequality/

Concept `chebyshevs-inequality`, type theorem.

# Chebyshev's inequality (Bienaymé-Chebyshev)

Pr(|X - E X| >= r) <= var(X)/r^2: Markov's inequality with f(x) = (x - E X)^2. Kolmogorov's maximal inequality strengthens it for partial sums.

- **Record**: `chebyshevs-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/chebyshevs-inequality.toml))
- **Type**: theorem
- **Aliases**: Bienaymé-Chebyshev inequality

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5a/mpr/), p. 4 (draft pagination); observed): Pr(|X - E X| \>= r) \<= var(X)/r^2, the 19th-century inequality of Bienaymé and Chebyshev, obtained from Markov's inequality with f(x) = (x - E X)^2.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz) p.4

### Limitations

- **limitation** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5a/mpr/), p. 9 (draft pagination); observed): For a sum of independent zero-mean variables it bounds only the final partial sum; Kolmogorov's inequality gives the same bound 1 - 1/t^2 for all partial sums simultaneously.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz)): the case f(x) = (x - E X)^2 |
| → attributed-to | `person:i-j-bienayme` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz)): Bienaymé and Chebyshev |
| → attributed-to | `person:p-l-chebyshev` (no concept record yet) | (observed) | pf5a:mpr p.4 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz)): Bienaymé and Chebyshev |
| ← generalised by | [Cantelli's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/cantelli-inequality/) | (observed) | pf5a:mpr p.16 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz)): exercise 48 calls it a better one-sided estimate than Chebyshev's |
| ← generalised by | [Kolmogorov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/kolmogorovs-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz)): bounds every partial sum, not just the last |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (observed) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Inequalities; stochastic orderings' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Chebyshev's inequality as Markov's with f = (x - E X)^2; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Chebyshev's inequality as Markov's with f = (x - E X)^2; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q249514`](https://www.wikidata.org/wiki/Q249514) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Chebyshev's inequality' is about Q249514 ('Chebyshev's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q249514 returned as Chebyshev's inequality (enwiki 'Chebyshev's inequality'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Chebyshev's inequality as Markov's with f = (x - E X)^2; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | `en:Chebyshev's inequality` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q249514 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article's subject is the same inequality; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q249514 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.4: Chebyshev's inequality as Markov's with f = (x - E X)^2; match judged agree (match strength remains a classification judgement) |
