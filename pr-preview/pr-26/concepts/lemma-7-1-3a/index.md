# Lemma 7.1.3A (bit dependence through shifts)

> In a 2-adic or broadword chain an output bit can depend on input bit q only if q <= p + max S_i, so high bits reach low bits only through right shifts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/lemma-7-1-3a/

Concept `lemma-7-1-3a`, type theorem.

# Lemma 7.1.3A (bit dependence through shifts)

In a 2-adic or broadword chain an output bit can depend on input bit q only if q <= p + max S_i, so high bits reach low bits only through right shifts.

- **Record**: `lemma-7-1-3a` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-1-3a.toml))
- **Type**: theorem
- **Aliases**: Lemma A (7.1.3)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/corollary-7-1-3i/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → proves | [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/corollary-7-1-3w/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → requires | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/broadword-chain/) | (observed) | pf1a p.24 (S_i, B_i of eq. (100)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3I (functions no 2-adic chain computes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/corollary-7-1-3i/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3W (shift-free broadword chains)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/corollary-7-1-3w/) | (observed) | pf1a p.24 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) | related | (provisional) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
