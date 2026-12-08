# Coupling

> Redefining random variables from different probability spaces on one common space without changing their individual distributions, so they can be compared directly; the product space always works, but cleverer couplings use fewer events, make X <= Y whenever X is stochastically smaller, or maximise 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/coupling-of-random-variables/

Concept `coupling-of-random-variables`, type technique.

# Coupling

Redefining random variables from different probability spaces on one common space without changing their individual distributions, so they can be compared directly; the product space always works, but cleverer couplings use fewer events, make X <= Y whenever X is stochastically smaller, or maximise Pr(X = Y).

- **Record**: `coupling-of-random-variables` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/coupling-of-random-variables.toml))
- **Type**: technique
- **Aliases**: coupling from the past

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): X on Omega' and Y on Omega'' are coupled on Omega when Pr(X = x) = Pr'(X = x) and Pr(Y = y) = Pr''(Y = y) for all x, y; the product Omega' x Omega'' with product probabilities always works.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.22 (exercise 107)

### How it works

- **method** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) p. 42 (draft pagination); observed): 'Coupling from the past' is named in answer 103 as the technique of its part (f), in a monotone Monte Carlo setting.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.42 (answer 103)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): If Pr'(X \>= n) \<= Pr''(Y \>= n) for all integers n, X and Y can be coupled so that X \<= Y always.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.22 (exercise 108)
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): With rk = min(pk, qk) and r = r1 + ... + rn, every coupling has Pr(X = Y) \<= r, and some coupling achieves r.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.22 (exercise 110, part (a) on p.23)

### Examples

- **example** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/exercises/), p. 22 (draft pagination); observed): Two two-event spaces with probabilities p and q can be coupled with three events when p differs from q, and with two when p = q; three-event distributions can always be coupled with five events, and some need five.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz) p.22 (exercise 107)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Probability space (discrete)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/probability-space/) | (observed) | pf5a:mpr p.22 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc5a-ps-gz)): constructs a common probability space |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | related | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: couplings prove stochastic orderings |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`60J10`](https://zbmath.org/classification/?q=cc%3A60J10) Markov chains (discrete-time Markov processes on discrete state spaces) | related | (provisional) | code and label 'Markov chains (discrete-time Markov processes on discrete state spaces)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: coupling from the past (an alias) samples Markov chains |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`60A05`](https://zbmath.org/classification/?q=cc%3A60A05) Axioms; other general questions in probability | broader external class | (provisional) | code and label 'Axioms; other general questions in probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a general construction on probability spaces |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probabilistic technique |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/acm-ccs-2012/) | `10002950.10003648.10003670.10003677` | related | (provisional) | concept 'Mathematics of computing → Probability and statistics → Probabilistic reasoning algorithms → Markov-chain Monte Carlo methods' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: coupling from the past is an exact MCMC sampler |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikidata/) | [`Q1784133`](https://www.wikidata.org/wiki/Q1784133) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Coupling (probability)' is about Q1784133 ('coupling') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: same notion |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikipedia/) | `en:Coupling (probability)` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q1784133 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikidata/) | [`Q5178037`](https://www.wikidata.org/wiki/Q5178037) | narrower external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Coupling from the past' is about Q5178037 ('Coupling from the past') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: coupling from the past, the record's alias |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikipedia/) | `en:Coupling from the past` | narrower external class | (provisional) | article title confirmed as the enwiki sitelink of Q5178037 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
