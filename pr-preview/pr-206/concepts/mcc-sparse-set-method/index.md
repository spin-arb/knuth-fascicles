# Sparse-set MCC solving (Algorithm F)

> Multiple covering with colours solved on dancing-cells structures by binary branching on the first option of a chosen primary item, with per-item SLACK and BOUND.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mcc-sparse-set-method/

Concept `mcc-sparse-set-method`, type technique.

# Sparse-set MCC solving (Algorithm F)

Multiple covering with colours solved on dancing-cells structures by binary branching on the first option of a chosen primary item, with per-item SLACK and BOUND.

- **Record**: `mcc-sparse-set-method` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mcc-sparse-set-method.toml))
- **Type**: technique
- **Aliases**: Algorithm F (MCC with dancing cells), Stappers's Algorithm F

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 77 (draft pagination); observed): MCC: options are sets of items; each primary item i has an interval \[u_i .. v_i\] with u_i \<= v_i and v_i \> 0; a solution is a set of mutually compatible options (secondary colours agreeing) containing each primary item between u_i and v_i times; blank colours are unique, so two options blank on the same item are incompatible; XCC is the case u_i = v_i = 1.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.77

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 77 (draft pagination); observed): Binary branch on an option o (o in S or not); SIZE(i) counts i's current options; SLACK(i) = v_i - u_i is fixed and BOUND(i), initially v_i, drops when an option containing i is chosen (eq. (132)); items with SIZE 0 are made inactive, the problem being unsatisfiable if such an i is primary with u_i \> 0.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.77

### Results

- **formula** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 78 (draft pagination); observed): Item i with SIZE(i) = s faces a d_i-way choice of its first included option, d_i = SIZE(i) + 1 - (BOUND(i) monus SLACK(i)) with x monus y = max(x - y, 0); MRV picks minimum d_i, and d_i = 1 is a forced move (all options of i must be included), generalising SIZE(i) = 1 for XCC.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.78

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 78 (draft pagination); observed): Table (134) of fifteen MCC benchmarks: e.g. N (16 queens with no three in a line) 1786.8 G with dancing links against 87.4 G with dancing cells (MRV); T (Tullis's tapestry) 1081.4 G against 283.0 G with FRB; but D (5-queens domination) 4.2 G against 17.4 G, and W (Wainwright's partridge puzzle, n = 6) 3048.4 G with WTD against 4.7 G with MRV.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.78

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 79 (draft pagination); observed): The results are the tip of an iceberg: other branching strategies and problem families remain, a portfolio of techniques is expected to evolve, and many of these problems lie at the edge of feasibility.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.79

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/), p. 77 (draft pagination); observed): Filip Stappers showed in 2023 that MCC problems suit dancing cells, extending Algorithm B to Algorithm F (exercise 352), which usually beats Algorithm 7.2.2.1M.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz) p.77

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mcc-problem/) | (observed) | pf7a pp.76-78 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/dancing-cells/) | (observed) | pf7a p.77 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |
| → requires | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/mcc-problem/) | (observed) | pf7a p.77 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.77: multiple covering with colours: each primary item covered between u_i and v_i times; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.77: Algorithm F is recursive two-way branching (o in S or not) on subproblems; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.77: Stappers's extension rests on dancing-cells structures with SLACK and BOUND fields; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
