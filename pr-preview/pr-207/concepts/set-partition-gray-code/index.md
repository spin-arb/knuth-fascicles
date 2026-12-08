# Gray codes for set partitions

> Listings of restricted growth strings that change one digit per step: Gideon Ehrlich's (1973) scheme appends digits alternately upward and downward, and Frank Ruskey's (1993) recursions do the same for partitions with exactly m blocks; in both, a changed digit moves by 1 or jumps between its extreme

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/set-partition-gray-code/

Concept `set-partition-gray-code`, type mathematical-object.

# Gray codes for set partitions

Listings of restricted growth strings that change one digit per step: Gideon Ehrlich's (1973) scheme appends digits alternately upward and downward, and Frank Ruskey's (1993) recursions do the same for partitions with exactly m blocks; in both, a changed digit moves by 1 or jumps between its extreme values (pf3b pp.27-28).

- **Record**: `set-partition-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/set-partition-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: Ehrlich's set-partition Gray code, Ruskey's Gray code for m-block partitions

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.5/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/restricted-growth-string/) | (observed) | pf3b p.27 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:83`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-83) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 63, an explanatory sentence to follow \eq(9) | new-text | Adds a sentence explaining how the sequence starts and which two forms alternate as j decreases. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Partitions of sets' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, relatedMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q381060`](https://www.wikidata.org/wiki/Q381060) | related | (observed) | Wikidata item 'partition of a set' (mathematical ways to group elements of a set), enwiki sitelink en:Partition_of_a_set, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: listings of restricted growth strings (set partitions); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Partition_of_a_set`](https://en.wikipedia.org/wiki/Partition_of_a_set) | related | (observed) | enwiki sitelink of Wikidata Q381060 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: listings of restricted growth strings (set partitions); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
