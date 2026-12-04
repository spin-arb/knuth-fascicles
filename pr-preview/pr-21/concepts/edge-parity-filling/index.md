# Filling contours from horizontal edge vectors

> Representing a digitized region by its horizontal edges, one bit vector per row, and recovering the filled bitmap as running XORs of those vectors.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/edge-parity-filling/

Concept `edge-parity-filling`, type technique.

# Filling contours from horizontal edge vectors

Representing a digitized region by its horizontal edges, one bit vector per row, and recovering the filled bitmap as running XORs of those vectors.

- **Record**: `edge-parity-filling` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/edge-parity-filling.toml))
- **Type**: technique
- **Aliases**: even-odd fill, H vectors, edge-transition filling

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-1-3t/) | (observed) | pf1a p.47 (moves of Algorithm T toggle H bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3T (Three-register algorithm for conics)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-1-3t/) | (observed) | pf1a p.47 (H(y) update on horizontal moves) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68U05`](https://zbmath.org/classification/?q=cc%3A68U05) | related | (provisional) | code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/acm-ccs-2012/) | `10010147.10010371.10010372.10010373` | related | (provisional) | concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikidata/) | [`Q260928`](https://www.wikidata.org/wiki/Q260928) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Jordan curve theorem' is about Q260928 ('Jordan curve theorem') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikipedia/) | [`en:Jordan_curve_theorem`](https://en.wikipedia.org/wiki/Jordan_curve_theorem) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
