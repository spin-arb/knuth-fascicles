# Algorithm 7.2.1.4H (Partitions into m parts)

> Visits all partitions of n into exactly m parts in colex order, as in C. F. Hindenburg's 1779 dissertation; usually only a_1 and a_2 change (pf3b p.2, steps H1-H6). It lists partitions in lexicographic order of their conjugates (p.4); Theorem 7.2.1.4H bounds its cost.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/algorithm-7-2-1-4h/

Concept `algorithm-7-2-1-4h`, type algorithm.

# Algorithm 7.2.1.4H (Partitions into m parts)

Visits all partitions of n into exactly m parts in colex order, as in C. F. Hindenburg's 1779 dissertation; usually only a_1 and a_2 change (pf3b p.2, steps H1-H6). It lists partitions in lexicographic order of their conjugates (p.4); Theorem 7.2.1.4H bounds its cost.

- **Record**: `algorithm-7-2-1-4h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-4h.toml))
- **Type**: algorithm
- **Aliases**: Hindenburg's method

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.4:alg-H` (no unit record yet) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/) |
| defined | `v4a:7.2.1.4:alg-H` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/partition-into-m-parts/) | (observed) | pf3b p.2 |
| → requires | [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/conjugate-partition/) | (observed) | pf3b p.4: its behaviour is explained by conjugation |
| ← analysed by | [Theorem 7.2.1.4H (cost bound for Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-1-4h/) | (observed) | pf3b p.14 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/exercises/#ex-2-about) | extends | design | (observed) |
| pf3b [§7.2.1.4 exercise 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/exercises/#ex-7-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 50](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/exercises/#ex-50-about) | concerns | prove, derive | (observed) |
| pf3b [§7.2.1.4 exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/exercises/#ex-51-about) | concerns | analyse, open problem | (observed) |
| pf3b [§7.2.1.4 exercise 53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf3b/7.2.1.4/exercises/#ex-53-about) | concerns | compute | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f3-textxt-36) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f3/) | p. 38, line 3 of Algorithm H | algorithm | Adds the remark that a sentinel value is stored just past the last part. | (observed) |
| [`err4f3.textxt:37`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f3-textxt-37) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f3/) | p. 38, better way to state step H4 | algorithm | Step H4 is restated as a while loop with an explanatory parenthetical about what s and j hold afterwards. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, broadMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (observed) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: visits all partitions of n into exactly m parts; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (observed) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: visits all partitions of n into exactly m parts; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a generation algorithm for partitions; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
