# Fredman-Willard constant-step binary logarithm

> A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/fredman-willard-msb/

Concept `fredman-willard-msb`, type algorithm.

# Fredman-Willard constant-step binary logarithm

A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

- **Record**: `fredman-willard-msb` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fredman-willard-msb.toml))
- **Type**: algorithm
- **Aliases**: fusion-tree MSB, eq. 7.1.3-(95)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Statement (pf1a p.22, eq. (95)): O(1) broadword steps compute lambda x for any nonzero n-bit x, however large n, when n = g^2 with g a power of 2 (M. L. Fredman and D. E. Willard). The 29-step scheme treats the word as g fields of g bits: a field-wise nonzero test in the style of (91) (with l = (2^n - 1)/(2^g - 1) and h = 2^(g-1) l), multiplications by constants to gather the field flags into one field and to broadcast, a second field test to locate the leading nonzero field, extraction of that field, and a final combination of the two partial logarithms (exercise 106).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz) p.22

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Caveat stated in the text: impractical, since five of the 29 steps are multiplications, and multiplication by a constant needs Omega(log n) bitwise steps (Corollary M).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz) p.22

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 eq. (95) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/broadword-computing/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
