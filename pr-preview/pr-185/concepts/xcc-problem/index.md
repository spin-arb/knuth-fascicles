# Exact covering with colors (XCC)

> Exact covering with colors: an exact cover problem whose secondary items carry colours in each option, so several chosen options may share a secondary item provided they agree on its colour. It contains ordinary exact cover and every constraint satisfaction problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/xcc-problem/

Concept `xcc-problem`, type problem.

# Exact covering with colors (XCC)

Exact covering with colors: an exact cover problem whose secondary items carry colours in each option, so several chosen options may share a secondary item provided they agree on its colour. It contains ordinary exact cover and every constraint satisfaction problem.

- **Record**: `xcc-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/xcc-problem.toml))
- **Type**: problem
- **Aliases**: XCC, exact cover with colors, color-controlled covering

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 24 (draft pagination); observed): N1 primary and N - N1 secondary items; M options, each with at least one primary item; a colour is assigned to the secondary items of each option ('x:c'; no colon means a colour unique to that option). Find all option sets in which every primary item occurs exactly once and every secondary item is assigned at most one colour.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.24

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 28 (draft pagination); observed): Every constraint satisfaction problem is an XCC problem (exercise 100): one primary item per constraint, one secondary item per variable, and one option per tuple the constraint allows, colouring each variable with its value. Answer 100 (p.142) encodes 0 \<= x1 \<= ... \<= x5 \<= 2 with x1 + x3 + x5 = 3, which has five solutions.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.28

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 24 (draft pagination); observed): Ordinary exact cover with secondary items is the special case with no explicit colours.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.24
- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 29 (draft pagination); observed): XCC is the case u_j = v_j = 1 of the MCC problem.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.29

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 23 (draft pagination); observed): Word-search construction (Fig. 71): one primary item per word and one secondary item per cell coloured by its letter; 27 names, 184 letters packed into 135 cells of a 15 x 15 array.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.23
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 27 (draft pagination); observed): Applications named: word rectangles, de Bruijn cycles and their 2D analogues, tetrad tiles, MacMahon's 24 four-coloured triangles in a hexagon (solutions counted 72 times by symmetry; an extension of Algorithm C divides out d! colour symmetries, exercise 122), sudoku and jigsaw sudoku (p.14).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.27

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/), p. 58 (draft pagination); observed): Knuth's summary: the colour codes are the section's most important 'takeaway', a significant generalisation of classical exact cover with an extraordinary number of applications.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz) p.58

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/7.2.2.1/) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| → specialises | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)): every XCC problem is the case u_j = v_j = 1 |
| → generalises | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/constraint-satisfaction-problem/) | (observed) | pf5c:7.2.2.1 p.28 and exercise 100 (p.70, answer p.142) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← solved by | [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-2-3s/) | (observed) | pf7a p.72 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← reduced from | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.38 (any CSP can be formulated as XCC) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dancing-cells/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.24-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [WTD (weighted) variable ordering, dom/wdeg](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dom-wdeg-heuristic/) | (observed) | pf7a pp.67-68 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/dynamic-variable-ordering/) | (observed) | pf7a pp.65-69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |
| ← specialised by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)): ordinary exact cover is a special case of XCC |
| ← generalised by | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz)) |
| ← reduced from | [Stratified tree and Chen subsets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/stratified-tree/) | (observed) | pf9c:7.2.2.9 exercise 12 p.13, answer p.17: Chen subsets are the solutions of an XCC problem ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc9c-ps-gz)) |
| ← approached by | [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/xcc-supports/) | (observed) | pf7a pp.69-72 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4b-textxt-30) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/) | p. 88, line $-10$ | wording | Corrects the phrasing about colours: an item's colour in any other option, rather than the colour of any other option. | (observed) |
| [`err4b.textxt:121`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4b-textxt-121) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/) | p. 438, in answer 98 | answer | Spells out the 6m options of the construction in answer 98, including coloured secondary items for the literals. | (observed) |
| [`err4b.textxt:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4b-textxt-129) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/) | p. 444, replacement for answer 114 | answer | Replaces answer 114 with P. Weigel's improved encoding of sudoku symmetry under a permutation alpha, with permutation items and secondary items; with transposition Algorithm C finds 30,258,432 solutions (first counted by E. Russell in 2005). | (observed) |
| [`err4b.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4b-textxt-144) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4b/) | p. 463, replacement for answer 171 | answer | Replaces answer 171 with an XCC formulation for labelling the Petersen graph's ten vertices with words, notes the 120-fold symmetry and how to break it, and reports two solutions in WORDS(834). | (observed) |
| [`err4f7.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f7-textxt-38) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f7/) | p. 54, line $-9$ | wording | Rewords 'secondary items of o union o-prime' as the secondary items of o and of o-prime. | (observed) |
| [`err4f7.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f7-textxt-45) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f7/) | p. 72, line $-12$ | math | Changes the index range of the array SS from s < T0 to s <= T0. | (observed) |
| [`err4f7.textxt:339`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f7-textxt-339) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f7/) | p. 289, more for that new section | answer | Adds the answer to new exercise 487 and an 8 by 8 puzzle on which Algorithm S needs 93 megamems against 59 gigamems for Algorithm C+. | (provisional) |
| [`err4f7.textxt:340`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f7-textxt-340) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f7/) | p. 289, still more for that new section | answer | Adds the answer to new exercise 488 (a large win for Algorithm S and domain consistency), a Latin-square fillomino and another solution to exercise 297. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.24: exact covering with colors, defined from primary and secondary items whose colours must agree; a covering problem; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.24: posed for computer solution (Algorithm C); related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.24: XCC generalises exact cover (several options may share a secondary item of one colour); related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.24: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
