# Multiple covering with colors (MCC)

> Multiple covering with colors: each primary item must be covered a number of times within a prescribed interval [u..v], with colour-consistent secondary items. It contains XCC (u = v = 1) and the classical set cover problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mcc-problem/

Concept `mcc-problem`, type problem.

# Multiple covering with colors (MCC)

Multiple covering with colors: each primary item must be covered a number of times within a prescribed interval [u..v], with colour-consistent secondary items. It contains XCC (u = v = 1) and the classical set cover problem.

- **Record**: `mcc-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mcc-problem.toml))
- **Type**: problem
- **Aliases**: MCC, covering with multiplicities and colors, exact cover with multiplicities

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 29 (draft pagination); observed): N items, N1 primary; primary item j has interval \[u_j .. v_j\], 0 \<= u_j \<= v_j, v_j \> 0; M options with at least one primary item each, secondary items coloured as in XCC. Find all option sets in which each primary item j occurs between u_j and v_j times and each secondary item has at most one colour. In matrix terms: row subsets whose column sums lie in given intervals.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.29

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 28 (draft pagination); observed): Wainwright's partridge puzzle: items #k with multiplicity k (k squares of side k) and N^2 cells, N = 1 + ... + n; options '#k' plus the k^2 cells of a k x k placement, (N+1-k)^2 of them for each k.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.28
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 30 (draft pagination); observed): Queen domination: primary items ij with multiplicity \[1..m\] and # with multiplicity m; one option per queen placement listing # and the cells it attacks (including its own).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.30
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 31 (draft pagination); observed): Word rectangles with few letters: primary items for rows and columns, letter counters #A..#Z with options '#A A:0' and '#A A:1 #', and # of multiplicity 8; six 4 x 5 rectangles use only eight distinct letters.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.31

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 29 (draft pagination); observed): u_j = v_j = 1 gives XCC; u_j = 1, v_j = M with no secondary items gives the classical (not necessarily exact) cover problem of Section 7.2.2.6.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.29

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 28 (draft pagination); observed): Partridge puzzle: no perfect packing for n = 6 or 7, thousands for n = 8; giving #1, #2, #3 multiplicities \[0..13\], \[0..2\], \[0..3\] makes n = 5 unsolvable, proving at least 13 cells stay empty (p.29).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.28
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 30 (draft pagination); observed): All 4860 ways for 5 queens to dominate the 8 x 8 board, in 13 G-mems; edits of options and multiplicities give 284 (no edge queens), 880 (none near the middle), 200 (all on black), 3248 (\[1..4\] everywhere), 96 (\[1..3\]) and other counts.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| → generalises | [Set cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/set-cover-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): u_j = 1, v_j = M without secondary items is the cover problem of 7.2.2.6 |
| ← solved by | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.31-34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mcc-sparse-set-method/) | (observed) | pf7a pp.76-78 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mcc-sparse-set-method/) | (observed) | pf7a p.77 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← specialised by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): every XCC problem is the case u_j = v_j = 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f5-textxt-142) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f5/) | p. 250, new copy following the displayed solutions in answer 109 | answer | Answer 109: adds Windsor's suggestion of an empty-cell item E, so MCC solutions with a bounded number of E's are connected or contain a cycle. | (observed) |
| [`err4f5.textxt:211`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f5-textxt-211) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f5/) | p. 355, line 14 of answer 445 | typo | Answer 445: fixes the font span on 'MCC problem'. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.29: MCC: each primary item covered between u_j and v_j times by the chosen options; a covering problem; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`90C10`](https://zbmath.org/classification/?q=cc%3A90C10) Integer programming | related | (observed) | code and label 'Integer programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.29: in matrix terms, all subsets of 0-1 rows whose sum lies in prescribed intervals: an integer feasibility problem, related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q1192100`](https://www.wikidata.org/wiki/Q1192100) | related | (observed) | item Q1192100, set cover problem: classical problem in combinatorics (enwiki 'Set cover problem', rev 2361565883), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.29: the special case u_j = 1, v_j = M without secondary items is the classical not-necessarily-exact cover problem; the item (an optimisation problem) is related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Set_cover_problem`](https://en.wikipedia.org/wiki/Set_cover_problem) | related | (observed) | article title is the enwiki sitelink of Q1192100 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.29: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
