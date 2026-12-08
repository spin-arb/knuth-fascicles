# Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)

> Extends exhaustive Hamiltonian-cycle search to digraphs and bidirected graphs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/algorithm-7-2-2-4b/

Concept `algorithm-7-2-2-4b`, type algorithm.

# Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)

Extends exhaustive Hamiltonian-cycle search to digraphs and bidirected graphs.

- **Record**: `algorithm-7-2-2-4b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4b.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-B` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.34 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc8a-ps-gz)) |
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/sparse-set/) | (observed) | programs.html entry SSBIDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-programs-html)); programs.html entry SSDIHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-programs-html)) |
| → variant-of | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc8a-ps-gz), sha256 edf5e819…) p.32 calls Algorithm B 'a variant of Algorithm H'; steps B1-B16 (p.34) parallel H1-H16; second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) |
| → applied-to | [Bidirected graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/concepts/bidirected-graph/) | (observed) | pf8a:7.2.2.4 p.30 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/sources/#src-fasc8a-ps-gz)) subsection 'Directed and bidirected graphs' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.34: Algorithm B visits every Hamiltonian cycle of a bidirected (hence also directed) graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/msc2020/) | [`05C20`](https://zbmath.org/classification/?q=cc%3A05C20) Directed graphs (digraphs), tournaments | related | (observed) | code and label 'Directed graphs (digraphs), tournaments' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.30: subsection 'Directed and bidirected graphs' introduces its input; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.34: a graph algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf8a p.34: a cycle-finding problem under paths and connectivity; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikidata/) | [`Q9197353`](https://www.wikidata.org/wiki/Q9197353) | related | (observed) | item Q9197353 labelled Hamiltonian cycle (enwiki 'Hamiltonian cycle'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.34: the object enumerated; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-115/classifications/wikipedia/) | `en:Hamiltonian cycle` | related | (observed) | article title is the enwiki sitelink of Q9197353 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.34: enwiki sitelink of Q9197353; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
