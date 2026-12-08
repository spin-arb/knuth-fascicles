# Stopping rule

> A sequence of 0-1 functions Nn(x0, ..., x(n-1)), with N0 = 1, that once 0 stays 0; the stopping time N is the sum of the Nn evaluated on the observed sequence. Applying it to a martingale freezes the martingale once play stops.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/stopping-rule/

Concept `stopping-rule`, type mathematical-object.

# Stopping rule

A sequence of 0-1 functions Nn(x0, ..., x(n-1)), with N0 = 1, that once 0 stays 0; the stopping time N is the sum of the Nn evaluated on the observed sequence. Applying it to a martingale freezes the martingale once play stops.

- **Record**: `stopping-rule` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stopping-rule.toml))
- **Type**: mathematical-object

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 7 (draft pagination); observed): Each Nn(x0, ..., x(n-1)) is 0 or 1, and Nn = 0 implies N(n+1) = 0; N0 = 1. The number of steps before stopping is N = N1(X0) + N2(X0, X1) + N3(X0, X1, X2) + ...; Nn really records 'still going'.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.7

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 8 (draft pagination); observed): A martingale Zn = Y0 + ... + Yn is stopped by using Y'n = Nn(X0, ..., X(n-1)) Yn; a gambler who quits when ahead uses N(n+1) = \[Z'n \<= 0\].
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.8

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/exercises/), p. 20 (draft pagination); observed): Wald-type identity: for independent nonnegative Xn and any stopping rule, E S_N = E of the sum of E Xk over k \<= N.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.20 (exercise 83)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/martingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): stopping a martingale |
| ← required by | [Optional stopping principle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/optional-stopping-principle/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): stated for stopping rules |
| ← required by | [Wald's equation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/wald-equation/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): stated for an arbitrary stopping rule |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`60G40`](https://zbmath.org/classification/?q=cc%3A60G40) Stopping times; optimal stopping problems; gambling theory | broader external class | (provisional) | code and label 'Stopping times; optimal stopping problems; gambling theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: stopping times |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a notion about stochastic processes |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q1288707`](https://www.wikidata.org/wiki/Q1288707) | close match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Stopping time' is about Q1288707 ('stopping time') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MPR's 0-1 functions Nn define a stopping time |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikipedia/) | `en:Stopping time` | close match | (provisional) | article title confirmed as the enwiki sitelink of Q1288707 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
