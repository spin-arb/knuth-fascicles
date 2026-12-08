# Partitions of a multiset (multipartitions)

> Ways to split a multiset into submultisets, equivalently to write a vector of nonnegative integers as a sum of such vectors; integer and set partitions are its two extreme cases, P. A. MacMahon began the subject, and p(n_1,...,n_m) counts them (pf3b pp.38-39, values (55)). Algorithm 7.2.1.5M generat

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/multiset-partition/

Concept `multiset-partition`, type mathematical-object.

# Partitions of a multiset (multipartitions)

Ways to split a multiset into submultisets, equivalently to write a vector of nonnegative integers as a sum of such vectors; integer and set partitions are its two extreme cases, P. A. MacMahon began the subject, and p(n_1,...,n_m) counts them (pf3b pp.38-39, values (55)). Algorithm 7.2.1.5M generates them, and they connect with radix sorting (p.40).

- **Record**: `multiset-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiset-partition.toml))
- **Type**: mathematical-object
- **Aliases**: multipartition, vector partition, bipartition, tripartition

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.5/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/integer-partition/) | (observed) | pf3b p.38: partitions of n are partitions of a multiset of n equal elements |
| → generalises | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-partition/) | (observed) | pf3b p.38: the other extreme case |
| ← required by | [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-5m/) | (observed) | pf3b p.39 |
| ← solved by | [Wallis's algorithm for listing factorizations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/wallis-factorization-algorithm/) | (observed) | pf4b:7.2.1.7 p.19: lists all factorizations, equivalent to multiset partitions ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:93`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f3-textxt-93) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/) | p. 74, line $-8$ | wording | Phrase "different multisets" becomes "types of multisets". | (observed) |
| [`err4f5.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f5-textxt-72) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/) | p. 144, rewording of exercise 177 | exercise | Exercise 177 [M21] reworded: generate partitions (and distinct-part multipartitions) of a multiset with s singletons and t doubletons via Algorithm 7.2.1.5M. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Partitions of sets' covers it, broadMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q864377`](https://www.wikidata.org/wiki/Q864377) | related | (provisional) | Wikidata item 'multiset' (set (in mathematics) with repetitions allowed), enwiki sitelink en:Multiset, fetched from Special:EntityData rev 2556376707 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: partitions of a multiset |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Multiset`](https://en.wikipedia.org/wiki/Multiset) | related | (provisional) | enwiki sitelink of Wikidata Q864377 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: partitions of a multiset |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | narrower external class | (provisional) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from Special:EntityData rev 2552845175 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: integer partitions are an extreme case named in the record |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: integer partitions are an extreme case named in the record |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
