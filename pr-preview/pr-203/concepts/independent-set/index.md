# Independent sets, vertex covers and cliques

> In a graph or hypergraph, a cover meets every edge and an independent set contains no edge; the two are complements of each other (Berge). Section 7 defines minimal versus minimum and maximal versus maximum, the independence number alpha, the chromatic number chi and the clique number omega with ome

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/independent-set/

Concept `independent-set`, type mathematical-object.

# Independent sets, vertex covers and cliques

In a graph or hypergraph, a cover meets every edge and an independent set contains no edge; the two are complements of each other (Berge). Section 7 defines minimal versus minimum and maximal versus maximum, the independence number alpha, the chromatic number chi and the clique number omega with omega(G) = alpha of the complement, and sets up exact covers.

- **Record**: `independent-set` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/independent-set.toml))
- **Type**: mathematical-object
- **Aliases**: stable set, vertex cover, independence number alpha(H), stability number, clique number omega(G), clique cover, minimal vs minimum

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 34 (draft pagination); observed): U covers H if every edge meets U; W is independent (stable) if no edge lies inside W; U covers iff V \\ U is independent (Berge 1957). In the incidence matrix a cover is a set of rows whose sum is nonzero in every column; in a graph an independent set is a set of mutually orthogonal rows.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.34
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 34 (draft pagination); observed): Minimal/maximal mean no single-element change improves (local); minimum/maximum mean globally best. The text adopts this '-al' versus '-um' convention throughout.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.34-35
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 35 (draft pagination); observed): alpha(H) = max size of an independent set (63); chi(H) = min k with H k-colorable (64), the least number of independent sets covering V; omega(G) = max clique size (65), and omega(G) = alpha(complement of G) (66).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.35

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 34 (draft pagination); observed): On the 49-vertex US graph (17): a minimal cover of 38 with a maximal independent set of 11 (61), against a minimum cover of 30 and a maximum independent set of 19 (62).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.34 (read, not recomputed: the adjacency of (17) was not transcribed)

### Limitations

- **limitation** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 35 (draft pagination); observed): Maximum independent set is NP-complete (Section 7.9), but minimum vertex cover is easy in bipartite graphs and in duals of graphs (Section 7.5.1), and maximum matching is a maximum independent set of the line graph (Section 7.5.5).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.35

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hypergraph/) | (observed) | pf0a:7 pp.34-35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → requires | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring/) | (observed) | pf0a:7 p.35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring/) | (observed) | pf0a:7 p.35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mobius-polynomial-of-graph/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C69`](https://zbmath.org/classification/?q=cc%3A05C69) Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.) | broader external class | (observed) | code and label 'Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.34, p.35: covering and independent sets in graphs and hypergraphs, independence number and clique number; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1060343`](https://www.wikidata.org/wiki/Q1060343) | narrower external class | (provisional) | Wikidata item 'independent set' (set of vertices in a graph, no two of which are adjacent), enwiki sitelink en:Independent_set_(graph_theory), fetched from Special:EntityData rev 2413256233 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record covers independent (stable) sets with vertex covers and cliques |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Independent_set_(graph_theory)`](https://en.wikipedia.org/wiki/Independent_set_(graph_theory)) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q1060343 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record covers independent (stable) sets with vertex covers and cliques |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q11515519`](https://www.wikidata.org/wiki/Q11515519) | narrower external class | (provisional) | Wikidata item 'vertex cover' (a set of vertices that includes at least one endpoint of every edge in a graph), enwiki sitelink en:Vertex_cover, fetched from Special:EntityData rev 2551355123 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: one of the three notions the record covers |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Vertex_cover`](https://en.wikipedia.org/wiki/Vertex_cover) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q11515519 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: one of the three notions the record covers |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q761631`](https://www.wikidata.org/wiki/Q761631) | narrower external class | (provisional) | Wikidata item 'clique' (subset of the vertices of a node-link graph that are all adjacent to each other), enwiki sitelink en:Clique_(graph_theory), fetched from Special:EntityData rev 2575559681 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: one of the three notions the record covers (cliques) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Clique_(graph_theory)`](https://en.wikipedia.org/wiki/Clique_(graph_theory)) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q761631 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: one of the three notions the record covers (cliques) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1096734`](https://www.wikidata.org/wiki/Q1096734) | related | (provisional) | Wikidata item 'clique cover problem' (problem of finding a minimal clique cover of a given graph), enwiki sitelink en:Clique_cover, fetched from Special:EntityData rev 2267194832 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record names clique covers; the item is the problem of finding one |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Clique_cover`](https://en.wikipedia.org/wiki/Clique_cover) | related | (provisional) | enwiki sitelink of Wikidata Q1096734 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record names clique covers; the item is the problem of finding one |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
