# Connected component (of a graph)

> Vertex w is reachable from v when w = v or some path runs from v to w; reachability is an equivalence relation and its classes are the connected components. A graph is connected when it is nonempty and has a single component (the empty graph is deliberately not connected, as 1 is not prime). Equival

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/connected-component/

Concept `connected-component`, type mathematical-object.

# Connected component (of a graph)

Vertex w is reachable from v when w = v or some path runs from v to w; reachability is an equivalence relation and its classes are the connected components. A graph is connected when it is nonempty and has a single component (the empty graph is deliberately not connected, as 1 is not prime). Equivalently, every split of the vertices into two nonempty parts is crossed by an edge. When edges arrive one at a time as individual equivalences, Algorithm 2.3.3E already computes the components, which is the starting point of the union-find algorithms of 7.4.1.1.

- **Record**: `connected-component` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/connected-component.toml))
- **Type**: mathematical-object
- **Aliases**: component, connected components

## Where it is treated

| How | Section |
|---|---|
| defined | pf12a [§7.4.1.1 Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf12a/7.4.1.1/) |
| occurs | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Corollary 7.4.1.2S (strong components as forest pieces)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/corollary-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz)): the parenthetical restatement in terms of connected components |
| ← generalised by | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/strong-component/) | (provisional) | pf12a:7.4.1.2 p.3 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz)) treats an undirected graph as a digraph with each edge as two opposite arcs, so mutual reachability there is reachability; the relation is our reading; second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader), pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3, p.6: kept provisional: the pages state that an undirected graph is a digraph with two opposite arcs per edge (p.3) and define strong components (p.6), from which the identity follows, but no page says strong components generalise connected components |
| ← approached by | [Union-find algorithms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/concepts/union-find/) | (observed) | pf12a:7.4.1.1 p.1 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz)): Algorithm 2.3.3E regarded as an algorithm to determine the connected components of a graph given as individual equivalences |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#all4a-pre-ps-gz-117) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4a/) | p. 198, line 9 of exercise 176 | exercise | Exercise 176 explains that two pixels joined in G' lie in the same component. | (observed) |
| [`err4b.textxt:175`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4b-textxt-175) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4b/) | p. 506, replacement for four paragraphs in answer 325 | answer | Replaces four paragraphs of answer 325 with vertex-degree statistics of the strong and full Somaps, their isolated and pendant vertices, components, bicomponents and diameter. | (observed) |
| [`err4f7.textxt:315`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/errata/#err4f7-textxt-315) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/works/v4f7/) | p. 259, prepend a new sentence to answer 475 | answer | Prepends to answer 475 the advice to treat each connected component of variables and constraints separately. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikidata/) | [`Q2997928`](https://www.wikidata.org/wiki/Q2997928) | exact match | (observed) | Wikidata Q2997928 rev 2538172054 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'connected component of a graph', description 'maximal subgraph of a given node-link graph within which every two vertices may be connected by a path' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/wikipedia/) | [`en:Component_(graph_theory)`](https://en.wikipedia.org/wiki/Component_(graph_theory)) | exact match | (observed) | enwiki sitelink of Wikidata Q2997928 (rev 2538172054), title resolved by the Wikipedia API on 2026-12-04 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-174/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.1: defined as the classes of reachability in 7.4.1.1; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
