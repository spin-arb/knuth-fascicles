# Stanford GraphBase (SGB) representation and generators

> Knuth's library of graph data and generators and its linked representation of digraphs: a sequential array of vertex nodes, each pointing to a singly linked list of arc nodes (TIP, NEXT), with standard and utility fields; undirected edges are pairs of mate arcs. The algorithms of Volume 4 are writte

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/stanford-graphbase/

Concept `stanford-graphbase`, type data-structure.

# Stanford GraphBase (SGB) representation and generators

Knuth's library of graph data and generators and its linked representation of digraphs: a sequential array of vertex nodes, each pointing to a singly linked list of arc nodes (TIP, NEXT), with standard and utility fields; undirected edges are pairs of mate arcs. The algorithms of Volume 4 are written against this representation.

- **Record**: `stanford-graphbase` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stanford-graphbase.toml))
- **Type**: data-structure
- **Aliases**: SGB, SGB format, vertex node / arc node, ARCS, NEXT, TIP, utility fields

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 21 (draft pagination); observed): Vertex node: standard fields NAME and ARCS (head of the list of d+(v) outgoing arcs); arc node: TIP (target vertex) and NEXT (next arc from the same vertex); a graph node holds M, N, VERTICES and ID; other fields are utility fields reused by algorithms.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.21-22
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 31 (draft pagination); observed): Network: a graph or digraph whose vertices or arcs carry additional data; dag: a digraph with no oriented cycles.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.31-32
- **assumption** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 22 (draft pagination); observed): Algorithms in the book make no assumption about node sizes; a+k denotes the k-th arc node after a (34).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.22

### How it works

- **method** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 21 (draft pagination); observed): An undirected edge u -- v is stored as two arc nodes u -\> v and v -\> u, called mates; allocating them consecutively at aligned addresses lets MATE be computed from an address instead of stored (33).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.21-22

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/), p. 23 (draft pagination); observed): Generators described: roget, book and bi_book, plane_miles, plane_lisa and bi_lisa, raman, random_graph, subsets, parts, simplex, board (Fig. 5), gunion; networks miles, econ, games and risc (a dag of gates).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz) p.23-32

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7/) |
| occurs | `pf0a:7:alg-B` (no unit record yet) |
| occurs | `pf0a:7:fig-4` (no unit record yet) |
| occurs | `pf0a:7:fig-5` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/directed-graph/) | (observed) | pf0a:7 pp.20-21 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| → applied-to | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/graph/) | (observed) | pf0a:7 pp.20-25 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7b/) | (observed) | pf0a:7 pp.22-23 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |
| ← required by | [SGB five-letter words and the graphs words(n,l,t,s)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/sgb-word-graph/) | (observed) | pf0a:7 pp.9-12 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.21, p.22: the SGB linked representation of digraphs: sequential vertex nodes, linked arc nodes, standard and utility fields, implicit mates; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | related | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.9, p.23: a library of graph data and generators prepared for experiments with combinatorial (graph) algorithms; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
