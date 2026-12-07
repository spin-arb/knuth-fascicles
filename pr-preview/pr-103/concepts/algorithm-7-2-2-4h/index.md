# Algorithm 7.2.2.4H (All Hamiltonian cycles)

> Exhaustive search that visits every Hamiltonian cycle of a graph, maintaining forced edges with reversible sparse-set structures.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-4h/

Concept `algorithm-7-2-2-4h`, type algorithm.

# Algorithm 7.2.2.4H (All Hamiltonian cycles)

Exhaustive search that visits every Hamiltonian cycle of a graph, maintaining forced edges with reversible sparse-set structures.

- **Record**: `algorithm-7-2-2-4h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4h.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-H` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.14 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) |
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/sparse-set/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) preface pairs H with SSHAM |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtracking/) | (observed) | pf8a:7.2.2.4 p.11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) subsection 'Searching exhaustively' |
| ← has variant | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-4b/) | (provisional) | pf8a:7.2.2.4 p.34 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) step names B1-B16 parallel H1-H16 (our reading of the structure) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: visits every Hamiltonian cycle (pf8a 7.2.2.4) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (provisional) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a graph algorithm |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (provisional) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: exhaustive combinatorial search with reversible sparse sets |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: a backtrack algorithm |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikidata/) | [`Q9197353`](https://www.wikidata.org/wiki/Q9197353) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Hamiltonian cycle' is about Q9197353 ('Hamiltonian cycle') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the object enumerated |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikipedia/) | `en:Hamiltonian cycle` | related | (provisional) | article title confirmed as the enwiki sitelink of Q9197353 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q9197353 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
