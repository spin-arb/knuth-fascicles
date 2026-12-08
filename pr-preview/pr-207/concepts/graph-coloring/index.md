# Graph coloring

> Assigning one of k colours to each vertex so that adjacent vertices differ; a graph is k-colorable (k-partite) if possible. The least such k is the chromatic number, equal to the least number of independent sets covering the vertices. Section 7 states the Four Color Theorem and defines edge colourin

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring/

Concept `graph-coloring`, type problem.

# Graph coloring

Assigning one of k colours to each vertex so that adjacent vertices differ; a graph is k-colorable (k-partite) if possible. The least such k is the chromatic number, equal to the least number of independent sets covering the vertices. Section 7 states the Four Color Theorem and defines edge colouring through the line graph.

- **Record**: `graph-coloring` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graph-coloring.toml))
- **Type**: problem
- **Aliases**: k-colorable, k-partite, chromatic number chi(G), Four Color Theorem, k-edge-colorable

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 17 (draft pagination); observed): k-partite or k-colorable: the vertices split into at most k parts with every edge between different parts; equivalently a k-colouring with adjacent vertices coloured differently.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 26 (draft pagination); observed): k-edge-colorable: the line graph L(G) is k-colorable.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.26
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 35 (draft pagination); observed): Chromatic number chi(H) = min{k : H is k-colorable} (64), for graphs and hypergraphs; chi equals the minimum number of independent sets covering the vertices; the chromatic number of the complement of G is the minimum number of cliques in a clique cover of G.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.35
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 32 (draft pagination); observed): For a hypergraph, a k-colouring leaves no edge monochromatic.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.32

### History

- **history** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 17 (draft pagination); observed): Four Color Theorem: every planar graph is 4-colorable (Guthrie 1852; Appel, Haken and Koch 1977, computer-aided); a quadratic-time 4-colouring (Robertson, Sanders, Seymour, Thomas 1996).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-graph/) | (observed) | pf0a:7 p.17: bipartite = 2-colorable ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| → requires | [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/independent-set/) | (observed) | pf0a:7 p.35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← specialised by | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring-clauses/) | (observed) | pf6a p.6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/independent-set/) | (observed) | pf0a:7 p.35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← exemplified by | [McGregor graph (map of Gardner's 1975 April Fool hoax)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mcgregor-graph/) | (observed) | pf6a p.7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/potent-relation-set/) | (observed) | pf7a p.91: 3-colouring via a gadget for x != y ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (observed) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17, p.35: k-colourable (k-partite) graphs defined on p.17; chromatic number defined on p.35 for hypergraphs and graphs; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q504843`](https://www.wikidata.org/wiki/Q504843) | exact match | (provisional) | Wikidata item 'graph coloring' (assignment of colors to elements of a graph subject to certain constraints), enwiki sitelink en:Graph_coloring, fetched from Special:EntityData rev 2547633277 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Graph_coloring`](https://en.wikipedia.org/wiki/Graph_coloring) | exact match | (provisional) | enwiki sitelink of Wikidata Q504843 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q184410`](https://www.wikidata.org/wiki/Q184410) | related | (provisional) | Wikidata item 'four color theorem' (statement in mathematics), enwiki sitelink en:Four_color_theorem, fetched from Special:EntityData rev 2545842140 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: named in the record |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Four_color_theorem`](https://en.wikipedia.org/wiki/Four_color_theorem) | related | (provisional) | enwiki sitelink of Wikidata Q184410 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: named in the record |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1050972`](https://www.wikidata.org/wiki/Q1050972) | related | (provisional) | Wikidata item 'edge coloring' (an assignment of colors to the edges of a graph so that no two edges that share an endpoint have the same color as each other), enwiki sitelink en:Edge_coloring, fetched from Special:EntityData rev 2355281459 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record names edge colorability |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Edge_coloring`](https://en.wikipedia.org/wiki/Edge_coloring) | related | (provisional) | enwiki sitelink of Wikidata Q1050972 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record names edge colorability |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
