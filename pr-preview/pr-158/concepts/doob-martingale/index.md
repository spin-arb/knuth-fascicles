# Doob martingale

> Zn = E(Q | X0, ..., Xn) for any random variable Q and any sequence Xn, independent or not; it interpolates from E Q to Q as the inputs of an algorithm are revealed, so tail bounds on martingales become concentration bounds on algorithmic quantities.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/doob-martingale/

Concept `doob-martingale`, type mathematical-object.

# Doob martingale

Zn = E(Q | X0, ..., Xn) for any random variable Q and any sequence Xn, independent or not; it interpolates from E Q to Q as the inputs of an algorithm are revealed, so tail bounds on martingales become concentration bounds on algorithmic quantities.

- **Record**: `doob-martingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/doob-martingale.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 9 (draft pagination); observed): Given any sequence Xn and any random variable Q, Zn = E(Q | X0, ..., Xn) is a martingale (exercise 91). In applications Q is an aspect of an algorithm and the Xn are its inputs, for example its random bits.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.9

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 10 (draft pagination); observed): Hashing t objects into m random lists: Q = number of empty lists, Z0 = E Q = m (m - 1)^t/m^t, Zt = Q.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.10 (set-up begins p.9)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/), p. 9 (draft pagination); observed): J. L. Doob, Stochastic Processes (1953), page 92, Example 1; already in Trans. Amer. Math. Soc. 47 (1940), 486.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/martingale/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): a general class of martingales |
| → requires | [Conditional expectation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/conditional-expectation/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): defined by E(Q \| X0, ..., Xn) |
| → attributed-to | `person:j-l-doob` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): Doob 1940, 1953 |
| ← required by | [Method of bounded differences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/concepts/method-of-bounded-differences/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/sources/#src-fasc5a-ps-gz)): uses the Doob martingale of Q |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (provisional) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: martingales with discrete parameter, MPR's only kind |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a class of stochastic processes |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikidata/) | [`Q1972209`](https://www.wikidata.org/wiki/Q1972209) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Doob martingale' is about Q1972209 ('Doob martingale') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: Zn = E(Q \| X0..Xn), the same construction |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/classifications/wikipedia/) | `en:Doob martingale` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q1972209 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
