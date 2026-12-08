# Algorithm 7.4.1.2Q (Quick digraph search)

> Marks every vertex and visits every arc of a Stanford GraphBase digraph with a single utility field MARK per vertex: the stack of vertices seen but not yet explored is threaded through the MARK fields themselves, so a nonnull MARK doubles as the seen flag, and roots are tried in decreasing vertex or

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-4-1-2q/

Concept `algorithm-7-4-1-2q`, type algorithm.

# Algorithm 7.4.1.2Q (Quick digraph search)

Marks every vertex and visits every arc of a Stanford GraphBase digraph with a single utility field MARK per vertex: the stack of vertices seen but not yet explored is threaded through the MARK fields themselves, so a nonnull MARK doubles as the seen flag, and roots are tried in decreasing vertex order with a sentinel SENT. Fewer than 3m+5n memory accesses for m arcs and n vertices (exercise 5). Its weakness is the order: popping a stacked vertex teleports the search, so the visiting order has no clean recursive characterization, which is why depth-first search (Algorithm 7.4.1.2D) supersedes it; Nilsson's early methods resembled it.

- **Record**: `algorithm-7-4-1-2q` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2q.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-Q` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/graph-search/) | (observed) | pf12a:7.4.1.2 p.3 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc12a-ps-gz)): marks every vertex and visits every arc of g |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/wikidata/) | [`Q907955`](https://www.wikidata.org/wiki/Q907955) | broader external class | (observed) | item Q907955 labelled 'graph traversal' (rev 2484891731, enwiki 'Graph traversal'; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)) in the saved Wikidata entity answer; basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3: Algorithm Q marks every vertex and visits every arc of g, one method of graph traversal; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3: a digraph search algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
