# 2-adic chains and n-bit broadword chains

> Straight-line programs of bitwise, additive and constant-shift steps on 2-adic or n-bit numbers, with shift sets and bounds that track how information can move; the model for the section's lower bounds.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/broadword-chain/

Concept `broadword-chain`, type mathematical-object.

# 2-adic chains and n-bit broadword chains

Straight-line programs of bitwise, additive and constant-shift steps on 2-adic or n-bit numbers, with shift sets and bounds that track how information can move; the model for the section's lower bounds.

- **Record**: `broadword-chain` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/broadword-chain.toml))
- **Type**: mathematical-object
- **Aliases**: 2-adic chain, broadword chain of width n, shift sets, bounds B_i

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.23 eq. (99) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Basic RAM (abstract reduced-instruction-set computer)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/basic-ram/) | (observed) | pf1a p.26 (goes beyond chains: branches, tables) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Lemma 7.1.3A (bit dependence through shifts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/lemma-7-1-3a/) | (observed) | pf1a p.24 (S_i, B_i of eq. (100)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) | related | (provisional) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) | related | (provisional) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/acm-ccs-2012/) | `10003752.10003777.10003781` | related | (provisional) | concept 'Theory of computation → Computational complexity and cryptography → Circuit complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
