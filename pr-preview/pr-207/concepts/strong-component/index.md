# Strong component

> Vertices u and v of a digraph are in the same strong component when each is reachable from the other; a digraph with one strong component is strongly connected. Loops and forward arcs do not affect them. Shrinking oriented cycles to points until none remain leaves the strong components as the vertic

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/strong-component/

Concept `strong-component`, type mathematical-object.

# Strong component

Vertices u and v of a digraph are in the same strong component when each is reachable from the other; a digraph with one strong component is strongly connected. Loops and forward arcs do not affect them. Shrinking oriented cycles to points until none remain leaves the strong components as the vertices of an acyclic digraph, which always has a sink component with no arcs leaving it; removing a sink component and recursing gives the components, and Tarjan's method (Algorithm 7.4.1.2T) recognizes sink components on the fly during depth-first search. Strong components are partially ordered by reachability; weak components are the coarser, totally ordered counterpart. Term 'strongly connected' from Harary (1955), after Robbins (1939) and Luce (1952).

- **Record**: `strong-component` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/strong-component.toml))
- **Type**: mathematical-object
- **Aliases**: strongly connected component, SCC, strong equivalence class

## Where it is treated

| How | Section |
|---|---|
| defined | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf12a/7.4.1.2/) |
| occurs | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0b/7.1.1/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| occurs | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |
| occurs | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7.1.1/) |
| occurs | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.1.1/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |
| occurs | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.2/) |
| occurs | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Connected component (of a graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/connected-component/) | (provisional) | pf12a:7.4.1.2 p.3 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)) treats an undirected graph as a digraph with each edge as two opposite arcs, so mutual reachability there is reachability; the relation is our reading; second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader), pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.3, p.6: kept provisional: the pages state that an undirected graph is a digraph with two opposite arcs per edge (p.3) and define strong components (p.6), from which the identity follows, but no page says strong components generalise connected components |
| → attributed-to | `person:frank-harary` (no concept record yet) | (observed) | pf12a:7.4.1.2 p.16 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)): the term 'strongly connected' introduced by Harary (1955) |
| ← implemented by | [Algorithm 7.2.2.2X (Lookahead for Algorithm L)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-2x/) | (observed) | pf6a p.41-42 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← solved by | [Algorithm 7.4.1.2T (Strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-4-1-2t/) | (observed) | pf12a:7.4.1.2 p.10 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)) |
| ← solved by | [Algorithm 7.4.1.2W (Weak components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-4-1-2w/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)): identifies the weak components while still finding the strong ones |
| ← required by | [Corollary 7.4.1.2S (strong components as forest pieces)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/corollary-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.9 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)) |
| ← required by | [Implication digraph of 2SAT clauses](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/implication-digraph/) | (observed) | pf6a p.52 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Lemma 7.4.1.2S (structure of the unsettled vertices)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-4-1-2s/) | (observed) | pf12a:7.4.1.2 p.8 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)) |
| ← required by | [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-1-1k/) | (observed) | pf0b p.16 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/theorem-7-2-2-3i/) | (observed) | pf7a p.81: strong components by Algorithm 7.4.1.2T ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Weak component (Knuth's sense)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/weak-component/) | (observed) | pf12a:7.4.1.2 p.11 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz)): weak equivalence is built from strong equivalence and mutual unreachability |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:89`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f7-textxt-89) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/) | p. 131, last sentence of exercise 185 | exercise | Restates the conclusion of exercise 185: the strong component containing y_j contains neither x_i nor bottom. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q2003238`](https://www.wikidata.org/wiki/Q2003238) | exact match | (observed) | Wikidata Q2003238 rev 2541428628 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'strongly connected component', description 'subgraph of a directed graph containing paths in both directions between each pair of vertices' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Strongly_connected_component`](https://en.wikipedia.org/wiki/Strongly_connected_component) | exact match | (observed) | enwiki sitelink of Wikidata Q2003238 (rev 2541428628), title resolved by the Wikipedia API on 2026-12-04 |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/mathworld/) | `StronglyConnectedComponent` | exact match | (observed) | https://mathworld.wolfram.com/StronglyConnectedComponent.html read 2026-12-04 (page description): maximal subdigraph with a directed path between every ordered pair of distinct vertices |
| [NIST DADS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/nist-dads/) | `stronglyConnectedCompo` | exact match | (observed) | https://xlinux.nist.gov/dads/HTML/stronglyConnectedCompo.html read 2026-12-04 (Definition): maximal subgraph in which every vertex is reachable from every other |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.6: classes of mutual reachability; 'strongly connected'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | broader external class | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.6: defined for any digraph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
