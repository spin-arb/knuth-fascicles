# Progress reports and the completion estimate of a backtrack search

> Periodic reports during a long backtrack search, with a one-number estimate of the fraction of the search tree already explored computed from the branch positions on the current path.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/progress-report/

Concept `progress-report`, type technique.

# Progress reports and the completion estimate of a backtrack search

Periodic reports during a long backtrack search, with a one-number estimate of the fraction of the search tree already explored computed from the branch positions on the current path.

- **Record**: `progress-report` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/progress-report.toml))
- **Type**: technique
- **Aliases**: progress report, completion ratio, ratio of completion

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): At each node entry (step X2), if elapsed mems T \>= Theta (initially Delta), print a report and set Theta \<- Theta + Delta; Delta = infinity gives none, Delta = 0 one per node; Knuth uses Delta = 10 G-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc5c-ps-gz) p.9
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): Long form: per level, the option tried as 'k of t' (exercise 12 prints an option from any node). Short form: one line of two-character codes giving branch k of t at each level, which advance like an odometer.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc5c-ps-gz) p.9

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): Estimated fraction done at level l, trying choice c_k of t_k at each level k: (c_0 - 1)/t_0 + (c_1 - 1)/(t_0 t_1) + ... + (c_l - 1)/(t_0 ... t_l) + 1/(2 t_0 ... t_l), assuming the tree is uniform below each node.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc5c-ps-gz) p.9

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/7.2.2.1/), p. 9 (draft pagination); observed): 16 queens: reports .19048, .43074, .68205, .90370 at 10, 20, 30 and 40 G-mems; the run ends with 14,772,512 solutions after 62,296 + 45,565,990,457 mems and 193,032,021 nodes.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc5c-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.9 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (provisional) | code and label 'Analysis of algorithms' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
