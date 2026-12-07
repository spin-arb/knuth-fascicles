# Theorem 7.2.1.3L (rank of a combination in lexicographic order)

> The combination c_t...c_2c_1 is visited after exactly C(c_t,t)+...+C(c_2,2)+C(c_1,1) others by Algorithms 7.2.1.3L and T, a property noticed by Derrick Lehmer (1964) (pf3a pp.5-6); it underlies the combinatorial number system.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/theorem-7-2-1-3l/

Concept `theorem-7-2-1-3l`, type theorem.

# Theorem 7.2.1.3L (rank of a combination in lexicographic order)

The combination c_t...c_2c_1 is visited after exactly C(c_t,t)+...+C(c_2,2)+C(c_1,1) others by Algorithms 7.2.1.3L and T, a property noticed by Derrick Lehmer (1964) (pf3a pp.5-6); it underlies the combinatorial number system.

- **Record**: `theorem-7-2-1-3l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-3l.toml))
- **Type**: theorem
- **Aliases**: Lehmer's rank formula

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/combinatorial-number-system/) | (observed) | pf3a p.6 |
| → analyses | [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/algorithm-7-2-1-3l/) | (observed) | pf3a p.6: position of each combination in the algorithm's output |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/msc2020/) | [`05A10`](https://zbmath.org/classification/?q=cc%3A05A10) Factorials, binomial coefficients, combinatorial functions | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikidata/) | [`Q5150829`](https://www.wikidata.org/wiki/Q5150829) | related | (provisional) | Wikidata item 'Combinatorial number system' (concept in mathematics), enwiki sitelink en:Combinatorial_number_system, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: the rank C(c_t,t)+...+C(c_1,1), the combinatorial number system's representation |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikipedia/) | [`en:Combinatorial_number_system`](https://en.wikipedia.org/wiki/Combinatorial_number_system) | related | (provisional) | enwiki sitelink of Wikidata Q5150829 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: the rank C(c_t,t)+...+C(c_1,1), the combinatorial number system's representation |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
