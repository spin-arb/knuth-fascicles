# Directed graph (digraph)

> A set of vertices with a multiset of ordered pairs (arcs), loops and parallel arcs allowed; simple if the arcs form a set. Section 7 defines in- and out-degree, sources and sinks, the transitive tournament, oriented path and cycle, the complete digraph J_n, walks and directed distance, and the adjac

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/directed-graph/

Concept `directed-graph`, type mathematical-object.

# Directed graph (digraph)

A set of vertices with a multiset of ordered pairs (arcs), loops and parallel arcs allowed; simple if the arcs form a set. Section 7 defines in- and out-degree, sources and sinks, the transitive tournament, oriented path and cycle, the complete digraph J_n, walks and directed distance, and the adjacency matrix whose k-th power counts walks of length k.

- **Record**: `directed-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/directed-graph.toml))
- **Type**: mathematical-object
- **Aliases**: digraph, D = (V, A), multidigraph, walk in a digraph, adjacency matrix

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 18 (draft pagination); observed): D = (V, A): A is a multiset of ordered pairs (u,v), u -\> v; tip = final vertex; out-degree d+(v), in-degree d-(v); in-degree 0 is a source, out-degree 0 a sink; the out-degrees and in-degrees each sum to the number of arcs.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.18
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 18 (draft pagination); observed): Directed analogues of K_n, P_n, C_n: the transitive tournament, the oriented path, the oriented cycle; the complete digraph J_n has all n^2 arcs including loops.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.18
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 19 (draft pagination); observed): Walk = sequence of consecutive arcs (tip of one = initial vertex of the next); oriented path if its vertices are distinct, oriented cycle if distinct except the ends; directed distance may be asymmetric but obeys the triangle inequality.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.19
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 18 (draft pagination); observed): A graph is a digraph with each edge replaced by a pair of opposite arcs (its mates); degrees and distances are preserved. Connectivity of a digraph treats arcs as edges.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.18-19
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 19 (draft pagination); observed): Adjacency matrix A = (a_uv), a_uv = number of arcs u -\> v; relabelling vertices gives P A P^T for a permutation matrix P.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.19-20

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 20 (draft pagination); observed): (A^k)_uv is the number of walks of length k from u to v.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.20

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 19 (draft pagination); observed): For the multigraph (26) with A = (2 1 0 / 1 0 2 / 0 2 4): A^2 = (5 2 2 / 2 5 8 / 2 8 20), A^3 = (12 9 12 / 9 18 42 / 12 42 96), and exactly 6 matrices arise under relabelling.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.19-20; recomputed in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 18 (draft pagination); observed): Fig. 3: the berth-alibi digraph of order 17 and size 18 from Murder on the Orient Express, with six connected components.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) pp.18-19 (read, not recomputed)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:fig-3` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph/) | (observed) | pf0a:7 p.19: every graph is a digraph with paired arcs ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← generalised by | [Bidirected graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bidirected-graph/) | (provisional) | pf8a:7.2.2.4 p.30 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)) our reading: digraphs are the special case used by SSDIHAM |
| ← required by | [Stanford GraphBase (SGB) representation and generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stanford-graphbase/) | (observed) | pf0a:7 pp.20-21 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:315`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-315) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 372, lines 19--23 | new-text | The definition of oriented path is replaced by oriented walk (the final vertex of each arc is the initial vertex of the next), with simple walks, oriented cycles and oriented paths defined from it. | (observed) |
| [`all1-prepre.ps.gz:318`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-318) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 374, and subsequent pages too | wording | Note: starting with the 25th printing walk is used formally instead of path, per the new definition on page 372; the list of affected lines runs through pages 374-381, 578, 580 and 584. | (observed) |
| [`all1-prepre.ps.gz:319`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-319) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 374, lines -7 and -6 | wording | On two lines oriented path and simple oriented path become oriented walk and oriented path. | (observed) |
| [`all1-prepre.ps.gz:324`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-324) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 377, line 2 of exercise 14 | wording | Exercise 14 speaks of all oriented walks rather than all paths. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | broader external class | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.18: digraphs defined with arcs, multisets of ordered pairs, in- and out-degrees, sources and sinks, transitive tournaments; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C50`](https://zbmath.org/classification/?q=cc%3A05C50) Graphs and linear algebra (matrices, eigenvalues, etc.) | related | (observed) | code and label 'Graphs and linear algebra (matrices, eigenvalues, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.19, p.20: represented by adjacency matrices whose powers count walks of each length; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1137726`](https://www.wikidata.org/wiki/Q1137726) | exact match | (provisional) | Wikidata item 'directed graph' (graph with oriented edges), enwiki sitelink en:Directed_graph, fetched from Special:EntityData rev 2574067398 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Directed_graph`](https://en.wikipedia.org/wiki/Directed_graph) | exact match | (provisional) | enwiki sitelink of Wikidata Q1137726 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q727035`](https://www.wikidata.org/wiki/Q727035) | related | (provisional) | Wikidata item 'adjacency matrix' (square matrix used to represent a graph or network), enwiki sitelink en:Adjacency_matrix, fetched from Special:EntityData rev 2543250214 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record's alias list names the adjacency matrix |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Adjacency_matrix`](https://en.wikipedia.org/wiki/Adjacency_matrix) | related | (provisional) | enwiki sitelink of Wikidata Q727035 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record's alias list names the adjacency matrix |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
