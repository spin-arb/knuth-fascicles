# Set cover problem

> Choose options so that every item is covered at least once (usually as few or as cheap options as possible). In 7.2.2.1 it is the special case of MCC with multiplicity interval [1..M] and no secondary items, the 'cover problem' Knuth assigns to Section 7.2.2.6.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/set-cover-problem/

Concept `set-cover-problem`, type problem.

# Set cover problem

Choose options so that every item is covered at least once (usually as few or as cheap options as possible). In 7.2.2.1 it is the special case of MCC with multiplicity interval [1..M] and no secondary items, the 'cover problem' Knuth assigns to Section 7.2.2.6.

- **Record**: `set-cover-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/set-cover-problem.toml))
- **Type**: problem
- **Aliases**: cover problem, covering problem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/), p. 29 (draft pagination); observed): MCC with u_j = 1 and v_j = M for every primary item and no secondary items is the classical cover problem: every item covered at least once.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.29

## Where it is treated

| How | Section |
|---|---|
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf5c/7.2.2.1/) |
| occurs | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f5/7.2.2.1/) |
| occurs | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← generalised by | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz)): u_j = 1, v_j = M without secondary items is the cover problem of 7.2.2.6 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: packing and covering (pf5c p.29); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of packing and covering' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.29 (sha256 1d0cb9e9…, fetched afresh, digest checked): the not-necessarily-exact cover problem requires each item to appear in at least one option; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) Combinatorial optimization | related | (provisional) | code and label 'Combinatorial optimization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: the optimisation version; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial optimization' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc5c-ps-gz) p.29 (sha256 1d0cb9e9…, fetched afresh, digest checked): p.29 states only the covering condition; the optimisation version (fewest or cheapest options) that the placement assumes is not on the page read; not raised: the placement's basis is not on the pages read (match strength is a classification judgement) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
