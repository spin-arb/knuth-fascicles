# Ludus Clericalis (Wibold's game of virtues)

> Bishop Wibold of Cambrai's dice game (c. 965) assigning one of 56 virtues to each multiset of three dice; Knuth uses it for the early knowledge of the 56 = C(8,3) throws and asks for the expected number of throws until every virtue has appeared, a coupon-collector problem with unequal probabilities.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/ludus-clericalis/

Concept `ludus-clericalis`, type puzzle.

# Ludus Clericalis (Wibold's game of virtues)

Bishop Wibold of Cambrai's dice game (c. 965) assigning one of 56 virtues to each multiset of three dice; Knuth uses it for the early knowledge of the 56 = C(8,3) throws and asks for the expected number of throws until every virtue has appeared, a coupon-collector problem with unequal probabilities.

- **Record**: `ludus-clericalis` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ludus-clericalis.toml))
- **Type**: puzzle
- **Aliases**: Wibold's dice game, game of 56 virtues

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/), p. 7 (draft pagination); observed): Each of the 56 unordered throws of three dice (combinations of 6 things 3 at a time with repetition, C(8,3)) names a virtue; players claim virtues as first thrown and the most virtuous wins; two virtues whose six dice total 21 combine. Balderic's chronicle about 150 years later records the table in lexicographic order.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.7 (pp.7-8); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 56 throws: 6 triples, 30 with one pair, 20 all different; pairs totalling 21 are complementary triples

### Cost and measurements

- **data** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/exercises/), p. 29 (draft pagination); observed): Exercise 10: equal chances would give 56 H56 ~ 258.2 throws, but the three kinds occur with probabilities 1/216, 1/72 and 1/36, so the expected number of throws to see all 56 is the integral from 0 to infinity of 1 - (1 - e^(-t/216))^6 (1 - e^(-t/72))^30 (1 - e^(-t/36))^20 dt ~ 546.6, about 42% of the bound 216 H216.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.29 (answer 10); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 56 H56 = 258.24, integral 546.56, ratio 0.425

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/), p. 8 (draft pagination); observed): Another medieval manuscript ordered the 56 throws ad hoc (12); Lydgate's 'Chaunce of the Dyse' (early 1400s) indexes 56 verses in decreasing lexicographic order.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz) p.8 (display (12))

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/multiset-combination/) | (observed) | pf4b:7.2.1.7 p.7: the 56 throws are the 3-combinations of 6 with repetition ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | broader external class | (provisional) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.29: expected waiting time to collect all 56 throws; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`01A35`](https://zbmath.org/classification/?q=cc%3A01A35) History of mathematics in Late Antiquity and medieval Europe | related | (provisional) | code and label 'History of mathematics in Late Antiquity and medieval Europe' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.7: a 10th-century game; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1148012`](https://www.wikidata.org/wiki/Q1148012) | related | (provisional) | Wikidata item 'coupon collector's problem' (probability Theory), enwiki sitelink en:Coupon_collector's_problem, fetched from Special:EntityData rev 2553134779 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: Knuth's exercise 10 on the game is a coupon-collector problem with unequal probabilities |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Coupon_collector's_problem`](https://en.wikipedia.org/wiki/Coupon_collector's_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1148012 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: Knuth's exercise 10 on the game is a coupon-collector problem with unequal probabilities |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
