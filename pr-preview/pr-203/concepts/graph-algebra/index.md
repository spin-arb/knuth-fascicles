# Graph algebra: complements, line graphs, sums, joins and products

> Operations that build graphs from graphs, with matching operations on adjacency matrices: complement, line graph, union, direct sum (juxtaposition), join and directed join, and five products on ordered pairs (Cartesian, direct, strong, odd, lexicographic) that extend to k factors by a simple rule on

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-algebra/

Concept `graph-algebra`, type technique.

# Graph algebra: complements, line graphs, sums, joins and products

Operations that build graphs from graphs, with matching operations on adjacency matrices: complement, line graph, union, direct sum (juxtaposition), join and directed join, and five products on ordered pairs (Cartesian, direct, strong, odd, lexicographic) that extend to k factors by a simple rule on how many coordinates are adjacent or equal.

- **Record**: `graph-algebra` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graph-algebra.toml))
- **Type**: technique
- **Aliases**: complement of a graph, line graph L(G), direct sum, join of graphs, Cartesian product, direct product, strong product, odd product, lexicographic product, k-cube, grid, cylinder, torus graphs

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 26 (draft pagination); observed): Complement: u -- v in the complement iff u != v and u, v are not adjacent; adjacency matrices satisfy A + A' = J - I.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.26
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 26 (draft pagination); observed): Line graph L(G): vertices are the edges of G, adjacent when they share a vertex; L(K_n) is regular of degree 2n-4 for n \>= 2.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.26; the degree recomputed for n = 3..7 in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 26 (draft pagination); observed): Union of graphs on vertex sets U, V; for disjoint vertex sets this is the direct sum G + H (block-diagonal adjacency matrix); join adds all edges between U and V; directed join adds only arcs from U to V. These are associative and related by complementation (42)-(46).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.26-27
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 27 (draft pagination); observed): Products on ordered pairs (u,v): Cartesian (move in exactly one coordinate), direct or categorical (adjacent in both), strong (Cartesian or direct), odd (adjacent in exactly one of G, H), lexicographic or composition (adjacent in G, or equal in G and adjacent in H). P_m x P_n is the grid, P_m x C_n the cylinder, C_m x C_n the torus; the k-cube is the k-fold Cartesian power of K_2.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.27-28

### Results

- **formula** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 26 (draft pagination); observed): K_m + K_n is isomorphic to the complement of K_{m,n} (38), and K_{n1} + ... + K_{nk} to the complement of K_{n1,...,nk} for k \>= 2 (39); with (42) and (44) this gives K_{n1,...,nk} as the join of the edgeless graphs on n1, ..., nk vertices (47); K_n is the join of n copies of K_1 and the transitive tournament the directed join of n copies (48).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.26-27 (read on the page renders)
- **formula** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 28 (draft pagination); observed): For k-tuples with a coordinates adjacent and b equal: Cartesian iff a = 1, b = k-1; direct iff a = k; strong iff a + b = k and a \> 0; odd iff a is odd; lexicographic: adjacent at the first differing coordinate.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.28; the four symmetric rules checked against iterated binary products for k = 3 in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:ex-82` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/) | (observed) | pf0a:7 pp.26-28 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → applied-to | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-graph/) | (observed) | pf0a:7 pp.26-27 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C76`](https://zbmath.org/classification/?q=cc%3A05C76) Graph operations (line graphs, products, etc.) | broader external class | (observed) | code and label 'Graph operations (line graphs, products, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.26, p.27, p.28: complement, line graph, union, direct sum, join and five graph products, each with its adjacency-matrix counterpart; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
