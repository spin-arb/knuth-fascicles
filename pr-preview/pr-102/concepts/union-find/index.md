# Union-find algorithms

> Algorithms that maintain a partition of a set under merging of blocks and answer whether two elements lie in the same block. Planned as Section 7.4.1.1, which in pre-fascicle 12a is barely started (an opening and one exercise): it introduces connectivity as the first application, observing that edge

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/union-find/

Concept `union-find`, type algorithm.

# Union-find algorithms

Algorithms that maintain a partition of a set under merging of blocks and answer whether two elements lie in the same block. Planned as Section 7.4.1.1, which in pre-fascicle 12a is barely started (an opening and one exercise): it introduces connectivity as the first application, observing that edges given one at a time are individual equivalences, so Algorithm 2.3.3E already determines the connected components, and announces several improvements and the history of union-find. Also indexed in 7.2.2.8's Enigma analysis.

- **Record**: `union-find` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/union-find.toml))
- **Type**: algorithm
- **Aliases**: disjoint-set union, union-find structure

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf9b/7.2.2.8/) |
| occurs | pf12a [§7.4.1.1 Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf12a/7.4.1.1/) |
| uses (unit record) | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/enigma-machine/) | (provisional) | pf9b p.7 margin index hints: union-find algorithm |
| → applied-to | [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/connected-component/) | (observed) | pf12a:7.4.1.1 p.1 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/sources/#src-fasc12a-ps-gz)): Algorithm 2.3.3E regarded as an algorithm to determine the connected components of a graph given as individual equivalences |
| ← required by | [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/algorithm-7-1-1h/) | (observed) | pf0b p.23 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/enigma-machine/) | (provisional) | pf9b p.7 margin index hints: equivalence algorithm; union-find algorithm |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/wikidata/) | [`Q1259393`](https://www.wikidata.org/wiki/Q1259393) | close match | (observed) | Wikidata Q1259393 rev 2575457396 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'disjoint-set data structure', description 'data structure that keeps track of a set of elements partitioned into a number of disjoint (nonoverlapping) subsets'; the item is the data structure; Knuth's record is the family of algorithms operating on it |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/wikipedia/) | [`en:Disjoint-set_data_structure`](https://en.wikipedia.org/wiki/Disjoint-set_data_structure) | close match | (observed) | enwiki sitelink of Wikidata Q1259393 (rev 2575457396), title resolved by the Wikipedia API on 2026-12-04 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 68P05 Data structures |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
