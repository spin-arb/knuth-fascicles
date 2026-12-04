# Arbitrary bit permutation by 2d-1 delta-swaps

> Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-permutation-by-delta-swaps/

Concept `bit-permutation-by-delta-swaps`, type technique.

# Arbitrary bit permutation by 2d-1 delta-swaps

Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

- **Record**: `bit-permutation-by-delta-swaps` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-permutation-by-delta-swaps.toml))
- **Type**: technique
- **Aliases**: Benes bit permutation, eq. 7.1.3-(71)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (71) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → implements | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/permutation-network/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/magic-masks/) | (provisional) | judgement: masks have the same distance structure; text uses general masks |
| ← generalised by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (mappings, not only permutations) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (final permutation step uses (71)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-reversal/) | (provisional) | judgement: reversal is one particular bit permutation (p.13) |
| ← specialised by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (d-1 swaps instead of 2d-1) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/permutation-network/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
