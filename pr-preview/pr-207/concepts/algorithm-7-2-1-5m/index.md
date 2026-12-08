# Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)

> Visits all partitions of a multiset {n_1*1,...,n_m*m} with a stack of (component, unpartitioned amount, current part) triples and frame pointers, repeatedly subtracting the largest permissible part and backtracking (pf3b pp.39-40, steps M1-M6).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-5m/

Concept `algorithm-7-2-1-5m`, type algorithm.

# Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)

Visits all partitions of a multiset {n_1*1,...,n_m*m} with a stack of (component, unpartitioned amount, current part) triples and frame pointers, repeatedly subtracting the largest permissible part and backtracking (pf3b pp.39-40, steps M1-M6).

- **Record**: `algorithm-7-2-1-5m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-5m.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.5:alg-M` (no unit record yet) |
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.5/) |
| defined | `v4a:7.2.1.5:alg-M` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.5/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/multiset-partition/) | (observed) | pf3b p.39 |
| ← has variant | [Wallis's algorithm for listing factorizations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/wallis-factorization-algorithm/) | (observed) | pf4b:7.2.1.7 p.33: equivalent to Algorithm 7.2.1.5M under lexicographic divisor order ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:182`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-182) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 141, lines 2 and 3 of answer 68 | new-text | Replaces the maximum-level statement with the values of l+1 and b at the maximum and advises ordering multiplicities. | (observed) |
| [`err4f3.textxt:95`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-95) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 75, replacement for {\eq(57)} | table | Replacement for the worked table (57) of Algorithm M values. | (observed) |
| [`err4f3.textxt:96`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-96) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 75, line $-2$ | math | Index ranges of c, u, v are extended from n to mn. | (observed) |
| [`err4f3.textxt:97`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-97) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 76, restatement of step M2 | algorithm | Restates step M2 as an explicit loop with a flag for the case u_k = 0. | (observed) |
| [`err4f3.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-98) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 76, line 25 | cross-ref | Adds a pointer to exercise 68. | (observed) |
| [`err4f3.textxt:106`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-106) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 85, line 1 of exercise 68 | exercise | Exercise 68 now asks how large variables l and b get, rated 21 rather than the stack size. | (observed) |
| [`err4f3.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f3-textxt-107) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/) | p. 85, line 1 of exercise 69 | exercise | Rating of exercise 69 raised. | (observed) |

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
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003628` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorial algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a generation algorithm for multiset partitions; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q864377`](https://www.wikidata.org/wiki/Q864377) | related | (provisional) | Wikidata item 'multiset' (set (in mathematics) with repetitions allowed), enwiki sitelink en:Multiset, fetched from Special:EntityData rev 2556376707 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the algorithm generates the partitions of a multiset |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Multiset`](https://en.wikipedia.org/wiki/Multiset) | related | (provisional) | enwiki sitelink of Wikidata Q864377 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the algorithm generates the partitions of a multiset |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
