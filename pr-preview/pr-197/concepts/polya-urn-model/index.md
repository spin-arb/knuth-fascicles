# Pólya's urn model

> An urn starting with one red and one black ball; each step draws a ball at random and returns it with another of the same colour. All n+1 compositions at level n are equally likely, yet early imbalances persist; the red fraction is a martingale. Friedman's urn adds the opposite colour instead.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/polya-urn-model/

Concept `polya-urn-model`, type mathematical-object.

# Pólya's urn model

An urn starting with one red and one black ball; each step draws a ball at random and returns it with another of the same colour. All n+1 compositions at level n are equally likely, yet early imbalances persist; the red fraction is a martingale. Friedman's urn adds the opposite colour instead.

- **Record**: `polya-urn-model` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/polya-urn-model.toml))
- **Type**: mathematical-object
- **Aliases**: Eggenberger-Pólya urn, Friedman's urn

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/), p. 6 (draft pagination); observed): Start with (r, b) = (1, 1); repeatedly draw a random ball, replace it, and add a ball of the same colour. Fig. P (p.7) shows the levels with branch probabilities r/(r+b) and b/(r+b).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.6
- **construction** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/exercises/), p. 19 (draft pagination); observed): Bernard Friedman's urn: add a ball of the opposite colour; the level probabilities change markedly (exercise 74), and exercise 75 asks for a martingale for it.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.19 (exercises 74-75)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/), p. 6 (draft pagination); observed): All n + 1 nodes on level n are reached with probability 1/(n + 1), and at any given step the chance of drawing red is 1/2; after a first black draw the probability that red ever overtakes black is 2 ln 2 - 1, about .386 (exercise 88).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.6
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) p. 39 (draft pagination); observed): In every generalisation that adds kn balls of the chosen colour at step n (kn possibly negative, while balls remain), red/(red + black) is still a martingale.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.39 (answer 82(a))
- **formula** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/), p. 6 (draft pagination); observed): The ratio r/(r + b) is a martingale: with X0 = 1 and Xn = \[the nth ball is red\], Zn = (X0 + ... + Xn)/(n + 2).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.6

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/), p. 6 (draft pagination); observed): F. Eggenberger and G. Pólya, Zeitschrift für angewandte Math. und Mech. 3 (1923), 279-289.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf5a/mpr/) |
| defined | v4f5 [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4f5/mpr/) |
| defined | v4b [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/v4b/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/martingale/) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz)): the text's first example of a martingale |
| → attributed-to | `person:g-polya` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz)): Eggenberger and Pólya 1923 |
| → attributed-to | `person:f-eggenberger` (no concept record yet) | (observed) | pf5a:mpr p.6 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz)): Eggenberger and Pólya 1923 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/mpr-facets-second-reader/) | `research/crosswalk/mpr-facets-second-reader/` | 3 observation | 4 |
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (observed) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: the red fraction is MPR's example martingale; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Martingales with discrete parameter' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | related | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: an urn model of combinatorial probability; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) code and label 'Combinatorial probability' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (observed) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a stochastic process; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) concept 'Mathematics of computing → Probability and statistics → Stochastic processes' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q2120628`](https://www.wikidata.org/wiki/Q2120628) | exact match | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Pólya urn model' is about Q2120628 ('Pólya urn model') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the same urn model; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q2120628 returned as Pólya urn model (enwiki 'Pólya urn model'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikipedia/) | `en:Pólya urn model` | exact match | (observed) | article title confirmed as the enwiki sitelink of Q2120628 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) title confirmed as the enwiki sitelink of Q2120628 in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q36938`](https://www.wikidata.org/wiki/Q36938) | broader external class | (observed) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Urn problem' is about Q36938 ('urn problem') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: urn problems in general; second reading 2026-12-08, [`research/crosswalk/mpr-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader:) item Q36938 returned as urn problem (enwiki 'Urn problem'; [`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)) in this reader's Wikidata Query Service answer ([`research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)); read on pf5a ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc5a-ps-gz), sha256 81293c62…, fetched afresh, digest checked) p.6: the Eggenberger-Polya urn whose red fraction is a martingale; match judged agree (match strength remains a classification judgement) |
