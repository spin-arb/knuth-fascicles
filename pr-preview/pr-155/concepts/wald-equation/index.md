# Wald's equation

> For independent nonnegative random variables with a common mean and any stopping rule, the expected stopped sum equals the expected number of terms times the mean: E S_N = (E N)(E X1).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/wald-equation/

Concept `wald-equation`, type theorem.

# Wald's equation

For independent nonnegative random variables with a common mean and any stopping rule, the expected stopped sum equals the expected number of terms times the mean: E S_N = (E N)(E X1).

- **Record**: `wald-equation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/wald-equation.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/exercises/), p. 20 (draft pagination); observed): For independent nonnegative Xn, Sn = X1 + ... + Xn and a stopping rule with stopping time N, E S_N = E of the sum of E Xk for k \<= N; when every E Xn = E X1 this is Wald's equation E S_N = (E N)(E X1).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.20 (exercise 83 (HM22))

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/) p. 39 (draft pagination); observed): A. Wald, Annals of Mathematical Statistics 15 (1944), 283-296.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz) p.39 (answer 83)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Stopping rule](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/stopping-rule/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz)): stated for an arbitrary stopping rule |
| → attributed-to | `person:a-wald` (no concept record yet) | (observed) | pf5a:mpr p.39 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc5a-ps-gz)): answer 83 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`60G50`](https://zbmath.org/classification/?q=cc%3A60G50) Sums of independent random variables; random walks | broader external class | (provisional) | code and label 'Sums of independent random variables; random walks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: sums of independent random variables |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`60G40`](https://zbmath.org/classification/?q=cc%3A60G40) Stopping times; optimal stopping problems; gambling theory | related | (provisional) | code and label 'Stopping times; optimal stopping problems; gambling theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: concerns sums stopped by a stopping rule |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a theorem about stochastic processes |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikidata/) | [`Q937458`](https://www.wikidata.org/wiki/Q937458) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Wald's equation' is about Q937458 ('Wald's equation') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: E S_N = (E N)(E X1) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/wikipedia/) | `en:Wald's equation` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q937458 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
