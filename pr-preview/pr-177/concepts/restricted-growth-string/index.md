# Restricted growth string

> A string a_1...a_n with a_1 = 0 and a_{j+1} <= 1 + max(a_1..a_j), which encodes a set partition by giving each element the number of its block in order of first appearance (pf3b p.26, condition (4)); Algorithm 7.2.1.5H generates them and the set-partition Gray codes change one digit at a time (p.27)

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/restricted-growth-string/

Concept `restricted-growth-string`, type notation.

# Restricted growth string

A string a_1...a_n with a_1 = 0 and a_{j+1} <= 1 + max(a_1..a_j), which encodes a set partition by giving each element the number of its block in order of first appearance (pf3b p.26, condition (4)); Algorithm 7.2.1.5H generates them and the set-partition Gray codes change one digit at a time (p.27).

- **Record**: `restricted-growth-string` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/restricted-growth-string.toml))
- **Type**: notation
- **Aliases**: RGS

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4a/7.2.1.5/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/pf4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/pf4b/7.2.1.7/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/set-partition/) | (observed) | pf3b p.26 |
| ← required by | [Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/algorithm-7-2-1-5h/) | (observed) | pf3b p.26 |
| ← required by | [Kreweras lattice of forests (noncrossing partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/kreweras-lattice/) | (observed) | pf4a answer 26(a) p.52 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Gray codes for set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/concepts/set-partition-gray-code/) | (observed) | pf3b p.27 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:32`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/errata/#err4f3-textxt-32) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/works/v4f3/) | p. 37, bottom line | bibliography | Adds a pointer to Zoghbi and Stojmenovic (1998) for padding the array with 1s. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Partitions of sets' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics on words' covers it, relatedMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/wikidata/) | [`Q381060`](https://www.wikidata.org/wiki/Q381060) | related | (observed) | Wikidata item 'partition of a set' (mathematical ways to group elements of a set), enwiki sitelink en:Partition_of_a_set, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: encodes a set partition; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/wikipedia/) | [`en:Partition_of_a_set`](https://en.wikipedia.org/wiki/Partition_of_a_set) | related | (observed) | enwiki sitelink of Wikidata Q381060 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: encodes a set partition; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-177/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003631` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorics on words' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a family of words encoding set partitions; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
