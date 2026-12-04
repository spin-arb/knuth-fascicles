# Delta-swap

> Exchanging every masked pair of bits a fixed distance delta apart with two shifts and four Boolean operations, by XORing in the pairwise differences.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/delta-swap/

Concept `delta-swap`, type technique.

# Delta-swap

Exchanging every masked pair of bits a fixed distance delta apart with two shifts and four Boolean operations, by XORing in the pairwise differences.

- **Record**: `delta-swap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/delta-swap.toml))
- **Type**: technique
- **Aliases**: δ-swap, bit swapping

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): Swap every pair of bits that are delta places apart and flagged by a mask theta (1 in the lower position of each pair; pairs must not overlap): y = (x ^ (x \>\> delta)) & theta; x = x ^ y ^ (y \<\< delta) (pf1a p.13, eq. (69)). Invariant: y holds x_{j+delta} ^ x_j at each flagged j, and XORing it into both positions exchanges them. Cost: 2 shifts and 4 Boolean operations, one mask.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz) p.13

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/7.1.3/), p. 12 (draft pagination); observed): Single swap x_i \<-\> x_j, delta = i - j: with an extra mask m = ~(2^i | 2^j) it takes 2 shifts and 5 Boolean ops and has circuit depth 4 (eq. (67)); the XOR form with theta = 2^j saves one operation and one constant but has depth 5 (eq. (68)). General lesson stated in the text: replace 'change x to f(x)' by 'change x to x ^ g(x)' when the difference g is easy.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz) p.12, p.13

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): Example: delta = 39, theta = 2^25 - 1 swaps the leftmost and rightmost 25 bits of a 64-bit word, leaving the middle 14 bits (p.13).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz) p.13

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.13 eq. (69) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13 eq. (71) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/bit-reversal/) | (observed) | pf1a p.13 eq. (70) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
