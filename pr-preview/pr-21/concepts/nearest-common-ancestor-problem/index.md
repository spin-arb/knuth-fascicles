# Nearest common ancestor problem

> Given two vertices of an oriented forest, find their deepest common ancestor (or report different trees); equivalent to range minimum queries.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/nearest-common-ancestor-problem/

Concept `nearest-common-ancestor-problem`, type problem.

# Nearest common ancestor problem

Given two vertices of an oriented forest, find their deepest common ancestor (or report different trees); equivalent to range minimum queries.

- **Record**: `nearest-common-ancestor-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nearest-common-ancestor-problem.toml))
- **Type**: problem
- **Aliases**: lowest common ancestor, LCA, NCA

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/range-minimum-query/) | (provisional) | pf1a exercise 151 p.64 (conversely RMQ solves NCA) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.34 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← reduced from | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/range-minimum-query/) | (observed) | pf1a answer 150 (via Cartesian tree) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/sideways-heap/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) | related | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikidata/) | [`Q4312352`](https://www.wikidata.org/wiki/Q4312352) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Lowest common ancestor' is about Q4312352 ('lowest common ancestor') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikipedia/) | [`en:Lowest_common_ancestor`](https://en.wikipedia.org/wiki/Lowest_common_ancestor) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
