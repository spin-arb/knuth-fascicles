# Primary and secondary items

> Splitting the items of an exact cover problem into primary (covered exactly once) and secondary (covered at most once) items; replaces slack options and is the hook for colours, symmetry breaking and many encodings.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/primary-and-secondary-items/

Concept `primary-and-secondary-items`, type technique.

# Primary and secondary items

Splitting the items of an exact cover problem into primary (covered exactly once) and secondary (covered at most once) items; replaces slack options and is the hook for colours, symmetry breaking and many encodings.

- **Record**: `primary-and-secondary-items` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/primary-and-secondary-items.toml))
- **Type**: technique
- **Aliases**: required and elective items, primary items, secondary items

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 7 (draft pagination); observed): Primary items must be covered exactly once, secondary items at most once; implemented by putting only primary items in the active list in step X1 (answer to exercise 8), so the solver never branches on a secondary item while choices still hide every option sharing any item.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.7
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 24 (draft pagination); observed): With colours, primary items are 'required' and secondary items 'elective'; an uncoloured secondary occurrence carries a colour unique to its option, so the at-most-once rule is the special case of colour consistency.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.24

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 8 (draft pagination); observed): Pairwise ordering gadget: alpha_j = 'a x_0 ... x_{j-1}' and beta_j = 'b x_j' for 0 \<= j \< m, with a, b primary and x's secondary, have exactly C(m+1,2) solutions, alpha_j with beta_k for j \<= k, since alpha_j knocks out beta_0..beta_{j-1}; this enforces an order constraint used for symmetry breaking (exercises 22-23). Exercise 20 achieves the same with O(m log m) entries.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.8

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 13 (draft pagination); observed): Choosing which items are primary matters enormously: sudoku puzzle (b) with only cell items primary grows from an 89-node to a 41,877-node tree; 3 x 20 pentominoes with cells secondary needs 1,086,521,921 nodes (p.17).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.13

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 6 (draft pagination); observed): n queens: items r_i, c_j (exactly one queen per row and column) and diagonals a_s, b_d (at most one). With slack options 'a_s', 'b_d' it needs n^2 + 4n - 2 binary variables (p.7); declaring the 4n - 2 diagonal items secondary removes the slack options entirely.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.6
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 8 (draft pagination); observed): Promoting secondary items to primary restricts solutions: requiring queens on the 2 + 4l longest diagonals (16 queens, l = 4: 18048 solutions in 2.7 G-mems with organ-pipe order).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/n-queens-problem/) | (observed) | pf5c:7.2.2.1 pp.6-8 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/local-equivalence/) | (observed) | pf5c:7.2.2.1 p.43 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)): a new secondary item excludes one half of a bipair |
| ← required by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:122`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f7-textxt-122) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f7/) | p. 161, line $-3$ of answer 20 | answer | Strengthens 'could be secondary' to 'should be secondary' in answer 20. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.6: secondary items, which must be covered at most once rather than exactly once, introduced for the n queens problem; a refinement within combinatorial covering; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.6: a refinement of the exact cover problem; related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.6: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
