# Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)

> Visits all partitions of {1,...,n} as restricted growth strings in lexicographic order, keeping b_j = 1 + max(a_1..a_{j-1}); the scheme is credited to George Hutchinson (1963) (pf3b p.26, steps H1-H6); exercise 47 shows its expensive steps are rare.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-2-1-5h/

Concept `algorithm-7-2-1-5h`, type algorithm.

# Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)

Visits all partitions of {1,...,n} as restricted growth strings in lexicographic order, keeping b_j = 1 + max(a_1..a_{j-1}); the scheme is credited to George Hutchinson (1963) (pf3b p.26, steps H1-H6); exercise 47 shows its expensive steps are rare.

- **Record**: `algorithm-7-2-1-5h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-5h.toml))
- **Type**: algorithm
- **Aliases**: Hutchinson's algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf3b/7.2.1.5/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/restricted-growth-string/) | (observed) | pf3b p.26 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/wikidata/) | [`Q381060`](https://www.wikidata.org/wiki/Q381060) | related | (provisional) | Wikidata item 'partition of a set' (mathematical ways to group elements of a set), enwiki sitelink en:Partition_of_a_set, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: visits all partitions of {1,...,n} |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/wikipedia/) | [`en:Partition_of_a_set`](https://en.wikipedia.org/wiki/Partition_of_a_set) | related | (provisional) | enwiki sitelink of Wikidata Q381060 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: visits all partitions of {1,...,n} |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
