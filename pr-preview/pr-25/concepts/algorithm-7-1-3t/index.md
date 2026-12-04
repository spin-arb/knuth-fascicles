# Algorithm 7.1.3T (Three-register algorithm for conics)

> Pitteway's three-register algorithm: trace the pixel edges of a monotone arc of an integer conic with one sign test and three additions per step.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-1-3t/

Concept `algorithm-7-1-3t`, type algorithm.

# Algorithm 7.1.3T (Three-register algorithm for conics)

Pitteway's three-register algorithm: trace the pixel edges of a monotone arc of an integer conic with one sign test and three additions per step.

- **Record**: `algorithm-7-1-3t` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3t.toml))
- **Type**: algorithm
- **Aliases**: Algorithm T (7.1.3), Pitteway's algorithm, three-register algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/edge-parity-filling/) | (observed) | pf1a p.47 (H(y) update on horizontal moves) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Filling contours from horizontal edge vectors](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/edge-parity-filling/) | (observed) | pf1a p.47 (moves of Algorithm T toggle H bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Squine (quadratic Bezier spline)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/squine/) | (observed) | pf1a p.48 (exercise 187) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68U05`](https://zbmath.org/classification/?q=cc%3A68U05) | broader external class | (provisional) | code and label 'Computer graphics; computational geometry (digital and algorithmic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/acm-ccs-2012/) | `10010147.10010371.10010372.10010373` | related | (provisional) | concept 'Computing methodologies → Computer graphics → Rendering → Rasterization' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
