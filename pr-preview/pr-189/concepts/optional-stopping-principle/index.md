# Optional stopping principle

> If a stopping rule always stops within m steps, the stopped martingale has E Z_N = E Z_0; for submartingales no bounded stopping rule increases the expected outcome. MPR's route to the maximal inequality.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/optional-stopping-principle/

Concept `optional-stopping-principle`, type theorem.

# Optional stopping principle

If a stopping rule always stops within m steps, the stopped martingale has E Z_N = E Z_0; for submartingales no bounded stopping rule increases the expected outcome. MPR's route to the maximal inequality.

- **Record**: `optional-stopping-principle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optional-stopping-principle.toml))
- **Type**: theorem
- **Aliases**: no stopping rule changes a martingale's expected outcome

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/mpr/), p. 8 (draft pagination); observed): If Nm is identically zero (stop within m steps), Z'm = Z'N and so E Z'N = E Z'm = E Z'0 = E Z0.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz) p.8
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/mpr/), p. 8 (draft pagination); observed): A stopped submartingale is a submartingale, and with stopping guaranteed within m steps E Zm \>= E Z_N: no bounded stopping rule increases a submartingale's expected outcome.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz) p.8

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/mpr/), p. 8 (draft pagination); observed): Illustrated by the game Ace Now (exercise 82).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/stopping-rule/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz)): stated for stopping rules |
| → requires | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/martingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz)): a property of martingales |
| ← exemplified by | [Ace Now (card game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/ace-now/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz)): introduced to illustrate it |
| ← required by | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz)): proved by a stopping rule (exercise 86) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`60G40`](https://zbmath.org/classification/?q=cc%3A60G40) Stopping times; optimal stopping problems; gambling theory | broader external class | (observed) | code and label 'Stopping times; optimal stopping problems; gambling theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: stopping times and martingales; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Stopping times; optimal stopping problems; gambling theory' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.8: the optional stopping principle for stopping rules that stop within m steps; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | related | (observed) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a theorem about discrete martingales; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Martingales with discrete parameter' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.8: the optional stopping principle for stopping rules that stop within m steps; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a theorem about stochastic processes; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics → Stochastic processes' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.8: the optional stopping principle for stopping rules that stop within m steps; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikidata/) | [`Q2027347`](https://www.wikidata.org/wiki/Q2027347) | close match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Optional stopping theorem' is about Q2027347 ('optional stopping theorem') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MPR states the bounded-stopping case of the theorem; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q2027347 returned as optional stopping theorem (enwiki 'Optional stopping theorem'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.8: the optional stopping principle for stopping rules that stop within m steps; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikipedia/) | `en:Optional stopping theorem` | close match | (observed) | article title confirmed as the enwiki sitelink of Q2027347 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q2027347 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.8: the optional stopping principle for stopping rules that stop within m steps; match judged agree (match strength remains a classification judgement) |
