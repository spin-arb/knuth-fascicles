# Theorem 7.2.1.3L (rank of a combination in lexicographic order)

> The combination c_t...c_2c_1 is visited after exactly C(c_t,t)+...+C(c_2,2)+C(c_1,1) others by Algorithms 7.2.1.3L and T, a property noticed by Derrick Lehmer (1964) (pf3a pp.5-6); it underlies the combinatorial number system.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/theorem-7-2-1-3l/

Concept `theorem-7-2-1-3l`, type theorem.

# Theorem 7.2.1.3L (rank of a combination in lexicographic order)

The combination c_t...c_2c_1 is visited after exactly C(c_t,t)+...+C(c_2,2)+C(c_1,1) others by Algorithms 7.2.1.3L and T, a property noticed by Derrick Lehmer (1964) (pf3a pp.5-6); it underlies the combinatorial number system.

- **Record**: `theorem-7-2-1-3l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-3l.toml))
- **Type**: theorem
- **Aliases**: Lehmer's rank formula

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.3:thm-L` (no unit record yet) |
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf3a/7.2.1.3/) |
| defined | `v4a:7.2.1.3:thm-L` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/combinatorial-number-system/) | (observed) | pf3a p.6 |
| → analyses | [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-1-3l/) | (observed) | pf3a p.6: position of each combination in the algorithm's output |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`05A10`](https://zbmath.org/classification/?q=cc%3A05A10) Factorials, binomial coefficients, combinatorial functions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Factorials, binomial coefficients, combinatorial functions' covers it, broadMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q5150829`](https://www.wikidata.org/wiki/Q5150829) | related | (observed) | Wikidata item 'Combinatorial number system' (concept in mathematics), enwiki sitelink en:Combinatorial_number_system, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: the rank C(c_t,t)+...+C(c_1,1), the combinatorial number system's representation; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Combinatorial_number_system`](https://en.wikipedia.org/wiki/Combinatorial_number_system) | related | (observed) | enwiki sitelink of Wikidata Q5150829 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: the rank C(c_t,t)+...+C(c_1,1), the combinatorial number system's representation; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): the rank of a combination; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
