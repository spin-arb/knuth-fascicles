# Progress reports and the completion estimate of a backtrack search

> Periodic reports during a long backtrack search, with a one-number estimate of the fraction of the search tree already explored computed from the branch positions on the current path.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/progress-report/

Concept `progress-report`, type technique.

# Progress reports and the completion estimate of a backtrack search

Periodic reports during a long backtrack search, with a one-number estimate of the fraction of the search tree already explored computed from the branch positions on the current path.

- **Record**: `progress-report` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/progress-report.toml))
- **Type**: technique
- **Aliases**: progress report, completion ratio, ratio of completion

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): At each node entry (step X2), if elapsed mems T \>= Theta (initially Delta), print a report and set Theta \<- Theta + Delta; Delta = infinity gives none, Delta = 0 one per node; Knuth uses Delta = 10 G-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz) p.9
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): Long form: per level, the option tried as 'k of t' (exercise 12 prints an option from any node). Short form: one line of two-character codes giving branch k of t at each level, which advance like an odometer.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz) p.9

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): Estimated fraction done at level l, trying choice c_k of t_k at each level k: (c_0 - 1)/t_0 + (c_1 - 1)/(t_0 t_1) + ... + (c_l - 1)/(t_0 ... t_l) + 1/(2 t_0 ... t_l), assuming the tree is uniform below each node.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz) p.9

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): 16 queens: reports .19048, .43074, .68205, .90370 at 10, 20, 30 and 40 G-mems; the run ends with 14,772,512 solutions after 62,296 + 45,565,990,457 mems and 193,032,021 nodes.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.9 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.9: reports during a long run of Algorithm X with running time in mems; related to analysis of algorithms; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q798554`](https://www.wikidata.org/wiki/Q798554) | related | (observed) | item Q798554, backtracking: class of algorithm (enwiki 'Backtracking', rev 2530029124), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.9: reports on the current state of a backtrack search tree; related to backtracking; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Backtracking`](https://en.wikipedia.org/wiki/Backtracking) | related | (observed) | article title is the enwiki sitelink of Q798554 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.9: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
