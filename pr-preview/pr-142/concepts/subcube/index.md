# Subcubes of the n-cube (wildcard strings)

> Strings over {0, 1, *} naming the points that agree with the fixed positions; an implicant of f is a subcube inside f's set of true points and a prime implicant is a maximal one; two subcubes have a consensus exactly when they clash in one coordinate.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/subcube/

Concept `subcube`, type mathematical-object.

# Subcubes of the n-cube (wildcard strings)

Strings over {0, 1, *} naming the points that agree with the fixed positions; an implicant of f is a subcube inside f's set of true points and a prime implicant is a maximal one; two subcubes have a consensus exactly when they clash in one coordinate.

- **Record**: `subcube` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/subcube.toml))
- **Type**: mathematical-object
- **Aliases**: k-cube, consensus of subcubes, maximal subcube

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/7.1.1/), p. 8 (draft pagination); observed): A subcube is a string with asterisks as wild cards (as in Section 6.5); each implicant corresponds to a subcube contained in the set of points where f = 1, and each prime implicant to a maximal subcube (maximal number of asterisks, minimal number of literals).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz) p.8

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Algorithm E (exercise 31) finds the maximal subcubes of a union of given subcubes by repeated consensus of j-cubes for j = 0, 1, ..., without listing the points; answer 31(c) proves the invariant that every j-cube inside V lies in some current subcube.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz) p.37

### Results

- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/) [§7.1.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/7.1.1/exercises/), p. 37 (draft pagination); observed): Exercise 31(a): the consensus c u c' is computed coordinatewise with x u x = x u \* = \* u x = x and x u (NOT x) = \* (x in {0,1}), \* u \* = \*; it exists iff the clash rule is used in exactly one coordinate; (b) the consensus of a k-cube and a k'-cube, if it exists, is a k''-cube with 1 \<= k'' \<= min(k, k') + 1.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz) p.37

### History

- **history** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/7.1.1/exercises/), p. 56 (draft pagination); observed): The consensus notion is due to Archie Blake's Ph.D. thesis (answer 31 references); Algorithm E is credited in the answers to Ann C. Ewing.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz) p.56

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/boolean-normal-forms/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz)) |
| ← solved by | [Algorithm E (Find maximal subcubes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/algorithm-7-1-1e/) | (observed) | pf0b p.37 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/concepts/boolean-normal-forms/) | (observed) | pf0b p.8 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: subcubes (wildcard strings over 0, 1, *) of the n-cube correspond to implicants of a Boolean function and maximal ones to prime implicants; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.8: a combinatorial object of the n-cube used for computing with Boolean functions; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
