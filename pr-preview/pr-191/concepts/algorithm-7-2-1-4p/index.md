# Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)

> Visits all partitions of n from 'n' down to '11...1', tracking the last part q that exceeds 1; the common case just splits a trailing 2 into 1+1 (pf3b p.2, steps P1-P6, following J. K. S. McKay, 1970). Its step counts are expressed exactly through p(n) on pp.13-14.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-1-4p/

Concept `algorithm-7-2-1-4p`, type algorithm.

# Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)

Visits all partitions of n from 'n' down to '11...1', tracking the last part q that exceeds 1; the common case just splits a trailing 2 into 1+1 (pf3b p.2, steps P1-P6, following J. K. S. McKay, 1970). Its step counts are expressed exactly through p(n) on pp.13-14.

- **Record**: `algorithm-7-2-1-4p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-4p.toml))
- **Type**: algorithm
- **Aliases**: McKay's partition algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.4:alg-P` (no unit record yet) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/) |
| defined | `v4a:7.2.1.4:alg-P` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/integer-partition/) | (observed) | pf3b p.2 |
| ← has variant | [Boscovich's partition generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/boscovich-partition-algorithm/) | (observed) | pf4b:7.2.1.7 p.21: visits the same partitions in exactly the reverse order ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-5-about) | refers | design, analyse | (provisional) |
| pf3b [§7.2.1.4 exercise 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-7-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 46](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-46-about) | concerns | analyse | (observed) |
| pf3b [§7.2.1.4 exercise 52](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf3b/7.2.1.4/exercises/#ex-52-about) | concerns | compute | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-33) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 38, line 3 | notation | Adds that a_0 is set to zero. | (observed) |
| [`err4f3.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-34) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 38, replacement for step P1 | algorithm | Replacement text for step P1: sets a_m to 1 for m>1, then m to 1 and a_0 to 0. | (observed) |
| [`err4f3.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-35) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 38, replacement for step P4 | algorithm | Replacement for step P4: sets a_q to 1, decrements q, increments m, returns to P3, and notes the resulting tail of ones. | (observed) |
| [`err4f3.textxt:56`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f3-textxt-56) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f3/) | p. 49, two lines before {\eq(52)} | wording | Clarifies where the comparison happens in steps P2 and P6. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, relatedMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (observed) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: visits all partitions of n; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (observed) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: visits all partitions of n; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a generation algorithm for partitions; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
