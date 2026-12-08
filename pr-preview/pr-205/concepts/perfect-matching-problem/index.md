# Perfect matching problem

> Find a set of edges of a graph that contains every vertex exactly once; it is the exact cover problem whose options all have size 2 (X2C). Knuth defers efficient algorithms to Section 7.5.5.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/perfect-matching-problem/

Concept `perfect-matching-problem`, type problem.

# Perfect matching problem

Find a set of edges of a graph that contains every vertex exactly once; it is the exact cover problem whose options all have size 2 (X2C). Knuth defers efficient algorithms to Section 7.5.5.

- **Record**: `perfect-matching-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/perfect-matching-problem.toml))
- **Type**: problem
- **Aliases**: perfect matching, X2C problem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 38 (draft pagination); observed): X2C: every option has two items, viewed as the edge between them; a solution is a perfect matching, a set of edges containing each vertex exactly once.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.38

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 38 (draft pagination); observed): The complete graph K_2q has (2q-1)(2q-3)...(3)(1) = (2q)!/(2^q q!) perfect matchings; K_8 has 105.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.38

### Examples

- **example** ([pf9b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9b/) [§7.2.2.8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9b/7.2.2.8/), p. 1 (draft pagination); observed): Fullswaps (fixed-point-free involutions) correspond to perfect matchings.
  Evidence: [fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc9b-ps-gz) p.1

## Where it is treated

| How | Section |
|---|---|
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf9b/7.2.2.8/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← generalised by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.38 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz)): X2C is perfect matching |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the authority's label names matching (pf5c p.38); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.38 (sha256 1d0cb9e9…, fetched afresh, digest checked): the X2C problem is the classical task of finding a perfect matching, a set of edges containing each vertex exactly once; match judged agree (match strength remains a classification judgement) |
