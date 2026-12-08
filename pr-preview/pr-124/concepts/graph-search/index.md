# Digraph search (visiting every vertex and arc)

> The task of 7.4.1.2: visit every vertex and every arc of a given digraph, an undirected graph being the case in which each edge is a pair of opposite arcs. It resembles forest traversal but must cope with cycles, so a vertex must not be processed twice. Knuth's inputs are digraphs in Stanford GraphB

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/graph-search/

Concept `graph-search`, type problem.

# Digraph search (visiting every vertex and arc)

The task of 7.4.1.2: visit every vertex and every arc of a given digraph, an undirected graph being the case in which each edge is a pair of opposite arcs. It resembles forest traversal but must cope with cycles, so a vertex must not be processed twice. Knuth's inputs are digraphs in Stanford GraphBase format (vertices with ARCS lists; arcs with TIP and NEXT); Algorithm 7.4.1.2Q solves it with a stack in an arbitrary order, depth-first search (Algorithm 7.4.1.2D) in a recursive order that also yields a spanning forest. Nilsson's 'state spaces' in artificial intelligence are the historical setting of the term depth-first search.

- **Record**: `graph-search` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graph-search.toml))
- **Type**: problem
- **Aliases**: graph traversal, digraph traversal

## Where it is treated

| How | Section |
|---|---|
| defined | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← solved by | [Algorithm 7.4.1.2D (Depth-first search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/algorithm-7-4-1-2d/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc12a-ps-gz)): traverses g and constructs an oriented spanning forest |
| ← solved by | [Algorithm 7.4.1.2Q (Quick digraph search)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/algorithm-7-4-1-2q/) | (observed) | pf12a:7.4.1.2 p.3 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc12a-ps-gz)): marks every vertex and visits every arc of g |
| ← approached by | [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/concepts/depth-first-search/) | (observed) | pf12a:7.4.1.2 p.4 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc12a-ps-gz)): depth-first search introduced as a better way to do the traversal of Algorithm Q |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikidata/) | [`Q907955`](https://www.wikidata.org/wiki/Q907955) | close match | (observed) | Wikidata Q907955 rev 2484891731 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'graph traversal', description 'checking and/or changing each vertex in a graph'; checking each vertex; Knuth's task also visits every arc |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/wikipedia/) | [`en:Graph_traversal`](https://en.wikipedia.org/wiki/Graph_traversal) | close match | (observed) | enwiki sitelink of Wikidata Q907955 (rev 2484891731), title resolved by the Wikipedia API on 2026-12-04 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3: the problem of visiting every vertex and arc of a digraph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-124/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3: posed for a digraph stored in SGB format; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
