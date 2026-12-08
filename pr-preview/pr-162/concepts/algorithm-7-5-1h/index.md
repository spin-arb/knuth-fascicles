# Algorithm 7.5.1H (Maximum bipartite matching)

> Hopcroft and Karp's method, SICOMP 2 (1973). Start from any maximal matching (H1), then repeat rounds: build breadth-first, from the free girls, a layered dag whose paths from the special top node to the bottom node are exactly the current shortest augmenting paths (H2-H10); then dismantle it depth-

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/algorithm-7-5-1h/

Concept `algorithm-7-5-1h`, type algorithm.

# Algorithm 7.5.1H (Maximum bipartite matching)

Hopcroft and Karp's method, SICOMP 2 (1973). Start from any maximal matching (H1), then repeat rounds: build breadth-first, from the free girls, a layered dag whose paths from the special top node to the bottom node are exactly the current shortest augmenting paths (H2-H10); then dismantle it depth-first, augmenting along vertex-disjoint SAPs and deleting their vertices, which provably loses no other augmenting path of that length (H11-H17; exercise 5). Stop when a round finds none. Input: sparse edge nodes (GTIP, BTIP, GNEXT, BNEXT); output: the GMATE and BMATE tables. On termination the data certify optimality: girls in the final dag plus boys outside it form a maximum independent set. Time O((M+N+E) sqrt(s)) (Corollary 7.5.1K), and in practice close to O(E) because long SAPs are rare (Motwani); empirically better with fewer girls than boys (Stappers). Dinitz's max-flow algorithm, as improved by Even and Itai, is essentially equivalent when a maximum flow is a maximum bipartite matching.

- **Record**: `algorithm-7-5-1h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-5-1h.toml))
- **Type**: algorithm
- **Aliases**: Hopcroft-Karp algorithm, Hopcroft–Karp algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf14a:7.5.1:alg-H` (no unit record yet) |
| defines (unit record) | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/bipartite-matching/) | (observed) | pf14a:7.5.1 p.4 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz)) |
| → implements | [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/augmenting-path/) | (observed) | pf14a:7.5.1 p.2 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz))-5 |
| → attributed-to | `person:john-hopcroft` (no concept record yet) | (observed) | pf14a:7.5.1 p.2 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz)); exercise 6 (p.8) calls it Hopcroft and Karp's Algorithm H |
| → attributed-to | `person:richard-m-karp` (no concept record yet) | (observed) | pf14a:7.5.1 p.2 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz)) |
| ← analysed by | [Corollary 7.5.1K (running time of Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/corollary-7-5-1k/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz)) |
| ← analysed by | [Theorem 7.5.1H (shortest augmenting paths are good augmenters)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/concepts/theorem-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#err4f7-textxt-12) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f7/) | p. ix, near the bottom | algorithm | Changes two data-structure ranges in the Hopcroft-Karp foretaste: one index now starts at 0, and the level stack STACK[l] is replaced by an array BOY[l] indexed from 1 to min(M,N). | (observed) |
| [`err4f7.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#err4f7-textxt-13) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f7/) | p. x, line 3 | algorithm | Adds GLINK to the list of arrays that describe the bipartite graph for Algorithm H. | (observed) |
| [`err4f7.textxt:14`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#err4f7-textxt-14) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f7/) | p. x, in line 13 and step H12 | algorithm | Renames the array STACK to BOY in line 13 of page x and in step H12 of Algorithm H. | (observed) |
| [`err4f7.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/errata/#err4f7-textxt-15) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/works/v4f7/) | p. xi, in steps H15, H16, H17 | algorithm | Renames STACK to BOY at six places in steps H15-H17 of Algorithm H. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q1516988`](https://www.wikidata.org/wiki/Q1516988) | exact match | (observed) | Wikidata Q1516988 rev 2569406193 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'Hopcroft–Karp algorithm', description 'algorithm for maximum cardinality matching in bipartite graphs' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikipedia/) | [`en:Hopcroft–Karp_algorithm`](https://en.wikipedia.org/wiki/Hopcroft–Karp_algorithm) | exact match | (observed) | enwiki sitelink of Wikidata Q1516988 (rev 2569406193), title resolved by the Wikipedia API on 2026-12-04 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/wikidata/) | [`Q730933`](https://www.wikidata.org/wiki/Q730933) | related | (observed) | item Q730933 labelled 'Dinic's algorithm' (rev 2569275136, enwiki 'Dinic's algorithm'; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)) in the saved Wikidata entity answer; basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.7: Dinitz's maximum-flow algorithm by shortest augmenting paths, improved by Even and Itai, is said to be essentially equivalent to Algorithm H in the bipartite-matching special case; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.4: computes a maximum cardinality matching of a bipartite graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.4, p.5: a graph algorithm (breadth-first dag construction, depth-first deconstruction); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-162/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.3, p.5: data-structure-level implementation and running time on graphs; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
