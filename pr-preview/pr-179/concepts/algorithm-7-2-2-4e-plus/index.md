# Algorithm 7.2.2.4E+ (Hamiltonian paths)

> The variant of Algorithm E that counts Hamiltonian paths (open tours) instead of cycles.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-2-4e-plus/

Concept `algorithm-7-2-2-4e-plus`, type algorithm.

# Algorithm 7.2.2.4E+ (Hamiltonian paths)

The variant of Algorithm E that counts Hamiltonian paths (open tours) instead of cycles.

- **Record**: `algorithm-7-2-2-4e-plus` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4e-plus.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-E+` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/algorithm-7-2-2-4e/) | (observed) | programs.html entry DYNAHAMP ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv and p.29 (E+ obtained from E by a few changes) ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc8a-ps-gz)) |
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (open m x n knight's tours counted through Algorithm E+) ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc8a-ps-gz)); second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.29: counts the Hamiltonian paths of each induced subgraph (p.29; exercise 207, p.61); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | related | (observed) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.29: a counting algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003641` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf8a p.29: counting paths in a graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q273037`](https://www.wikidata.org/wiki/Q273037) | related | (observed) | item Q273037 labelled Hamiltonian path (enwiki 'Hamiltonian path'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.29: the object counted; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | `en:Hamiltonian path` | related | (observed) | article title is the enwiki sitelink of Q273037 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.29: enwiki sitelink of Q273037; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
