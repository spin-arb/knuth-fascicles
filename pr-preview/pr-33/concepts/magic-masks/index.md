# Magic masks mu_k

> The 2-adic constants mu_k = -1/(2^(2^k)+1), alternating runs of 2^k zeros and ones, which drive every divide-and-conquer bit method of the section.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/magic-masks/

Concept `magic-masks`, type mathematical-object.

# Magic masks mu_k

The 2-adic constants mu_k = -1/(2^(2^k)+1), alternating runs of 2^k zeros and ones, which drive every divide-and-conquer bit method of the section.

- **Record**: `magic-masks` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/magic-masks.toml))
- **Type**: mathematical-object
- **Aliases**: mu_k, mu_{d,k}

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/two-adic-integers/) | (observed) | pf1a p.9 eq. (47) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/sideways-addition/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 step B3 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 eq. (96) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-permutation-by-delta-swaps/) | (provisional) | judgement: masks have the same distance structure; text uses general masks |
| ← required by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/negafibonacci-number-system/) | (observed) | pf1a p.37 eq. (149) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/perfect-shuffle/) | (observed) | pf1a p.16 eq. (77) and the unshuffle recurrence ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/sideways-addition/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
