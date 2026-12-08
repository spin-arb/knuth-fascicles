# Maximum bipartite matching

> In a bipartite graph every edge joins the two parts (equivalently, a binary relation between two sets, or a 0-1 matrix); a matching is a set of edges with no common vertex (in the matrix, 1s in distinct rows and columns). The problem is to find a maximum matching, one of largest possible cardinality

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/bipartite-matching/

Concept `bipartite-matching`, type problem.

# Maximum bipartite matching

In a bipartite graph every edge joins the two parts (equivalently, a binary relation between two sets, or a 0-1 matrix); a matching is a set of edges with no common vertex (in the matrix, 1s in distinct rows and columns). The problem is to find a maximum matching, one of largest possible cardinality, as opposed to a maximal one that no edge can extend, which greedy choice finds easily: in Knuth's puzzle of the 60 two-letter US postal codes, greedy pairing gives 16 codes with distinct first and distinct last letters, while 18 is possible. Knuth calls the two parts girls and boys, partners mates, and unmatched vertices free. A maximum matching is certified by an independent set of size M + N - (matching size) (exercise 10).

- **Record**: `bipartite-matching` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bipartite-matching.toml))
- **Type**: problem
- **Aliases**: maximum cardinality bipartite matching, bipartite matching problem, maximum matching

## Where it is treated

| How | Section |
|---|---|
| defined | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf14a/7.5.1/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf6a/7.2.2.2/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2.1/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f6/7.2.2.2/) |
| occurs | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← solved by | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.4 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz)) |
| ← approached by | [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/augmenting-path/) | (observed) | pf14a:7.5.1 p.1 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz)) |
| ← required by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/discrete-dissection/) | (provisional) | pf9b p.19 margin index hints: bipartite matching |
| ← generalised by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.39 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): 2D matching (2DM) is the X2C case with options 'X_j Y_k' |
| ← required by | [Marriage theorem (Hall)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/halls-marriage-theorem/) | (observed) | pf14a:7.5.1 p.6 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/theorem-7-2-2-2b/) | (provisional) | judgement: pigeons and holes as a bipartite graph whose matchings are pigeon placements (pf6a p.58) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#all4a-pre-ps-gz-50) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/) | p. 35, lines 15{17 | cross-ref | A forward reference about vertex covers is expanded: Sections 7.5.1 and 7.5.5 will show that minimum vertex covers are easy in bipartite graphs and in hypergraphs dual to graphs. | (observed) |
| [`err4f5.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f5-textxt-62) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/) | p. 126, in exercise 49 | figure | Exercise 49: the bipartite graph in the illustration should have an edge between u_7 and v_1. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-graph-traversal-matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/concepts-graph-traversal-matching/) | `research/inventory/concepts-graph-traversal-matching/` | 2 observation, 1 oracle, 1 operation, 1 obstruction, 1 conjecture | 2 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q65088751`](https://www.wikidata.org/wiki/Q65088751) | broader external class | (observed) | Wikidata Q65088751 rev 2461590346 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'maximum cardinality matching', description 'a graph theory problem'; the item is maximum cardinality matching in general graphs; Knuth's problem is its bipartite case |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q1065144`](https://www.wikidata.org/wiki/Q1065144) | broader external class | (observed) | Wikidata Q1065144 rev 2548945871 (Special:EntityData, 2026-12-04; [`research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json)): label 'matching', description 'set of edges without common vertices'; matching as an edge set; Knuth's record is the optimisation problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Maximum-cardinality_matching`](https://en.wikipedia.org/wiki/Maximum-cardinality_matching) | broader external class | (observed) | enwiki sitelink of Wikidata Q65088751 (rev 2461590346), title resolved by the Wikipedia API on 2026-12-04 |
| [MathWorld](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/mathworld/) | `Matching` | broader external class | (observed) | https://mathworld.wolfram.com/Matching.html read 2026-12-04 (page description): independent edge set on a graph |
| [NIST DADS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/nist-dads/) | `matching` | broader external class | (observed) | https://xlinux.nist.gov/dads/HTML/matching.html read 2026-12-04 (Definition): a subgraph in which every vertex has degree at most one, or the problem of finding one |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.0: matchings in a bipartite graph, maximum cardinality; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05D15`](https://zbmath.org/classification/?q=cc%3A05D15) Transversal (matching) theory | broader external class | (observed) | code and label 'Transversal (matching) theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.0: the page presents the same problem as a binary relation between two sets or a 0-1 matrix, the transversal-theory view; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68R10`](https://zbmath.org/classification/?q=cc%3A68R10) Graph theory (including graph drawing) in computer science | broader external class | (observed) | code and label 'Graph theory (including graph drawing) in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.0, p.4: treated as an algorithmic problem ('one of the great success stories of combinatorial algorithms'); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
