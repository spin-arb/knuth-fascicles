# Shadow (and upper shadow) of a set of combinations

> The shadow of a t-combination is the set of its (t-1)-element subsets, and the shadow of a family A the union of its members' shadows; the upper shadow adds one element from a universe U; both apply to multicombinations too (pf3a p.18). Minimal shadow sizes are given by Kruskal's function kappa_t N 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/shadow/

Concept `shadow`, type mathematical-object.

# Shadow (and upper shadow) of a set of combinations

The shadow of a t-combination is the set of its (t-1)-element subsets, and the shadow of a family A the union of its members' shadows; the upper shadow adds one element from a universe U; both apply to multicombinations too (pf3a p.18). Minimal shadow sizes are given by Kruskal's function kappa_t N (p.19) and approximated with Takagi's function (p.20, Fig. 27).

- **Record**: `shadow` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/shadow.toml))
- **Type**: mathematical-object
- **Aliases**: lower shadow, upper shadow, Kruskal's function kappa_t N

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf3a/7.2.1.3/) |
| defined | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/combination/) | (observed) | pf3a p.18 |
| → requires | [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/combinatorial-number-system/) | (observed) | pf3a p.19: kappa_t N is defined from the degree-t representation of N |
| ← proved by | [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-2-1-3k/) | (observed) | pf3a pp.18-19 |
| ← proved by | [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-2-1-3m/) | (observed) | pf3a p.19 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f3-textxt-22) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f3/) | p. 19, line $-2$ | math | Adds the initial condition on the sequence before the argument in the shadow material. | (observed) |
| [`err4f3.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f3-textxt-23) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f3/) | p. 20, line $-2$ | wording | "In cross order" becomes "in increasing cross order". | (observed) |
| [`err4f3.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f3-textxt-24) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f3/) | p. 22, line $-5$ | wording | Marks the start of the proof explicitly with a proof label. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`05D05`](https://zbmath.org/classification/?q=cc%3A05D05) Extremal set theory | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (extremal set theory); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Extremal set theory' covers it, broadMatch confirmed |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/oeis/) | [`A123572`](https://oeis.org/A123572) | related | (observed) | oeis.org A123572 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Kruskal-Macaulay function K_3(n), citing Section 7.2.1.3 Table 3; its data 0,3,5,6,6,8,9,9,10,10,10,12,... equal Table 3's kappa_3 row (pf3a p.21) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q3527102`](https://www.wikidata.org/wiki/Q3527102) | related | (observed) | Wikidata item 'Kruskal–Katona theorem' (a theorem about the numbers of faces of different dimensions in an abstract simplicial complex), enwiki sitelink en:Kruskal–Katona_theorem, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's text: minimal shadow sizes are given by Kruskal's function (the Kruskal-Katona theorem); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Kruskal–Katona_theorem`](https://en.wikipedia.org/wiki/Kruskal–Katona_theorem) | related | (observed) | enwiki sitelink of Wikidata Q3527102 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's text: minimal shadow sizes are given by Kruskal's function (the Kruskal-Katona theorem); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
