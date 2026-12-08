# Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)

> With C = pi/sqrt(6), the fraction of partitions of n with at most m = sqrt(n) ln n/(2C) + x sqrt(n) parts tends to the double-exponential distribution F(x) = exp(-e^(-Cx)/C); so almost all partitions have about sqrt(n) ln n/(2C) parts (equivalently, largest part). Discovered by P. Erdos and J. Lehne

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7-2-1-4e/

Concept `theorem-7-2-1-4e`, type theorem.

# Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)

With C = pi/sqrt(6), the fraction of partitions of n with at most m = sqrt(n) ln n/(2C) + x sqrt(n) parts tends to the double-exponential distribution F(x) = exp(-e^(-Cx)/C); so almost all partitions have about sqrt(n) ln n/(2C) parts (equivalently, largest part). Discovered by P. Erdos and J. Lehner (1941); proved by inclusion-exclusion with bracketing partial sums (pf3b pp.10-11, Fig. 29).

- **Record**: `theorem-7-2-1-4e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-4e.toml))
- **Type**: theorem
- **Aliases**: Erdos-Lehner theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.4:thm-E` (no unit record yet) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| defined | `v4a:7.2.1.4:thm-E` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-into-m-parts/) | (observed) | pf3b pp.9-10 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-35-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 36](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-36-about) | establishes | prove | (observed) |
| pf3b [§7.2.1.4 exercise 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-37-about) | concerns | prove | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A16`](https://zbmath.org/classification/?q=cc%3A05A16) Asymptotic enumeration | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Asymptotic enumeration' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P82`](https://zbmath.org/classification/?q=cc%3A11P82) Analytic theory of partitions | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Analytic theory of partitions' covers it, relatedMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): asymptotic enumeration of partitions by number of parts; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1096862`](https://www.wikidata.org/wiki/Q1096862) | related | (provisional) | Wikidata item 'Gumbel distribution' (probability distribution), enwiki sitelink en:Gumbel_distribution, fetched from Special:EntityData rev 2541697085 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the limit law is a Gumbel-type double-exponential distribution |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Gumbel_distribution`](https://en.wikipedia.org/wiki/Gumbel_distribution) | related | (provisional) | enwiki sitelink of Wikidata Q1096862 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the limit law is a Gumbel-type double-exponential distribution |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (provisional) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from Special:EntityData rev 2552845175 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a theorem about integer partitions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (provisional) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a theorem about integer partitions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
