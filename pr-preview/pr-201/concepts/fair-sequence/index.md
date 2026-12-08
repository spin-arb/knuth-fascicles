# Fair sequence

> A sequence Yn with E(Y(n+1) | Y0, ..., Yn) = 0 (or with respect to auxiliary Xn); the unbiased increments of a martingale. Independent zero-mean variables are fair, and multiplying each term by any function of the past keeps it fair.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/fair-sequence/

Concept `fair-sequence`, type mathematical-object.

# Fair sequence

A sequence Yn with E(Y(n+1) | Y0, ..., Yn) = 0 (or with respect to auxiliary Xn); the unbiased increments of a martingale. Independent zero-mean variables are fair, and multiplying each term by any function of the past keeps it fair.

- **Record**: `fair-sequence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fair-sequence.toml))
- **Type**: mathematical-object
- **Aliases**: martingale differences, fair with respect to a sequence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/mpr/), p. 7 (draft pagination); observed): Yn is fair with respect to Xn if Yn is a function of X0..Xn and E(Y(n+1) | X0, ..., Xn) = 0; fair if E(Y(n+1) | Y0, ..., Yn) = 0. The text cites exercise 77 for the implications between these forms: an auxiliary sequence is sufficient but not necessary for defining fair sequences and martingales.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz) p.7

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/mpr/), p. 7 (draft pagination); observed): Every sequence of independent mean-zero random variables is fair; if Yn is fair with respect to Xn, so is fn(X0, ..., X(n-1)) Yn for almost any functions fn (small enough for E to exist).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz) p.7
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/mpr/), p. 7 (draft pagination); observed): Fairness and martingales are essentially equivalent: differences of a martingale are fair and partial sums of a fair sequence are a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/martingale/) | (observed) | pf5a:mpr p.7 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz)): defined alongside martingales as their increments |
| ← required by | [Hoeffding-Azuma inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/hoeffding-azuma-inequality/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz)): stated for fair sequences |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (observed) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: martingales with discrete parameter, MPR's only kind; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Martingales with discrete parameter' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.7: fair sequences, with the margin entry 'martingale differences, see fair sequences'; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a class of stochastic processes; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics → Stochastic processes' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.7: fair sequences, with the margin entry 'martingale differences, see fair sequences'; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q3707378`](https://www.wikidata.org/wiki/Q3707378) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Martingale difference sequence' is about Q3707378 ('Martingale difference sequence') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: fair sequences are martingale differences (the record's alias); second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q3707378 returned as Martingale difference sequence (enwiki 'Martingale difference sequence'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.7: fair sequences, with the margin entry 'martingale differences, see fair sequences'; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | `en:Martingale difference sequence` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q3707378 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q3707378 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.7: fair sequences, with the margin entry 'martingale differences, see fair sequences'; match judged agree (match strength remains a classification judgement) |
