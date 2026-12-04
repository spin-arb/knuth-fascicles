# Arbitrary bit permutation by 2d-1 delta-swaps

> Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-permutation-by-delta-swaps/

Concept `bit-permutation-by-delta-swaps`, type technique.

# Arbitrary bit permutation by 2d-1 delta-swaps

Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

- **Record**: `bit-permutation-by-delta-swaps` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-permutation-by-delta-swaps.toml))
- **Type**: technique
- **Aliases**: Benes bit permutation, eq. 7.1.3-(71)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): Statement (pf1a p.13, eq. (71)): for every permutation of the 2^d bits of a register there are masks theta_0..theta_{d-1} and theta^_{d-2}..theta^_0 such that delta-swaps at distances 2^0, 2^1, ..., 2^(d-1), ..., 2^1, 2^0 with those masks produce it; for 64 bits, 11 swaps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.13
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Proof and construction: the recursive permutation network of Fig. 12 (Duguid-Le Corre, Benes) routed at each level by following the even cycles of the input-pair/output-pair graph (pp.14-15); crossbar settings become mask bits; an all-zero mask lets its stage be skipped; positions where input equals output can be kept inactive, so the 64-bit method also serves a 60-bit register.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.14-15

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/), p. 15 (draft pagination); observed): Special cases beat it: transposing an 8x8 bit matrix needs nine swaps by (71) (exercise 52) but three (distances 7, 14, 28) suffice (p.15); a perfect shuffle needs d-1 swaps (exercise 53). Exercise 61 \[46\] (no answer printed) asks whether deciding realizability with at least one zero mask in this recursive method is NP-hard.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz) p.15

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (71) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| → implements | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/permutation-network/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/magic-masks/) | (provisional) | judgement: masks have the same distance structure; text uses general masks |
| ← generalised by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (mappings, not only permutations) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (final permutation step uses (71)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/bit-reversal/) | (provisional) | judgement: reversal is one particular bit permutation (p.13) |
| ← specialised by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (d-1 swaps instead of 2d-1) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/concepts/permutation-network/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-41/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
