# Bipartite graph

> A graph whose vertices split into two parts with every edge crossing between them; by Theorem 7B exactly the graphs with no odd cycle, and testable in linear time by Algorithm 7B. Section 7 also defines the complete bipartite and complete k-partite graphs and the star.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-graph/

Concept `bipartite-graph`, type mathematical-object.

# Bipartite graph

A graph whose vertices split into two parts with every edge crossing between them; by Theorem 7B exactly the graphs with no odd cycle, and testable in linear time by Algorithm 7B. Section 7 also defines the complete bipartite and complete k-partite graphs and the star.

- **Record**: `bipartite-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bipartite-graph.toml))
- **Type**: mathematical-object
- **Aliases**: bigraph, 2-colorable graph, complete bipartite graph K_{m,n}, complete k-partite graph, star graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 17 (draft pagination); observed): Bipartite (bigraph) = 2-partite: each edge has one endpoint in each part.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 17 (draft pagination); observed): K_{m,n}: vertices 1..m+n with u -- v whenever u \<= m \< v; mn edges. Complete k-partite K_{n1,...,nk}: all edges between different parts. K_{1,n} is the star of order n+1, a free tree.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 33 (draft pagination); observed): A hypergraph is equivalent to a bipartite graph on V union E with v -- e when v is in e (its incidence bigraph).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.33

### Results

- **formula** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 26 (draft pagination); observed): The direct sum K_m + K_n is isomorphic to the complement of K_{m,n} (38); more generally K_{n1} + ... + K_{nk} is the complement of K_{n1,...,nk} for k \>= 2 (39), which fails for k = 1 because K_n does not denote a complete 1-partite graph, a notational inconsistency the text remarks on; K_n = K_{1,1,...,1} is complete n-partite (48).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.26-27 (read on the page renders)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:thm-B` (no unit record yet) |
| occurs | `pf0a:7:alg-B` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → specialises | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-algebra/) | (observed) | pf0a:7 pp.26-27 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring/) | (observed) | pf0a:7 p.17: bipartite = 2-colorable ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/) | (observed) | pf0a:7 pp.13, 17: bipartite graphs are the 2-colorable graphs ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hypergraph/) | (observed) | pf0a:7 p.33 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← proved by | [Theorem 7B (a graph is bipartite iff it has no odd cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/theorem-7b/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (observed) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: a bipartite graph ('bigraph') is defined as a 2-partite, that is 2-colourable, graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (observed) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: characterised by Theorem B as having no cycle of odd length; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q174733`](https://www.wikidata.org/wiki/Q174733) | exact match | (provisional) | Wikidata item 'bipartite graph' (graph whose vertices can be divided into two disjoint and independent sets), enwiki sitelink en:Bipartite_graph, fetched from Special:EntityData rev 2549957289 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Bipartite_graph`](https://en.wikipedia.org/wiki/Bipartite_graph) | exact match | (provisional) | enwiki sitelink of Wikidata Q174733 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q913598`](https://www.wikidata.org/wiki/Q913598) | narrower external class | (provisional) | Wikidata item 'complete bipartite graph' (every vertex of first set attached to every vertex of second set), enwiki sitelink en:Complete_bipartite_graph, fetched from Special:EntityData rev 2446565293 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a special case named in the record's scope |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Complete_bipartite_graph`](https://en.wikipedia.org/wiki/Complete_bipartite_graph) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q913598 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a special case named in the record's scope |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1718082`](https://www.wikidata.org/wiki/Q1718082) | related | (provisional) | Wikidata item 'multipartite graph' (graph whose vertices are or can be partitioned into multiple different independent sets), enwiki sitelink en:Multipartite_graph, fetched from Special:EntityData rev 2445771564 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record extends to k-partite graphs, of which the item is the general notion |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Multipartite_graph`](https://en.wikipedia.org/wiki/Multipartite_graph) | related | (provisional) | enwiki sitelink of Wikidata Q1718082 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record extends to k-partite graphs, of which the item is the general notion |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q2589168`](https://www.wikidata.org/wiki/Q2589168) | narrower external class | (provisional) | Wikidata item 'star graph' (node-link graph in which one central node is the only neighbor of all the other nodes), enwiki sitelink en:Star_(graph_theory), fetched from Special:EntityData rev 2457044462 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a special case named in the record's scope |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Star_(graph_theory)`](https://en.wikipedia.org/wiki/Star_(graph_theory)) | narrower external class | (provisional) | enwiki sitelink of Wikidata Q2589168 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a special case named in the record's scope |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
