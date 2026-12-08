# Union-find algorithms

> Algorithms that maintain a partition of a set under merging of blocks and answer whether two elements lie in the same block. Planned as Section 7.4.1.1, which in pre-fascicle 12a is barely started (an opening and one exercise): it introduces connectivity as the first application, observing that edge

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/union-find/

Concept `union-find`, type algorithm.

# Union-find algorithms

Algorithms that maintain a partition of a set under merging of blocks and answer whether two elements lie in the same block. Planned as Section 7.4.1.1, which in pre-fascicle 12a is barely started (an opening and one exercise): it introduces connectivity as the first application, observing that edges given one at a time are individual equivalences, so Algorithm 2.3.3E already determines the connected components, and announces several improvements and the history of union-find. Also indexed in 7.2.2.8's Enigma analysis.

- **Record**: `union-find` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/union-find.toml))
- **Type**: algorithm
- **Aliases**: disjoint-set union, union-find structure

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9b/7.2.2.8/) |
| occurs | pf12a [§7.4.1.1 Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf12a/7.4.1.1/) |
| occurs | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0b/7.1.1/) |
| occurs | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f0/7.1.1/) |
| occurs | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/enigma-machine/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.7: an equivalence (union-find) algorithm such as Algorithm 2.3.3E deduces all consequences of the plugboard equivalences in the Enigma toy problem (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.7 margin index hints: union-find algorithm) |
| → applied-to | [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/connected-component/) | (observed) | pf12a:7.4.1.1 p.1 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc12a-ps-gz)): Algorithm 2.3.3E regarded as an algorithm to determine the connected components of a graph given as individual equivalences |
| ← required by | [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-1-1h/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/enigma-machine/) | (provisional) | pf9b p.7 margin index hints: equivalence algorithm; union-find algorithm |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q1259393`](https://www.wikidata.org/wiki/Q1259393) | close match | (observed) | Wikidata Q1259393 rev 2575457396 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'disjoint-set data structure', description 'data structure that keeps track of a set of elements partitioned into a number of disjoint (nonoverlapping) subsets'; the item is the data structure; Knuth's record is the family of algorithms operating on it |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Disjoint-set_data_structure`](https://en.wikipedia.org/wiki/Disjoint-set_data_structure) | close match | (observed) | enwiki sitelink of Wikidata Q1259393 (rev 2575457396), title resolved by the Wikipedia API on 2026-12-04 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.1: Section 7.4.1.1 'Union-find algorithms' opens with connectedness; pf9b p.7 names Algorithm 2.3.3E 'also known as a union-find algorithm' as deducing all consequences of simple equivalences; a disjoint-set data structure, inside Data structures; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
