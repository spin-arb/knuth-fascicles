# Algorithm 7.4.1.2D (Depth-first search)

> Given a Stanford GraphBase digraph, builds the depth-first spanning forest (PARENT, with the sentinel SENT marking roots) and assigns preorder and postorder ranks PRE and POST, moving only along arcs: step D7 descends to a newly discovered vertex, D4 and D8 retreat to the parent and resume its saved

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/algorithm-7-4-1-2d/

Concept `algorithm-7-4-1-2d`, type algorithm.

# Algorithm 7.4.1.2D (Depth-first search)

Given a Stanford GraphBase digraph, builds the depth-first spanning forest (PARENT, with the sentinel SENT marking roots) and assigns preorder and postorder ranks PRE and POST, moving only along arcs: step D7 descends to a newly discovered vertex, D4 and D8 retreat to the parent and resume its saved arc pointer ARC, and D6 skips arcs to vertices already seen. Roots are tried in decreasing vertex order. Every vertex and arc is examined once. It is the skeleton that Algorithm 7.4.1.2T extends to strong components.

- **Record**: `algorithm-7-4-1-2d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-4-1-2d.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf12a:7.4.1.2:alg-D` (no unit record yet) |
| defines (unit record) | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc12a-ps-gz)) |
| → solves | [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/graph-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc12a-ps-gz)): traverses g and constructs an oriented spanning forest |
| ← analysed by | [Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/concepts/theorem-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/wikidata/) | [`Q816319`](https://www.wikidata.org/wiki/Q816319) | close match | (observed) | item Q816319 labelled 'depth-first search' (rev 2576314042, enwiki 'Depth-first search'; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)) in the saved Wikidata entity answer; basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.4, p.5: Algorithm D is one specific depth-first search (SGB format, PARENT/PRE/POST); the item is DFS in general, so close rather than exact; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.4: an algorithm that traverses a digraph and builds an oriented spanning forest; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
