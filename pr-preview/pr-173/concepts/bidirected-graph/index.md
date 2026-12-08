# Bidirected graph

> A graph whose edge ends each carry an orientation; 7.2.2.4 defines Hamiltonian cycles for them and studies their reachability.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/bidirected-graph/

Concept `bidirected-graph`, type mathematical-object.

# Bidirected graph

A graph whose edge ends each carry an orientation; 7.2.2.4 defines Hamiltonian cycles for them and studies their reachability.

- **Record**: `bidirected-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bidirected-graph.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/works/pf8a/7.2.2.4/) |
| occurs | `pf8a:7.2.2.4:ex-275` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-281` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Directed graph (digraph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/directed-graph/) | (provisional) | pf8a:7.2.2.4 p.30 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/sources/#src-fasc8a-ps-gz)) our reading: digraphs are the special case used by SSDIHAM |
| ← approached by | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/concepts/algorithm-7-2-2-4b/) | (observed) | pf8a:7.2.2.4 p.30 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/sources/#src-fasc8a-ps-gz)) subsection 'Directed and bidirected graphs' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/classifications/wikipedia/) | [`en:Bidirected_graph`](https://en.wikipedia.org/wiki/Bidirected_graph) | exact match | (provisional) | title judgement; verify the article exists and matches |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-173/classifications/wikidata/) | [`Q4904180`](https://www.wikidata.org/wiki/Q4904180) | exact match | (provisional) | Wikidata item 'bidirected graph' (graph whose edges are given independent directions at both ends), enwiki sitelink en:Bidirected_graph, fetched from Special:EntityData rev 2251503577 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: item of the record's en:Bidirected_graph facet (exactMatch) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
