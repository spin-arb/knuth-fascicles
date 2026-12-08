# Graph (simple undirected graph)

> A finite set of vertices with a set of edges, each an unordered pair of distinct vertices. Section 7 fixes the book's graph vocabulary: adjacency, subgraphs (spanning, induced), isomorphism and automorphisms, order and size, the families K_n, P_n, C_n, degree and regularity, planarity, Hamiltonian p

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/

Concept `graph`, type mathematical-object.

# Graph (simple undirected graph)

A finite set of vertices with a set of edges, each an unordered pair of distinct vertices. Section 7 fixes the book's graph vocabulary: adjacency, subgraphs (spanning, induced), isomorphism and automorphisms, order and size, the families K_n, P_n, C_n, degree and regularity, planarity, Hamiltonian paths, girth, distance, diameter, connectivity and components, free and Steiner trees, and multigraphs.

- **Record**: `graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graph.toml))
- **Type**: mathematical-object
- **Aliases**: undirected graph, G = (V, E), order and size of a graph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 13 (draft pagination); observed): G = (V, E) with E a set of 2-element subsets of V; u -- v means {u,v} in E (neighbours, adjacent); no vertex is adjacent to itself. Finite unless stated.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.13
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 13 (draft pagination); observed): Subgraph (V' in V, E' in E); spanning if V' = V; induced if E' holds every edge of G inside V', written G|V'; G\\v and G\\e delete a vertex or an edge.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.13
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 13 (draft pagination); observed): Order n = |V|, size e = |E|. K_n has all n(n-1)/2 edges, P_n the n-1 edges v -- v+1, C_n the n edges v -- (v mod n)+1 (a graph only for n = 0 or n \>= 3).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.13
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 13 (draft pagination); observed): Isomorphism: a bijection of vertex sets preserving adjacency both ways; an automorphism is an isomorphism of G with itself. Symmetry can speed an algorithm by up to the number of automorphisms.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.13-15
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 14 (draft pagination); observed): Degree of a vertex = number of neighbours; regular if all degrees agree (degree 3: cubic or trivalent); planar if it can be drawn without crossings (K5 cannot, exercise 46).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.14
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 15 (draft pagination); observed): Hamiltonian path/cycle = spanning path/cycle; a graph is Hamiltonian if it has a Hamiltonian cycle. Girth = length of a shortest cycle (infinite if acyclic). The Petersen graph is the smallest 3-regular graph neither planar nor Hamiltonian.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.15
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 16 (draft pagination); observed): Distance d(u,v) = length of a shortest path (infinite if none), symmetric and satisfying the triangle inequality (18); diameter = max distance; connected iff the diameter is finite; connected components partition the vertices.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.16
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 16 (draft pagination); observed): Generalised distance d(v1,...,vk) = fewest edges of a connected subgraph containing all vi; an optimal subgraph is a free tree, called a Steiner tree (Steiner 1835; earlier solved by Heinen 1834, extended by Gauss 1836).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.16-17
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 19 (draft pagination); observed): Multigraph: edges form a multiset of pairs, loops {v,v} allowed; a loop adds 2 to its vertex's degree.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.19

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 15 (draft pagination); observed): A graph of minimum degree k and girth 5 has at least k^2 + 1 vertices, with equality only for k = 2 (C5), 3 (Petersen), 7, or possibly 57 (exercises 63, 65).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.15; exercises 63, 65 (not checked here)

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 14 (draft pagination); observed): Fig. 2: P5, C5, K5, the 3-cube, the Petersen graph and Chvatal's graph have 5, 5, 5, 8, 10, 12 vertices and 4, 5, 10, 12, 15, 24 edges; girths are infinite, 5, 3, 4, 5, 4; the 3-cube has 48 automorphisms and the Petersen graph 120.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.14-15; all values except Chvatal's graph recomputed in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)
- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 20 (draft pagination); observed): There are more than 2^(n(n-1)/2)/n! graphs of order n for n \> 1, and almost all need Omega(n^2) bits; real graphs are usually sparse, which favours linked over matrix representations.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.20 (read, not recomputed)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:fig-2` (no unit record yet) |
| occurs | pf12a [§7.4 Graph algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf12a/7.4/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-graph/) | (observed) | pf0a:7 pp.13, 17: bipartite graphs are the 2-colorable graphs ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → specialises | [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hypergraph/) | (observed) | pf0a:7 p.32: a 2-uniform hypergraph is an ordinary graph ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← specialised by | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bipartite-graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/directed-graph/) | (observed) | pf0a:7 p.19: every graph is a digraph with paired arcs ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Graph algebra: complements, line graphs, sums, joins and products](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-algebra/) | (observed) | pf0a:7 pp.26-28 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.29 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Hypergraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hypergraph/) | (observed) | pf0a:7 p.32 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← exemplified by | [SGB five-letter words and the graphs words(n,l,t,s)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/sgb-word-graph/) | (observed) | pf0a:7 pp.11-16 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Stanford GraphBase (SGB) representation and generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stanford-graphbase/) | (observed) | pf0a:7 pp.20-25 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/trace-monoid/) | (observed) | pf6a p.84 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:305`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-305) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 363, updated terminology for lines 5--9 of x2.3.4.1 | new-text | The definitions at the start of Section 2.3.4.1 are rewritten with current terminology: a walk of length n (consecutive vertices adjacent), a path (distinct vertices), a cycle (distinct but closing, length at least 3), simple path, and a connected graph. | (observed) |
| [`all1-prepre.ps.gz:306`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-306) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 368, lines -21, -7, -2 | wording | On three lines path becomes walk, following the new definitions. | (observed) |
| [`all1-prepre.ps.gz:307`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-307) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 369, lines 9, -14, -12 | wording | On three more lines path becomes walk, following the new definitions. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C12`](https://zbmath.org/classification/?q=cc%3A05C12) Distance in graphs | related | (observed) | code and label 'Distance in graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.16: distance, triangle inequality and diameter defined for graphs; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | related | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.16: connected graphs and connected components defined through finite distance; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.13, p.20: the graph vocabulary fixed for a book of combinatorial algorithms, with computer representations discussed from p.20; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q141488`](https://www.wikidata.org/wiki/Q141488) | close match | (provisional) | Wikidata item 'graph' (mathematical structure made of vertices connected in pairs by edges), enwiki sitelink en:Graph_(discrete_mathematics), fetched from Special:EntityData rev 2577803182 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record fixes simple undirected graphs; the item covers graphs generally |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Graph_(discrete_mathematics)`](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)) | close match | (provisional) | enwiki sitelink of Wikidata Q141488 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record fixes simple undirected graphs; the item covers graphs generally |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
