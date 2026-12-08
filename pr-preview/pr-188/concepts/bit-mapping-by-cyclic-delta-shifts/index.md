# Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)

> Applying an arbitrary function (not just a permutation) of bit positions to a word in O(d) steps: cyclic delta-shifts replicate bits to the needed counts, then a permutation finishes (Chung and Wong).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/bit-mapping-by-cyclic-delta-shifts/

Concept `bit-mapping-by-cyclic-delta-shifts`, type technique.

# Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)

Applying an arbitrary function (not just a permutation) of bit positions to a word in O(d) steps: cyclic delta-shifts replicate bits to the needed counts, then a permutation finishes (Chung and Wong).

- **Record**: `bit-mapping-by-cyclic-delta-shifts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-mapping-by-cyclic-delta-shifts.toml))
- **Type**: technique
- **Aliases**: cyclic delta-shift, Chung-Wong bit mapping

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): Transform x into x^phi = (x_{(2^d-1)phi} ... x_{0 phi})_2 for any of the (2^d)^(2^d) functions phi on bit positions, not only permutations (pf1a p.17, eq. (82)), in O(d) steps (K. M. Chung and C. K. Wong 1980).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.17

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): Method: let c_l = number of j with j phi = l. Cyclic delta-shifts x = x ^ ((x ^ (x \>\> delta) ^ (x \<\< (2^d - delta))) & theta) (eq. (83)), done for delta = 2^k, k = 0..d-1, with suitable masks, produce x' holding exactly c_l copies of each x_l; then a general permutation (71) rearranges x' into x^phi. Mask theta_0 comes from balancing: sum c_l = 2^d; if the even-indexed and odd-indexed totals differ, cyclically shift into a run of positions starting at an even l with c_l = 0 until both totals are 2^(d-1); then recurse on even and odd positions separately (exercise 74).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.17, p.13

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): Worked example d = 3 with counts (1,2,0,2,0,2,0,1) (p.17). On MMIX at most 96 cycles for 64 bits; impressive for 256-bit registers.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) p.17

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.17 (mappings, not only permutations) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |
| → requires | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.17 (final permutation step uses (71)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.17: Chung and Wong's cyclic delta-shifts applying an arbitrary mapping of bit positions, a word-level bit-manipulation method; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
