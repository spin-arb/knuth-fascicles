# Algorithm 7.4.1.2Q (Quick digraph search)

> Marks every vertex and visits every arc of a Stanford GraphBase digraph with a single utility field MARK per vertex: the stack of vertices seen but not yet explored is threaded through the MARK fields themselves, so a nonnull MARK doubles as the seen flag, and roots are tried in decreasing vertex or

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/algorithm-7-4-1-2q/

Concept `algorithm-7-4-1-2q`, type algorithm.

# Algorithm 7.4.1.2Q (Quick digraph search)

Marks every vertex and visits every arc of a Stanford GraphBase digraph with a single utility field MARK per vertex: the stack of vertices seen but not yet explored is threaded through the MARK fields themselves, so a nonnull MARK doubles as the seen flag, and roots are tried in decreasing vertex order with a sentinel SENT. Fewer than 3m+5n memory accesses for m arcs and n vertices (exercise 5). Its weakness is the order: popping a stacked vertex teleports the search, so the visiting order has no clean recursive characterization, which is why depth-first search (Algorithm 7.4.1.2D) supersedes it; Nilsson's early methods resembled it.

- **Record**: `algorithm-7-4-1-2q` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2q.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-Q` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/concepts/graph-search/) | (observed) | pf12a:7.4.1.2 p.3 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/sources/#src-fasc12a-ps-gz)): marks every vertex and visits every arc of g |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/wikidata/) | [`Q907955`](https://www.wikidata.org/wiki/Q907955) | broader external class | (provisional) | Wikidata Q907955 rev 2484891731 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'graph traversal', description 'checking and/or changing each vertex in a graph'; graph traversal is broader; our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-110/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C85 Graph algorithms (graph-theoretic aspects) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
