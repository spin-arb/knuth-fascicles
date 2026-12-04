# Algorithm 7.1.3R (Reachability via bit sets)

> Reachability with vertex sets as words: repeatedly take an unexamined reached vertex (the ruler function of R - X picks it) and OR in its successor set; time (mu+9)|R|+7 on MMIX for up to 64 vertices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/algorithm-7-1-3r/

Concept `algorithm-7-1-3r`, type algorithm.

# Algorithm 7.1.3R (Reachability via bit sets)

Reachability with vertex sets as words: repeatedly take an unexamined reached vertex (the ruler function of R - X picks it) and OR in its successor set; time (mu+9)|R|+7 on MMIX for up to 64 vertices.

- **Record**: `algorithm-7-1-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3r.toml))
- **Type**: algorithm
- **Aliases**: Algorithm R (7.1.3), Program R (7.1.3)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Reachability problem in a digraph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/reachability-problem/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → implements | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/ruler-function/) | (observed) | pf1a p.28 Program R (u = rho t via SADD) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → implements | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.28 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) | related | (provisional) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
