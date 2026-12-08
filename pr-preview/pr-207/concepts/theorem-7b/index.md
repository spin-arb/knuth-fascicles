# Theorem 7B (a graph is bipartite iff it has no odd cycle)

> A graph is bipartite exactly when it contains no cycle of odd length (Konig 1916). The constructive half colours vertices greedily from arbitrary seeds, giving each newly reached neighbour the opposite colour; Algorithm 7B turns this proof into a procedure.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7b/

Concept `theorem-7b`, type theorem.

# Theorem 7B (a graph is bipartite iff it has no odd cycle)

A graph is bipartite exactly when it contains no cycle of odd length (Konig 1916). The constructive half colours vertices greedily from arbitrary seeds, giving each newly reached neighbour the opposite colour; Algorithm 7B turns this proof into a procedure.

- **Record**: `theorem-7b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7b.toml))
- **Type**: theorem
- **Aliases**: Theorem B (Section 7), Konig's bipartite criterion

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 17 (draft pagination); observed): G is bipartite if and only if G has no cycle of odd length.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17
- **proof** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 17 (draft pagination); observed): Necessity: subgraphs of k-partite graphs are k-partite and C_n is bipartite only for even n. Sufficiency: repeatedly colour an uncoloured vertex 0 when no coloured vertex has an uncoloured neighbour, otherwise give such a neighbour the colour opposite to its coloured neighbour; exercise 48 shows the result is valid when no odd cycle exists.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.17

### Cost and measurements

- **data** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 17 (draft pagination); observed): Checked: Algorithm 7B as printed succeeds exactly on the graphs without odd cycles among all 33,867 labelled graphs of order at most 6, and every colouring it returns is proper.
  Evidence: [`research/inventory/pf0a-concepts/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0a-concepts/data/checks-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:thm-B` (no unit record yet) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) |
| occurs | `pf0a:7:alg-B` (no unit record yet) |
| occurs | `pf0a:7:ex-48` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Bipartite graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-graph/) | (observed) | pf0a:7 p.17 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| → attributed-to | `person:denes-konig` (no concept record yet) | (observed) | pf0a:7 p.17 cites D. Konig, Math. Annalen 77 (1916) ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← implemented by | [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7b/) | (observed) | pf0a:7 p.22: converts the proof of Theorem B into a procedure ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [pf0a-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf0a-concepts/) | `research/inventory/pf0a-concepts/` | 5 observation, 1 handoff | 3 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (observed) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: Theorem B: a graph is bipartite (2-colourable) if and only if it has no odd cycle; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | related | (observed) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.17: the characterisation is in terms of odd-length cycles; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q174733`](https://www.wikidata.org/wiki/Q174733) | related | (provisional) | Wikidata item 'bipartite graph' (graph whose vertices can be divided into two disjoint and independent sets), enwiki sitelink en:Bipartite_graph, fetched from Special:EntityData rev 2549957289 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the theorem characterises bipartite graphs |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Bipartite_graph`](https://en.wikipedia.org/wiki/Bipartite_graph) | related | (provisional) | enwiki sitelink of Wikidata Q174733 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the theorem characterises bipartite graphs |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
