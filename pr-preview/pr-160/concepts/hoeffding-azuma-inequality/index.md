# Hoeffding-Azuma inequality

> If a fair sequence has each term confined to an interval [an, bn] given the past, then Pr(Y1 + ... + Yn >= x) <= exp(-2x^2 / sum (bk - ak)^2), and twice that for the absolute value; the exponential tail bound for martingales with bounded increments.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/hoeffding-azuma-inequality/

Concept `hoeffding-azuma-inequality`, type theorem.

# Hoeffding-Azuma inequality

If a fair sequence has each term confined to an interval [an, bn] given the past, then Pr(Y1 + ... + Yn >= x) <= exp(-2x^2 / sum (bk - ak)^2), and twice that for the absolute value; the exponential tail bound for martingales with bounded increments.

- **Record**: `hoeffding-azuma-inequality` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hoeffding-azuma-inequality.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/), p. 9 (draft pagination); observed): If Yn is fair with an \<= Yn \<= bn given Y0..Y(n-1), then Pr(Y1 + ... + Yn \>= x) \<= exp(-2x^2/((b1 - a1)^2 + ... + (bn - an)^2)); the same bound holds for \<= -x, so Pr(|Y1 + ... + Yn| \>= x) \<= 2 exp(-2x^2/sum (bk - ak)^2). The an and bn may depend on Y0..Y(n-1).
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz) p.9
- **proof** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/exercises/), p. 20 (draft pagination); observed): Exponential moment: Pr(sum \>= x) \<= E e^(t sum)/e^(tx); bound e^(yt) for y in \[-p, q\] by e^f(t) + y e^g(t), show the resulting f(t) \<= t^2/8 by Taylor's formula, multiply through the fair sequence, and optimise t.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz) p.20 (exercise 90(a)-(f))

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/) [§mpr](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/), p. 9 (draft pagination); observed): W. Hoeffding, J. Amer. Statistical Association 58 (1963), 13-30; K. Azuma, Tohoku Math. Journal (2) 19 (1967), 357-367.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Fair sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/fair-sequence/) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): stated for fair sequences |
| → requires | [Markov's inequality](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/markovs-inequality/) | (observed) | pf5a:mpr p.20 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): exercise 90(a) is Markov's inequality with f = e^(tx) |
| → attributed-to | `person:w-hoeffding` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): Hoeffding 1963 |
| → attributed-to | `person:k-azuma` (no concept record yet) | (observed) | pf5a:mpr p.9 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): Azuma 1967 |
| ← required by | [Method of bounded differences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/method-of-bounded-differences/) | (observed) | pf5a:mpr p.10 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc5a-ps-gz)): the bound is Hoeffding-Azuma applied to the Doob martingale |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [mpr-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/research/crosswalk/mpr-first-placements/) | `research/crosswalk/mpr-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`60E15`](https://zbmath.org/classification/?q=cc%3A60E15) Inequalities; stochastic orderings | broader external class | (provisional) | code and label 'Inequalities; stochastic orderings' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a probability inequality; 60E15's scope is inequalities in probability |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/acm-ccs-2012/) | `10002950.10003648` | broader external class | (provisional) | concept 'Mathematics of computing → Probability and statistics' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement: a probability inequality; CCS has no finer class for inequalities |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikidata/) | [`Q2410467`](https://www.wikidata.org/wiki/Q2410467) | close match | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Azuma's inequality' is about Q2410467 ('Azuma's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MPR's form for fair sequences bounded in intervals (an,bn) is the Hoeffding refinement the article also states; name differs |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikipedia/) | `en:Azuma's inequality` | close match | (provisional) | article title confirmed as the enwiki sitelink of Q2410467 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: MPR's form for fair sequences bounded in intervals (an,bn) is the Hoeffding refinement the article also states; name differs |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`60G42`](https://zbmath.org/classification/?q=cc%3A60G42) Martingales with discrete parameter | related | (provisional) | code and label 'Martingales with discrete parameter' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); placement is a classification judgement: a tail bound for martingales with bounded differences |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikidata/) | [`Q1622794`](https://www.wikidata.org/wiki/Q1622794) | related | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Hoeffding's inequality' is about Q1622794 ('Hoeffding's inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: Hoeffding's inequality is the independent-summand case |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikipedia/) | `en:Hoeffding's inequality` | related | (provisional) | article title confirmed as the enwiki sitelink of Q1622794 by the Wikidata Query Service, 2026-12-08 ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: as for the Wikidata facet |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/wikidata/) | [`Q5158328`](https://www.wikidata.org/wiki/Q5158328) | broader external class | (provisional) | Wikidata Query Service 2026-12-08: the English Wikipedia article 'Concentration inequality' is about Q5158328 ('concentration inequality') ([`research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mpr-first-placements/data/wikidata-enwiki-titles-2026-12-08.json)); match strength is a judgement: concentration inequalities in general |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
