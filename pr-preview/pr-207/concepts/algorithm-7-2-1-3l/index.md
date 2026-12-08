# Algorithm 7.2.1.3L (Lexicographic combinations)

> Visits all t-combinations c_t...c_1 of {0,...,n-1} in lexicographic order, using sentinels c_{t+1}, c_{t+2}; finds the rightmost index that can increase and resets the indices below it (pf3a p.4, steps L1-L5). Its inner loop runs fewer than once per visit when t <= s but can be slow when s is small 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-3l/

Concept `algorithm-7-2-1-3l`, type algorithm.

# Algorithm 7.2.1.3L (Lexicographic combinations)

Visits all t-combinations c_t...c_1 of {0,...,n-1} in lexicographic order, using sentinels c_{t+1}, c_{t+2}; finds the rightmost index that can increase and resets the indices below it (pf3a p.4, steps L1-L5). Its inner loop runs fewer than once per visit when t <= s but can be slow when s is small (p.5).

- **Record**: `algorithm-7-2-1-3l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-3l.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.3:alg-L` (no unit record yet) |
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3a/7.2.1.3/) |
| defined | `v4a:7.2.1.3:alg-L` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/combination/) | (observed) | pf3a p.4 |
| → implements | [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/binomial-tree/) | (provisional) | pf3a p.6 says L and T can be regarded as traversing level t of T_n; a reading, not the stated mechanism |
| ← has variant | [Algorithm 7.2.1.3T (Lexicographic combinations, tuned)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-3t/) | (observed) | pf3a p.5: 'like Algorithm L, but faster' |
| ← analysed by | [Theorem 7.2.1.3L (rank of a combination in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-1-3l/) | (observed) | pf3a p.6: position of each combination in the algorithm's output |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-14) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 4, line $-7$ | wording | Replaces an instruction to "repeat until" a condition by a statement that the condition will eventually occur. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a generation algorithm for combinations; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q202805`](https://www.wikidata.org/wiki/Q202805) | related | (provisional) | Wikidata item 'combination' (way of selecting things out of a group where order does not matter), enwiki sitelink en:Combination, fetched from Special:EntityData rev 2565253508 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the algorithm generates combinations |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Combination`](https://en.wikipedia.org/wiki/Combination) | related | (provisional) | enwiki sitelink of Wikidata Q202805 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the algorithm generates combinations |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
