# MMIX MOR and MXOR (8x8 Boolean matrix multiplication)

> MMIX instructions that multiply 8x8 bit matrices over (OR, AND) or GF(2), giving one-instruction byte tests, bit and byte permutations, fast shuffles and GF(2^k) arithmetic.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/mor-mxor-instructions/

Concept `mor-mxor-instructions`, type machine.

# MMIX MOR and MXOR (8x8 Boolean matrix multiplication)

MMIX instructions that multiply 8x8 bit matrices over (OR, AND) or GF(2), giving one-instruction byte tests, bit and byte permutations, fast shuffles and GF(2^k) arithmetic.

- **Record**: `mor-mxor-instructions` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mor-mxor-instructions.toml))
- **Type**: machine
- **Aliases**: MOR, MXOR, Boolean matrix multiplication instruction

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/perfect-shuffle/) | (observed) | pf1a p.50 eq. (178) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (66) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/cyclic-redundancy-check/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Cyclic redundancy check (CRC-16) by MXOR](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/cyclic-redundancy-check/) | (observed) | pf1a p.51 eq. (183) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`12E20`](https://zbmath.org/classification/?q=cc%3A12E20) | related | (provisional) | code and label 'Finite fields (field-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
