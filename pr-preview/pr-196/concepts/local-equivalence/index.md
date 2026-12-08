# Exploiting local equivalence (bipairs)

> When two pairs of disjoint options cover the same items (a bipair), every solution using one pair has a twin using the other; forbidding one half of each bipair, chosen consistently, removes redundant search without losing solvability.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/local-equivalence/

Concept `local-equivalence`, type technique.

# Exploiting local equivalence (bipairs)

When two pairs of disjoint options cover the same items (a bipair), every solution using one pair has a twin using the other; forbidding one half of each bipair, chosen consistently, removes redundant search without losing solvability.

- **Record**: `local-equivalence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/local-equivalence.toml))
- **Type**: technique
- **Aliases**: bipair, bipairs, local equivalence, strong exact covering

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 43 (draft pagination); observed): To exclude solutions containing both alpha' and beta' of a bipair, add a new secondary item to options alpha' and beta'.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.43
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): Consistent choice: order the options and always keep the half containing min(alpha, beta, alpha', beta') (canonical bipairs; Theorem 7.2.2.1S); exercise 212 orders primary items instead.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.44

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 43 (draft pagination); observed): In a perfect matching problem every bipair ('t u', 'v w'; 't w', 'u v') is a 4-cycle t-u-v-w-t of the graph.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.43

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 42 (draft pagination); observed): Y-pentomino 15 x 15: 212 incongruent tilings in 92 G-mems; forbidding one form of each H and of its 90-degree rotation (exercise 208) gives 16 solutions in 26 G-mems that represent all 212.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.42

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 42 (draft pagination); observed): Y-pentomino tiling of a 15 x 15 square (Fig. 73): each 'H' of two tiles can be reflected, so the pictured solution stands for 2^4 = 16 solutions.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.42

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 55 (draft pagination); observed): ZDD output (Algorithm Z) captures this and more general repetition by merging identical residual problems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.42-44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.43 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): a new secondary item excludes one half of a bipair |
| ← proved by | [Theorem 7.2.2.1S (strong solutions exist)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/theorem-7-2-2-1s/) | (observed) | pf5c:7.2.2.1 p.44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): Theorem S justifies excluding one half of each canonical bipair |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.43: bipairs: two pairs of disjoint options covering the same items, so one half can be exchanged for the other in any exact cover; a property of combinatorial covers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
