# Submartingale and supermartingale

> E(Z(n+1) | Z0, ..., Zn) >= Zn (sub) or <= Zn (super); a martingale is both. Convex functions of martingales are submartingales, which makes them common.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/submartingale/

Concept `submartingale`, type mathematical-object.

# Submartingale and supermartingale

E(Z(n+1) | Z0, ..., Zn) >= Zn (sub) or <= Zn (super); a martingale is both. Convex functions of martingales are submartingales, which makes them common.

- **Record**: `submartingale` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/submartingale.toml))
- **Type**: mathematical-object
- **Aliases**: supermartingale

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/), p. 8 (draft pagination); observed): A submartingale satisfies E(Z(n+1) | Z0, ..., Zn) \>= Zn, a supermartingale the reverse; expectations increase (respectively decrease) with n. The names are the reverse of what one might expect.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz) p.8

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/), p. 8 (draft pagination); observed): If Zn is a martingale and f is convex then f(Zn) is a submartingale (exercise 84): so are |Zn|, max(Zn, c), Zn^2 and e^Zn, and for positive Zn also Zn^3, 1/Zn, ln(1/Zn) and Zn ln Zn.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Martingale](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/martingale/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): a martingale is both a sub- and a supermartingale |
| ← required by | [Maximal inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/maximal-inequality/) | (observed) | pf5a:mpr p.8 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): stated for nonnegative submartingales |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | broader external class | (provisional) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: martingales with discrete parameter, MPR's only kind |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/acm-ccs-2012/) | `10002950.10003648.10003700` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics → Stochastic processes' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a class of stochastic processes |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`60G48`](https://zbmath.org/classification/?q=cc%3A60G48) Generalizations of martingales | related | (provisional) | code and label 'Generalizations of martingales' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: sub- and supermartingales generalise martingales |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikidata/) | [`Q534112`](https://www.wikidata.org/wiki/Q534112) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Martingale (probability theory)' is about Q534112 ('martingale') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: the article on martingales defines sub- and supermartingales |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikipedia/) | `en:Martingale (probability theory)` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q534112 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
