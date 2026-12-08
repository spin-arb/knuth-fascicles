# Weak component (Knuth's sense)

> Call vertices weakly equivalent when a chain links them in which each step joins two vertices that are either mutually reachable or mutually unreachable. The classes, the weak components, are unions of strong components and are totally ordered by reachability (every vertex of an earlier one reaches 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/weak-component/

Concept `weak-component`, type mathematical-object.

# Weak component (Knuth's sense)

Call vertices weakly equivalent when a chain links them in which each step joins two vertices that are either mutually reachable or mutually unreachable. The classes, the weak components, are unions of strong components and are totally ordered by reachability (every vertex of an earlier one reaches every vertex of a later one): the finest vertex partition with that property, just as strong components are the finest partially ordered by it. A digraph is weakly connected when it has one weak component; by Lemma 7.4.1.2W, exactly when no split into L and R has all of R reachable from all of L and nothing of L reachable from R. On the dag of strong components, adjacent weak components are joined by arcs from every sink of one to every source of the next. Warning: many authors (MathWorld among them) use 'weakly connected component' for the components of the underlying undirected graph; Knuth calls those undirected components.

- **Record**: `weak-component` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/weak-component.toml))
- **Type**: mathematical-object
- **Aliases**: weak equivalence class, weakly connected (digraph with one weak component)

## Where it is treated

| How | Section |
|---|---|
| defined | pf12a [§7.4.1.2 Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/works/pf12a/7.4.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/strong-component/) | (observed) | pf12a:7.4.1.2 p.11 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz)): weak equivalence is built from strong equivalence and mutual unreachability |
| ← solved by | [Algorithm 7.4.1.2W (Weak components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/algorithm-7-4-1-2w/) | (observed) | pf12a:7.4.1.2 p.14 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz)) |
| ← required by | [Lemma 7.4.1.2W (weak connectivity by cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/concepts/lemma-7-4-1-2w/) | (observed) | pf12a:7.4.1.2 p.12 ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikidata/) | [`Q110612946`](https://www.wikidata.org/wiki/Q110612946) | exact match | (observed) | Wikidata Q110612946 rev 1567649210 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'Weak component', description 'partition of vertices of a directed graph' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/wikipedia/) | [`en:Weak_component`](https://en.wikipedia.org/wiki/Weak_component) | exact match | (observed) | enwiki sitelink of Wikidata Q110612946 (rev 1567649210), title resolved by the Wikipedia API on 2026-12-04; article lead (rev 1354582825, 2026-05-17) read 2026-12-04: partition of a digraph's vertices into subsets totally ordered by reachability, the finest such |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/mathworld/) | `WeaklyConnectedComponent` | related | (observed) | https://mathworld.wolfram.com/WeaklyConnectedComponent.html read 2026-12-04 (page description): MathWorld's weakly connected component uses undirected paths, which Knuth explicitly distinguishes as 'undirected components' (pf12a p.11); not the same notion |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.11: Knuth's weak equivalence classes, a connectivity notion; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | broader external class | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf12a ([fasc12a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-147/sources/#src-fasc12a-ps-gz), sha256 95e0d43e…) p.11: defined for digraphs, through reachability; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
