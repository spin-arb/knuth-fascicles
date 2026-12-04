# Algorithm 7.1.3B (Binary logarithm, Brodal)

> Brodal's multiplication-free broadword computation of floor(lg x) in O(log log n) steps: scale down, replicate into fields, test all candidate bit positions of the answer in parallel, compress the flags.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/algorithm-7-1-3b/

Concept `algorithm-7-1-3b`, type algorithm.

# Algorithm 7.1.3B (Binary logarithm, Brodal)

Brodal's multiplication-free broadword computation of floor(lg x) in O(log log n) steps: scale down, replicate into fields, test all candidate bit positions of the answer in parallel, compress the flags.

- **Record**: `algorithm-7-1-3b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm B (7.1.3), Brodal's algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → implements | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/magic-masks/) | (observed) | pf1a p.22 step B3 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/broadword-computing/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → implements | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/swar/) | (provisional) | judgement: step B4 is a field-parallel comparison (p.22) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
