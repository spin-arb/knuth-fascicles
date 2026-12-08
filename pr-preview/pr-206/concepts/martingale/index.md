# Martingale

> A sequence of real random variables Z0, Z1, ... with E(Z(n+1) | Z0, ..., Zn) = Zn, or defined from auxiliary variables Xn with Zn a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn. Equality of expectations that nonetheless yields tail inequalities, which is why MPR makes it central to the analys

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/martingale/

Concept `martingale`, type mathematical-object.

# Martingale

A sequence of real random variables Z0, Z1, ... with E(Z(n+1) | Z0, ..., Zn) = Zn, or defined from auxiliary variables Xn with Zn a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn. Equality of expectations that nonetheless yields tail inequalities, which is why MPR makes it central to the analysis of algorithms.

- **Record**: `martingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/martingale.toml))
- **Type**: mathematical-object
- **Aliases**: martingale with respect to a sequence, De Moivre's martingale, Fibonacci martingale

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/), p. 6 (draft pagination); observed): E(Z(n+1) | Z0, ..., Zn) = Zn for all n \>= 0, assuming the E Zn are well defined; with respect to a sequence Xn: Zn is a function of X0..Xn and E(Z(n+1) | X0, ..., Xn) = Zn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz) p.6

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/), p. 7 (draft pagination); observed): Martingales and fair sequences correspond: differences Yn = Zn - Z(n-1) of a martingale are fair, and partial sums of a fair sequence form a martingale (exercise 77 relates the two definitions).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz) p.7

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/exercises/), p. 19 (draft pagination); observed): De Moivre's martingale: for independent coin tosses with Pr(heads) = p, q = 1 - p, Zn = (q/p)^(2(X1 + ... + Xn) - n).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz) p.19 (exercise 79; answer p.38 cites The Doctrine of Chances (1718))
- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/exercises/), p. 24 (draft pagination); observed): For random binary search trees built from uniform deviates, the level generating function of external nodes divided by the insertion-cost generating function g(n+1)(z) is a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz) p.24 (exercise 120)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/), p. 6 (draft pagination); observed): Named after a classic betting strategy (exercise 67); featured and developed by J. L. Doob, Stochastic Processes (Wiley, 1953).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): defined by conditional expectations |
| → attributed-to | `person:j-l-doob` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): Stochastic Processes (1953) |
| ← specialised by | [Doob martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/doob-martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): a general class of martingales |
| ← required by | [Fair sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/fair-sequence/) | (observed) | pf5a:mpr p.7 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): defined alongside martingales as their increments |
| ← required by | [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/optional-stopping-principle/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): a property of martingales |
| ← exemplified by | [Pólya's urn model](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/polya-urn-model/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): the text's first example of a martingale |
| ← approached by | [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/stopping-rule/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): stopping a martingale |
| ← generalised by | [Submartingale and supermartingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/submartingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz)): a martingale is both a sub- and a supermartingale |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (observed) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: martingales with discrete parameter, MPR's only kind; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Martingales with discrete parameter' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: martingales with discrete index n, defined by conditional expectations; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a class of stochastic processes; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics → Stochastic processes' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: martingales with discrete index n, defined by conditional expectations; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q534112`](https://www.wikidata.org/wiki/Q534112) | close match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Martingale (probability theory)' is about Q534112 ('martingale') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article treats continuous time too; MPR's are discrete; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q534112 returned as martingale (enwiki 'Martingale (probability theory)'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: martingales with discrete index n, defined by conditional expectations; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | `en:Martingale (probability theory)` | close match | (observed) | article title confirmed as the enwiki sitelink of Q534112 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q534112 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: martingales with discrete index n, defined by conditional expectations; match judged agree (match strength remains a classification judgement) |
