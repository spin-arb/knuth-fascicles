# Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)

> Counts Hamiltonian cycles by dynamic programming over frontier states ('m-classes') stored in a trie, rather than visiting each cycle.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/algorithm-7-2-2-4e/

Concept `algorithm-7-2-2-4e`, type algorithm.

# Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)

Counts Hamiltonian cycles by dynamic programming over frontier states ('m-classes') stored in a trie, rather than visiting each cycle.

- **Record**: `algorithm-7-2-2-4e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4e.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-E` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.26 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc8a-ps-gz)) |
| → implements | [Transfer-matrix method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/transfer-matrix-method/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc8a-ps-gz)) History: the approach 'often called the transfer-matrix' method |
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (generating functions of closed m x n knight's tours via Algorithm E) |
| ← has variant | [Algorithm 7.2.2.4E+ (Hamiltonian paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/algorithm-7-2-2-4e-plus/) | (observed) | programs.html entry DYNAHAMP ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv and p.29 (E+ obtained from E by a few changes) ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.26; p.61: computes the counts CYC(m); exercise 210 derives rational generating functions from it; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): counts the Hamiltonian cycles of each induced subgraph (pf8a p.26) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | related | (provisional) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): a counting algorithm (pf8a p.26) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003641` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): counting cycles in a graph (pf8a p.26) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikidata/) | [`Q9197353`](https://www.wikidata.org/wiki/Q9197353) | related | (provisional) | item Q9197353 labelled Hamiltonian cycle (enwiki 'Hamiltonian cycle'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): the object counted (pf8a p.26) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikipedia/) | `en:Hamiltonian cycle` | related | (provisional) | article title is the enwiki sitelink of Q9197353 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): the object counted |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
