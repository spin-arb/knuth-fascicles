# Depth-first search

> Traverse a digraph by always continuing from the most recently discovered vertex that still has unexamined arcs, moving only along arcs and retreating along the arc by which a vertex was entered. The arcs that lead to newly discovered vertices form an oriented spanning forest, which Knuth calls the 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/depth-first-search/

Concept `depth-first-search`, type technique.

# Depth-first search

Traverse a digraph by always continuing from the most recently discovered vertex that still has unexamined arcs, moving only along arcs and retreating along the arc by which a vertex was entered. The arcs that lead to newly discovered vertices form an oriented spanning forest, which Knuth calls the depth-first jungle, and vertices are discovered in its preorder; recording preorder and postorder ranks (PRE, POST) classifies every other arc as a back arc, forward arc, cross arc or loop (Theorem 7.4.1.2D). The jungle depends on the order of vertices and arcs, not on the graph alone, yet that choice hardly affects the efficiency of algorithms built on it (strong components, weak components, bicomponents). Each vertex goes unseen, then active, then explored.

- **Record**: `depth-first-search` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/depth-first-search.toml))
- **Type**: technique
- **Aliases**: DFS, depth-first traversal, depth-first jungle (the forest it builds)

## Where it is treated

| How | Section |
|---|---|
| defined | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf12a/7.4.1.2/) |
| occurs | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf0a/7/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5b/7.2.2/) |
| occurs | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f0/7/) |
| occurs | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/7.2.2/) |
| occurs | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Digraph search (visiting every vertex and arc)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/graph-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): depth-first search introduced as a better way to do the traversal of Algorithm Q |
| → attributed-to | `person:nils-nilsson` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): the term introduced by Nilsson (1969), popularised in his 1971 book |
| → attributed-to | `person:charles-pierre-tremaux` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): the connected undirected case devised by Trémaux in the 19th century (via Lucas 1882); first proved valid by König (1936) |
| → attributed-to | `person:john-hopcroft` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): its usefulness for graph algorithms discovered by Hopcroft and Tarjan |
| → attributed-to | `person:robert-e-tarjan` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): its usefulness for graph algorithms discovered by Hopcroft and Tarjan |
| ← implemented by | [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)) |
| ← implemented by | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)): strong components found during a depth-first search by modest changes to Algorithm D |
| ← has variant | [Algorithm 7B (Bipartiteness testing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7b/) | (observed) | pf0a:7 p.23 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/lemma-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)) |
| ← required by | [Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.6 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q816319`](https://www.wikidata.org/wiki/Q816319) | exact match | (observed) | Wikidata Q816319 rev 2576314042 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'depth-first search', description 'algorithm for traversing or searching tree or graph data structures' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Depth-first_search`](https://en.wikipedia.org/wiki/Depth-first_search) | exact match | (observed) | enwiki sitelink of Wikidata Q816319 (rev 2576314042), title resolved by the Wikipedia API on 2026-12-04 |
| [NIST DADS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/nist-dads/) | `depthfirst` | exact match | (observed) | https://xlinux.nist.gov/dads/HTML/depthfirst.html read 2026-12-04 (Definition): a search that considers a vertex's outgoing edges before its siblings |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/mathworld/) | `Depth-FirstTraversal` | close match | (observed) | https://mathworld.wolfram.com/Depth-FirstTraversal.html read 2026-12-04 (page description): MathWorld describes depth-first traversal of a tree and cites Tarjan (1972) and Hopcroft and Tarjan (1973) for graphs |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.4: a digraph traversal method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.4, p.16: presented for its usefulness in graph algorithms (Hopcroft and Tarjan); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
