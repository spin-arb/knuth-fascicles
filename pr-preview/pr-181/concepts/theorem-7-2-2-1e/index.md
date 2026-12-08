# Theorem 7.2.2.1E (search-tree size of Algorithm X)

> Theorem E (Eppstein): Algorithm X with MRV on a strict n-option exact cover problem explores O(4^{n/5}) search-tree nodes, and Omega(7^{n/8}) can occur.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-1e/

Concept `theorem-7-2-2-1e`, type theorem.

# Theorem 7.2.2.1E (search-tree size of Algorithm X)

Theorem E (Eppstein): Algorithm X with MRV on a strict n-option exact cover problem explores O(4^{n/5}) search-tree nodes, and Omega(7^{n/8}) can occur.

- **Record**: `theorem-7-2-2-1e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-1e.toml))
- **Type**: theorem
- **Aliases**: Theorem E (Eppstein), doomsday function bound

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 34 (draft pagination); observed): Strict: no two options equal and no two items equal (any problem reduces to a strict one, exercise 179). Step X3 uses the MRV heuristic. Nodes are counted, not updates.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.34

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/exercises/), p. 172 (draft pagination); observed): Lower bound (exercise 182, D. Eppstein 2008): a strict problem with 8 options whose tree has 16 nodes and 7 solutions; n disjoint copies give 7^n solutions in a tree of (5 \* 7^n - 3)/2 nodes, with branching factor never above 3.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.172

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 36 (draft pagination); observed): The search tree of a strict exact cover problem with n options has O(4^{n/5}) = O(1.31951^n) nodes; it may have Omega(7^{n/8}) = Omega(1.27537^n).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.36
- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 35 (draft pagination); observed): Structure of a t-way branch on item i with options o_1..o_t: every item lies in at least t options; with s_p the number of options meeting o_p, sorted s_1 \<= ... \<= s_t, there is a unique t' in \[0..t\] with s_p = t + p - 1 for p \<= t'; for t' \> 0 the options take the nested forms o_1 = 'i_1', o_2 = 'i_1 i_2', ... (exercise 180).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.35
- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 35 (draft pagination); observed): Doomsday function: D(0) = D(1) = 1, D(n) = -infinity for n \< 0, and D(n) = max{d(n,t,t') : 1 \<= t \< n, 0 \<= t' \<= t} for n \>= 2, with d(n,t,0) = 1 + t D(n-t-1) and d(n,t,t') = t' + t' D(n-t-t'+1) + (t-t') D(n-t-t'-1) for t' \>= 1 (a term with zero multiplicity contributes 0). Every strict n-option problem's tree has at most D(n) nodes (p.36).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.35
- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/exercises/), p. 172 (draft pagination); observed): Answer 181: D(5n + r) = 4^n c_r - 1/3 for n \>= 3, 0 \<= r \< 5, with (c_0, ..., c_4) = (188, 248, 320, 425, 566)/96.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.172

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 36 (draft pagination); observed): D(0..21) = 1, 1, 2, 4, 5, 6, 10, 13, 17, 22, 31, 41, 53, 69, 94, 125, 165, 213, 283, 377, 501, 661; for n \>= 19 the maximum is attained only at t = 4, t' = 0, so D(n) = 1 + 4 D(n-5). Reproduced by research/inventory/concepts-dancing-links/check_formulas.py (which also confirms uniqueness of t = 4 for 19 \<= n \<= 39).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.36

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/exercises/), p. 83 (draft pagination); observed): The exact growth rate, lim sup of (max tree size over strict n-option problems)^{1/n}, is posed as research problem 183 (rated 46).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.83

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 36 (draft pagination); observed): Presented to Knuth by David Eppstein as a birthday greeting (blog post 11011110.github.io/blog/2008/01/10/analyzing-algorithm-x.html).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.36

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:thm-E` (no unit record yet) |
| defined | `v4b:7.2.2.1:thm-E` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 pp.34-36 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)) |
| → requires | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)): D(n) bounds the tree when step X3 uses MRV |
| → attributed-to | `person:david-eppstein` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.36 and exercise 182 (p.83) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.36: Theorem E bounds the size of the search tree of a strict exact cover problem with n options: O(4^(n/5)) and Omega(7^(n/8)); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | related | (observed) | item Q6424025, Knuth's Algorithm X: Algorithm for exact cover problem (enwiki 'Knuth's Algorithm X', rev 2570665542), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.34: the search tree is that of Algorithm X with MRV; a theorem about the item's algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | related | (observed) | article title is the enwiki sitelink of Q6424025 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.34: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
