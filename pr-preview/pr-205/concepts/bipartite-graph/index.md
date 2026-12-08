# Bipartite graph

> A graph whose vertices split into two parts with every edge crossing between them; by Theorem 7B exactly the graphs with no odd cycle, and testable in linear time by Algorithm 7B. Section 7 also defines the complete bipartite and complete k-partite graphs and the star.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/bipartite-graph/

Concept `bipartite-graph`, type mathematical-object.

# Bipartite graph

A graph whose vertices split into two parts with every edge crossing between them; by Theorem 7B exactly the graphs with no odd cycle, and testable in linear time by Algorithm 7B. Section 7 also defines the complete bipartite and complete k-partite graphs and the star.

- **Record**: `bipartite-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bipartite-graph.toml))
- **Type**: mathematical-object
- **Aliases**: bigraph, 2-colorable graph, complete bipartite graph K_{m,n}, complete k-partite graph, star graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/7/), p. 17 (draft pagination); observed): Bipartite (bigraph) = 2-partite: each edge has one endpoint in each part.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz) p.17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/7/), p. 17 (draft pagination); observed): K_{m,n}: vertices 1..m+n with u -- v whenever u \<= m \< v; mn edges. Complete k-partite K_{n1,...,nk}: all edges between different parts. K_{1,n} is the star of order n+1, a free tree.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz) p.17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/7/), p. 33 (draft pagination); observed): A hypergraph is equivalent to a bipartite graph on V union E with v -- e when v is in e (its incidence bigraph).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz) p.33

### Results

- **formula** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/7/), p. 26 (draft pagination); observed): The direct sum K_m + K_n is isomorphic to the complement of K_{m,n} (38); more generally K_{n1} + ... + K_{nk} is the complement of K_{n1,...,nk} for k \>= 2 (39), which fails for k = 1 because K_n does not denote a complete 1-partite graph, a notational inconsistency the text remarks on; K_n = K_{1,1,...,1} is complete n-partite (48).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz) pp.26-27 (read on the page renders)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7/) |
| occurs | `pf0a:7:thm-B` (no unit record yet) |
| occurs | `pf0a:7:alg-B` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph-coloring/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| → specialises | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph-algebra/) | (observed) | pf0a:7 pp.26-27 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph-coloring/) | (observed) | pf0a:7 p.17: bipartite = 2-colorable ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/graph/) | (observed) | pf0a:7 pp.13, 17: bipartite graphs are the 2-colorable graphs ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/hypergraph/) | (observed) | pf0a:7 p.33 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |
| ← proved by | [Theorem 7B (a graph is bipartite iff it has no odd cycle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7b/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (observed) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: a bipartite graph ('bigraph') is defined as a 2-partite, that is 2-colourable, graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (observed) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: characterised by Theorem B as having no cycle of odd length; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
