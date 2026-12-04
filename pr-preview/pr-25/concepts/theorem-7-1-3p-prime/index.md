# Theorem 7.1.3P′ (bit reversal on a basic RAM)

> A basic n-bit RAM with modest memory needs at least (1/3) lg g steps to reverse g bits.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/theorem-7-1-3p-prime/

Concept `theorem-7-1-3p-prime`, type theorem.

# Theorem 7.1.3P′ (bit reversal on a basic RAM)

A basic n-bit RAM with modest memory needs at least (1/3) lg g steps to reverse g bits.

- **Record**: `theorem-7-1-3p-prime` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-3p-prime.toml))
- **Type**: theorem
- **Aliases**: Theorem P' (7.1.3)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/basic-ram/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → generalises | [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/theorem-7-1-3p/) | (observed) | pf1a p.27 (from chains to the RAM) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bit-reversal/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) | related | (provisional) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
