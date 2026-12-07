# Algorithm 7.4.1.2D (Depth-first search)

> Given a Stanford GraphBase digraph, builds the depth-first spanning forest (PARENT, with the sentinel SENT marking roots) and assigns preorder and postorder ranks PRE and POST, moving only along arcs: step D7 descends to a newly discovered vertex, D4 and D8 retreat to the parent and resume its saved

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/algorithm-7-4-1-2d/

Concept `algorithm-7-4-1-2d`, type algorithm.

# Algorithm 7.4.1.2D (Depth-first search)

Given a Stanford GraphBase digraph, builds the depth-first spanning forest (PARENT, with the sentinel SENT marking roots) and assigns preorder and postorder ranks PRE and POST, moving only along arcs: step D7 descends to a newly discovered vertex, D4 and D8 retreat to the parent and resume its saved arc pointer ARC, and D6 skips arcs to vertices already seen. Roots are tried in decreasing vertex order. Every vertex and arc is examined once. It is the skeleton that Algorithm 7.4.1.2T extends to strong components.

- **Record**: `algorithm-7-4-1-2d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2d.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-D` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc12a-ps-gz)) |
| → solves | [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/graph-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc12a-ps-gz)): traverses g and constructs an oriented spanning forest |
| ← analysed by | [Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/concepts/theorem-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/wikidata/) | [`Q816319`](https://www.wikidata.org/wiki/Q816319) | close match | (provisional) | Wikidata Q816319 rev 2576314042 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'depth-first search', description 'algorithm for traversing or searching tree or graph data structures'; the item is the technique; this is Knuth's formulation of it |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-104/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C85 Graph algorithms (graph-theoretic aspects) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
