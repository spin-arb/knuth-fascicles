# Partitions of n into m parts

> The count of partitions of n with exactly m parts, Knuth's bracket notation introduced on pf3b p.9 with its recurrence and triangle (Table 2); by conjugation it equals the count with largest part m (p.4). Algorithm 7.2.1.4H generates these partitions; Theorem 7.2.1.4E describes the typical number of

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/partition-into-m-parts/

Concept `partition-into-m-parts`, type sequence.

# Partitions of n into m parts

The count of partitions of n with exactly m parts, Knuth's bracket notation introduced on pf3b p.9 with its recurrence and triangle (Table 2); by conjugation it equals the count with largest part m (p.4). Algorithm 7.2.1.4H generates these partitions; Theorem 7.2.1.4E describes the typical number of parts.

- **Record**: `partition-into-m-parts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/partition-into-m-parts.toml))
- **Type**: sequence
- **Aliases**: {n over m} (Knuth's notation for partitions into exactly m parts)

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/partition-function/) | (observed) | pf3b p.9: summing over m gives p(n) |
| ← required by | [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-1-4h/) | (observed) | pf3b p.2 |
| ← counted by | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/integer-partition/) | (observed) | pf3b p.9 |
| ← specialised by | [Optimally balanced partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/optimally-balanced-partition/) | (observed) | pf3b:7.2.1.4 p.17 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc3b-ps-gz)): one distinguished partition into m parts |
| ← required by | [Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/theorem-7-2-1-4e/) | (observed) | pf3b pp.9-10 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-1-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-2-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 30](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-30-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 31](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-31-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 32](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-32-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 33](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-33-about) | concerns | prove, estimate | (observed) |
| pf3b [§7.2.1.4 exercise 34](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-34-about) | concerns | prove, estimate | (observed) |
| pf3b [§7.2.1.4 exercise 38](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-38-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 39](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-39-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 52](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-52-about) | concerns | compute | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/oeis/) | [`A008284`](https://oeis.org/A008284) | close match | (observed) | oeis.org A008284 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); triangle of partitions of n with greatest part k (equal by conjugation, pf3b p.4); the entry cites Section 7.2.1.4 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (observed) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: the count of partitions of n with exactly m parts; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (observed) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: the count of partitions of n with exactly m parts; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a counting function; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
