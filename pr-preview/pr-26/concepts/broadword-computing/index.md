# Broadword computing

> Ramshaw's term for computing with n-bit words when n is a parameter, as distinct from width-independent 2-adic methods; the setting of the section's constant- and log-log-step algorithms and its lower bounds.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/broadword-computing/

Concept `broadword-computing`, type technique.

# Broadword computing

Ramshaw's term for computing with n-bit words when n is a parameter, as distinct from width-independent 2-adic methods; the setting of the section's constant- and log-log-step algorithms and its lower bounds.

- **Record**: `broadword-computing` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/broadword-computing.toml))
- **Type**: technique
- **Aliases**: broadword, wide-word computing

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/swar/) | (provisional) | judgement: SWAR is the byte-field case of broadword thinking (pp.19-21) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/fredman-willard-msb/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Detecting all occurrences of 0 1^r (Paterson-Knuth)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/pattern-01r-detection/) | (observed) | pf1a p.22-23 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
