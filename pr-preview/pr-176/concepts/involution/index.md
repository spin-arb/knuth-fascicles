# Involution

> A permutation equal to its own inverse, so it consists of fixed points and 2-cycles; a fixed-point-free one is Knuth's fullswap. Knuth refers to Sections 1.3.3 and 5.1.4 for it; in 7.2.2.8 Enigma's plugboard is one.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/involution/

Concept `involution`, type mathematical-object.

# Involution

A permutation equal to its own inverse, so it consists of fixed points and 2-cycles; a fixed-point-free one is Knuth's fullswap. Knuth refers to Sections 1.3.3 and 5.1.4 for it; in 7.2.2.8 Enigma's plugboard is one.

- **Record**: `involution` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/involution.toml))
- **Type**: mathematical-object
- **Aliases**: permutation of order 2 (or the identity), self-inverse permutation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf9b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf9b/) [§7.2.2.8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf9b/7.2.2.8/), p. 1 (draft pagination); observed): A permutation of order 2; with no fixed points as well (a derangement) it is a fullswap, and fullswaps correspond to perfect matchings.
  Evidence: [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc9b-ps-gz) p.1

### Examples

- **example** ([pf9b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf9b/) [§7.2.2.8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf9b/7.2.2.8/), p. 6 (draft pagination); observed): Enigma's plugboard permutation interchanged up to 13 pairs of letters and fixed the rest, so x maps to y exactly when y maps to x and one variable can stand for both in the satisfiability encoding.
  Evidence: [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc9b-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Fullswap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/fullswap/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: a permutation is a fullswap iff it is a derangement as well as an involution (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.1 margin index hints: fullswap; 2-cycles; derangement; involution; perfect matchings) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a class of permutations (pf9b p.1) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`20B30`](https://zbmath.org/classification/?q=cc%3A20B30) Symmetric groups | related | (provisional) | code and label 'Symmetric groups' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: elements of order at most 2 in the symmetric group |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
