# Pólya's urn model

> An urn starting with one red and one black ball; each step draws a ball at random and returns it with another of the same colour. All n+1 compositions at level n are equally likely, yet early imbalances persist; the red fraction is a martingale. Friedman's urn adds the opposite colour instead.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/polya-urn-model/

Concept `polya-urn-model`, type mathematical-object.

# Pólya's urn model

An urn starting with one red and one black ball; each step draws a ball at random and returns it with another of the same colour. All n+1 compositions at level n are equally likely, yet early imbalances persist; the red fraction is a martingale. Friedman's urn adds the opposite colour instead.

- **Record**: `polya-urn-model` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/polya-urn-model.toml))
- **Type**: mathematical-object
- **Aliases**: Eggenberger-Pólya urn, Friedman's urn

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 6 (draft pagination); observed): Start with (r, b) = (1, 1); repeatedly draw a random ball, replace it, and add a ball of the same colour. Fig. P (p.7) shows the levels with branch probabilities r/(r+b) and b/(r+b).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.6
- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/exercises/), p. 19 (draft pagination); observed): Bernard Friedman's urn: add a ball of the opposite colour; the level probabilities change markedly (exercise 74), and exercise 75 asks for a martingale for it.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.19 (exercises 74-75)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 6 (draft pagination); observed): All n + 1 nodes on level n are reached with probability 1/(n + 1), and at any given step the chance of drawing red is 1/2; after a first black draw the probability that red ever overtakes black is 2 ln 2 - 1, about .386 (exercise 88).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.6
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) p. 39 (draft pagination); observed): In every generalisation that adds kn balls of the chosen colour at step n (kn possibly negative, while balls remain), red/(red + black) is still a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.39 (answer 82(a))
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 6 (draft pagination); observed): The ratio r/(r + b) is a martingale: with X0 = 1 and Xn = \[the nth ball is red\], Zn = (X0 + ... + Xn)/(n + 2).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.6

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/), p. 6 (draft pagination); observed): F. Eggenberger and G. Pólya, Zeitschrift für angewandte Math. und Mech. 3 (1923), 279-289.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/martingale/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): the text's first example of a martingale |
| → attributed-to | `person:g-polya` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): Eggenberger and Pólya 1923 |
| → attributed-to | `person:f-eggenberger` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc5a-ps-gz)): Eggenberger and Pólya 1923 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (provisional) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: the red fraction is MPR's example martingale |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (provisional) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: an urn model of combinatorial probability |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a stochastic process |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q2120628`](https://www.wikidata.org/wiki/Q2120628) | exact match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Pólya urn model' is about Q2120628 ('Pólya urn model') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the same urn model |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikipedia/) | `en:Pólya urn model` | exact match | (provisional) | article title confirmed as the enwiki sitelink of Q2120628 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/wikidata/) | [`Q36938`](https://www.wikidata.org/wiki/Q36938) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Urn problem' is about Q36938 ('urn problem') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: urn problems in general |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
