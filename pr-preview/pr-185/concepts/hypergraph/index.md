# Hypergraph

> A vertex set with edges that are arbitrary subsets. Section 7 shows its many equivalent guises: a family of sets, a 0-1 incidence matrix, a bipartite incidence graph, and (without repeated edges) a Boolean function, and defines uniformity, induced subhypergraphs, complements, colourings, connectivit

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/hypergraph/

Concept `hypergraph`, type mathematical-object.

# Hypergraph

A vertex set with edges that are arbitrary subsets. Section 7 shows its many equivalent guises: a family of sets, a 0-1 incidence matrix, a bipartite incidence graph, and (without repeated edges) a Boolean function, and defines uniformity, induced subhypergraphs, complements, colourings, connectivity, cycles and the dual.

- **Record**: `hypergraph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hypergraph.toml))
- **Type**: mathematical-object
- **Aliases**: set system, family of sets, r-uniform hypergraph, triple system, incidence matrix, dual hypergraph

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/), p. 32 (draft pagination); observed): H = (V, E) with edges arbitrary subsets of V; r-uniform if every edge has r vertices (2-uniform = graph); K_n^(r) has all C(n,r) r-subsets; a 3-uniform hypergraph is a triple system.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz) p.32
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/), p. 32 (draft pagination); observed): Induced subhypergraph H|U keeps the edges inside U; the complement of an r-uniform H takes the other r-subsets; a k-colouring has no monochromatic edge.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz) p.32
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/), p. 32 (draft pagination); observed): Incidence matrix B with b_ve = \[v in e\]; incidence bigraph on V union E; H is connected iff that bigraph is; a cycle of length k in H is a cycle of length 2k in it; the dual H^T transposes B (the dual of an r-regular graph is r-uniform).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz) p.32-33
- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/), p. 33 (draft pagination); observed): Without repeated edges, H is described by the Boolean function h(x) = \[{j : xj = 1} in E\] (59).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz) p.33

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/), p. 32 (draft pagination); observed): Vertices the seven nonzero binary triples, edges \[b\] = {v : v.b = 0 mod 2}: a 3-uniform, 3-regular hypergraph (56) with 28 cycles of length 3; equivalently a Boolean formula (60).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz) pp.32-33; uniformity, regularity, edge (001) and the 28 cycles recomputed in [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf0a/7/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/graph/) | (observed) | pf0a:7 p.32 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz)) |
| → requires | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/bipartite-graph/) | (observed) | pf0a:7 p.33 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz)) |
| ← specialised by | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/graph/) | (observed) | pf0a:7 p.32: a 2-uniform hypergraph is an ordinary graph ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz)) |
| ← approached by | [Independent sets, vertex covers and cliques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/independent-set/) | (observed) | pf0a:7 pp.34-35 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05C65`](https://zbmath.org/classification/?q=cc%3A05C65) Hypergraphs | broader external class | (observed) | code and label 'Hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.32, p.33: hypergraphs defined as vertex sets with arbitrary subsets as edges, with incidence matrices, bipartite incidence graphs and duals; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
