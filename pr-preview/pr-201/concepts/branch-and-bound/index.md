# Branch and bound

> Backtrack search for a least-cost solution that discards a partial solution as soon as a lower bound on the cost of every completion reaches the current cutoff. The name is a classification: Knuth's text in 7.2.2.1 describes the cutoff and lower bounds of Algorithm C$ without using it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/branch-and-bound/

Concept `branch-and-bound`, type technique.

# Branch and bound

Backtrack search for a least-cost solution that discards a partial solution as soon as a lower bound on the cost of every completion reaches the current cutoff. The name is a classification: Knuth's text in 7.2.2.1 describes the cutoff and lower bounds of Algorithm C$ without using it.

- **Record**: `branch-and-bound` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/branch-and-bound.toml))
- **Type**: technique
- **Aliases**: branch-and-bound

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 54 (draft pagination); observed): Algorithm C$ branches on an item as Algorithm C does, keeps a cutoff T (the K-th least cost so far), and abandons a branch when the cost so far plus a problem-specific lower bound on any completion is at least T (pp.53-54).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.54

## Where it is treated

| How | Section |
|---|---|
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.54 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): the cutoff is applied inside a backtrack search |
| ← implemented by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.54: branching on an item while rejecting any partial solution whose lower-bounded cost reaches the cutoff T (pp.53-54) is the branch-and-bound scheme; Knuth does not use the name here, so the name stays a classification (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf5c:7.2.2.1 pp.53-54 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): cutoff T with lower bounds; the name 'branch and bound' is our classification, not Knuth's word here) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`90C57`](https://zbmath.org/classification/?q=cc%3A90C57) Polyhedral combinatorics, branch-and-bound, branch-and-cut | broader external class | (observed) | code and label 'Polyhedral combinatorics, branch-and-bound, branch-and-cut' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the authority's label names branch-and-bound; basis pf5c pp.53-54; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Polyhedral combinatorics, branch-and-bound, branch-and-cut' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.53 (sha256 1d0cb9e9…, fetched afresh, digest checked), [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.54 (sha256 1d0cb9e9…, fetched afresh, digest checked): Algorithm C$ keeps a cutoff T and rejects partial solutions early by lower bounds on the cost of completions; the authority's label names branch-and-bound; match judged agree (match strength remains a classification judgement) |
