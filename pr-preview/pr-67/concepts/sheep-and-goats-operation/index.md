# Sheep-and-goats operation

> A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/sheep-and-goats-operation/

Concept `sheep-and-goats-operation`, type technique.

# Sheep-and-goats operation

A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

- **Record**: `sheep-and-goats-operation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sheep-and-goats-operation.toml))
- **Type**: technique
- **Aliases**: SAG, unshuffle by mask

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1a/7.1.3/), p. 17 (draft pagination); observed): A proposed hardware operation extending extraction (pf1a p.17, eq. (81)): given z and mask chi, output the bits at positions where chi = 0 (in order) to the left of the bits where chi = 1 (in order), i.e. a stable partition of the bit positions by the mask.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc1a-ps-gz) p.17

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1a/7.1.3/), p. 18 (draft pagination); observed): Fact: any permutation of 2^d bits is a composition of at most d sheep-and-goats operations (exercise 73). It would untangle a scattered accumulator, but the text shows cheaper arithmetic that avoids it (p.18).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc1a-ps-gz) p.18

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1a/7.1.3/) |
| uses (unit record) | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf1b/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.17 (extends (78)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
