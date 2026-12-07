# Algorithm 7.2.2.4E+ (Hamiltonian paths)

> The variant of Algorithm E that counts Hamiltonian paths (open tours) instead of cycles.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-2-4e-plus/

Concept `algorithm-7-2-2-4e-plus`, type algorithm.

# Algorithm 7.2.2.4E+ (Hamiltonian paths)

The variant of Algorithm E that counts Hamiltonian paths (open tours) instead of cycles.

- **Record**: `algorithm-7-2-2-4e-plus` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4e-plus.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-E+` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-2-4e/) | (observed) | programs.html entry DYNAHAMP ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-programs-html)); pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: counts Hamiltonian paths (pf8a 7.2.2.4, Algorithm E+) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`05C30`](https://zbmath.org/classification/?q=cc%3A05C30) Enumeration in graph theory | related | (provisional) | code and label 'Enumeration in graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: an enumeration (counting) algorithm |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003641` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: counting paths in a graph |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikidata/) | [`Q273037`](https://www.wikidata.org/wiki/Q273037) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Hamiltonian path' is about Q273037 ('Hamiltonian path') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the object counted |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/wikipedia/) | `en:Hamiltonian path` | related | (provisional) | article title confirmed as the enwiki sitelink of Q273037 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q273037 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
