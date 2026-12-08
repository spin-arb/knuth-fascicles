# Involution

> A permutation equal to its own inverse, so it consists of fixed points and 2-cycles; a fixed-point-free one is Knuth's fullswap. Knuth refers to Sections 1.3.3 and 5.1.4 for it; in 7.2.2.8 Enigma's plugboard is one.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/involution/

Concept `involution`, type mathematical-object.

# Involution

A permutation equal to its own inverse, so it consists of fixed points and 2-cycles; a fixed-point-free one is Knuth's fullswap. Knuth refers to Sections 1.3.3 and 5.1.4 for it; in 7.2.2.8 Enigma's plugboard is one.

- **Record**: `involution` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/involution.toml))
- **Type**: mathematical-object
- **Aliases**: permutation of order 2 (or the identity), self-inverse permutation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf9b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/) [§7.2.2.8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/7.2.2.8/), p. 1 (draft pagination); observed): A permutation of order 2; with no fixed points as well (a derangement) it is a fullswap, and fullswaps correspond to perfect matchings.
  Evidence: [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz) p.1

### Examples

- **example** ([pf9b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/) [§7.2.2.8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/7.2.2.8/), p. 6 (draft pagination); observed): Enigma's plugboard permutation interchanged up to 13 pairs of letters and fixed the rest, so x maps to y exactly when y maps to x and one variable can stand for both in the satisfiability encoding.
  Evidence: [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz) p.6

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Fullswap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/fullswap/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: a permutation is a fullswap iff it is a derangement as well as an involution (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.1 margin index hints: fullswap; 2-cycles; derangement; involution; perfect matchings) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all3-prepre.ps.gz:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all3-prepre-ps-gz-64) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v3/) | p. 69, exercise 32 | wording | Exercise 32 names t_n as the involution number. | (observed) |
| [`err3-1e.ps.gz:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err3-1e-ps-gz-16) | v3e1 | p. 19, line 2 of exercise 9 | wording | Exercise 9 says involution, defined as a permutation that is its own inverse. | (observed) |
| [`err3-1e.ps.gz:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err3-1e-ps-gz-63) | v3e1 | p. 65, Eq. (41) | math | The summation in (41) is corrected (its upper limit and form). | (observed) |
| [`err3-1e.ps.gz:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err3-1e-ps-gz-64) | v3e1 | p. 65, line -9 | math | A claim that the sum has no closed form is softened: none, unless a Hermite polynomial value is regarded as simple. | (observed) |
| [`err3-1e.ps.gz:297`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err3-1e-ps-gz-297) | v3e1 | p. 422, new exercises | new-exercise | New exercises 29-30 (Feldman): searching keys sorted up to an involution fixing even positions, and involution coding to hide data in the arrangement of keys. | (observed) |
| [`err3-1e.ps.gz:620`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err3-1e-ps-gz-620) | v3e1 | p. 670, new answers | answer | New answers 29-30: binary search with keys sorted up to an involution, and involution coding (Fiat, Munro, Naor and others). | (provisional) |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a class of permutations (pf9b p.1); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Permutations, words, matrices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz) p.1 (sha256 d8ebee21…, fetched afresh, digest checked): an involution is a permutation of order 2 (fullswaps are fixed-point-free involutions); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`20B30`](https://zbmath.org/classification/?q=cc%3A20B30) Symmetric groups | related | (observed) | code and label 'Symmetric groups' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: elements of order at most 2 in the symmetric group; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Symmetric groups' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz) p.1 (sha256 d8ebee21…, fetched afresh, digest checked), [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc9b-ps-gz) p.6 (sha256 d8ebee21…, fetched afresh, digest checked): an involution has order 2, an element of the symmetric group; the Enigma plugboard is one; match judged agree (match strength remains a classification judgement) |
