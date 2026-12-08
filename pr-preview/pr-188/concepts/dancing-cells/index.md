# Dancing cells

> Knuth's sparse-set replacement for dancing links in exact-cover solvers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/dancing-cells/

Concept `dancing-cells`, type technique.

# Dancing cells

Knuth's sparse-set replacement for dancing links in exact-cover solvers.

- **Record**: `dancing-cells` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dancing-cells.toml))
- **Type**: technique
- **Aliases**: Solnon's dancing cells

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 62 (draft pagination); observed): One routine hide(i, c) replaces cover, hide, commit and purify: it removes each option of i's list (except, for secondary i with colour c != 0, those colouring i with c) from the lists of its other items; no unhide is needed. If a primary item is about to lose its last option, hide sets FLAG and stops so the search backtracks at once (exercises 313, 317).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.62
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 61 (draft pagination); observed): Memory layout (Table 3, for the toy problem 7.2.2.1-(49)): arrays ITEM, SET and NODE; NODE entries have fields ITM, LOC, CLR. SET\[i...\] lists where item i occurs, SET\[i-1\] is SIZE(i) and SET\[i-2\] is POS(i), the item's index in ITEM; spacers between options store the option lengths.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.61
- **invariant** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 62 (draft pagination); observed): ITEM/POS and SET/LOC are inverse pairs like DOM/IDOM: POS(ITEM\[k\]) = k, ITEM\[POS(i)\] = i, LOC(SET\[i\]) = i and SET\[LOC(x)\] = x (eqs. (114)-(115)); active items occupy ITEM\[0..ACTIVE-1\] and i's current options are SET\[i..i+SIZE(i)-1\], its domain when the XCC is seen as a CSP (eq. (116)); ITM and CLR never change.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.62

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 64 (draft pagination); observed): Extreme XC with all 2^n - 1 options on n = 15 items: all 1,382,958,545 solutions in 432 gigamems (313 mems per solution, 10.8 per update) against 611 gigamems (442, 15.2) for dancing links; 108,056,025 matchings of the 'bizarre' graph (q = r = 6) in 15.2 G against 19.4 G.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.64
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 64 (draft pagination); observed): On thirteen XCC benchmarks (table (119)) the dancing-cells/dancing-links time ratio ranges from 0.558 (O) to 5.816 (R); Knuth: you win some, you lose some, and it is not clear why. With the forced-move streamlining of Algorithm C+ (exercise 318, table (120)) the range becomes 0.557 to 3.515.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.64

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/), p. 61 (draft pagination); observed): Christine Solnon asked the author in 2020 whether sparse sets could compete with the dancing links at the core of Algorithm 7.2.2.1C; the answer was yes, she proposed the name 'dancing cells', and Algorithm 7.2.2.3C includes many of her ideas.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz) p.61

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/sparse-set/) | (observed) | pf7a p.61 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |
| → variant-of | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/dancing-links/) | (observed) | pf7a p.61 (sparse sets in place of doubly linked lists) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/xcc-problem/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |
| ← implemented by | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |
| ← implemented by | [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/algorithm-7-2-2-3s/) | (observed) | pf7a p.69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/mcc-sparse-set-method/) | (observed) | pf7a p.77 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f7-textxt-42) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f7/) | p. 63, near the top | cross-ref | Adds exercise 315 to a cross-reference near the top of page 63 and adds 'at a dangerous time' to a statement about domains becoming empty. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |
| [facetless-placements-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/verify/facetless-placements-second-reader/) | `research/verify/facetless-placements-second-reader/` | 3 observation | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: a sparse-set representation of the lists of Algorithm 7.2.2.1C (arrays ITEM, SET, NODE; Table 3); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | related | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: the structures of an XCC (exact covering with colours) solver; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: a data-structure design competing with doubly linked lists; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | related | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.63: the structures support backtracking (trail of sizes, Algorithm C); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | related | (observed) | item Q2393251 labelled Dancing Links (enwiki 'Dancing links'; [`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: the named predecessor: sparse sets replace the doubly linked lists of dancing links, 'exquisite choreography once again'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260 labelled exact cover (enwiki 'Exact cover'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: the problem family (XCC) that dancing cells serves; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikipedia/) | `en:Dancing links` | related | (observed) | article title is the enwiki sitelink of Q2393251 ([`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.61: article on the named predecessor technique; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)); the same placement was agreed earlier by [`research/verify/facetless-placements-second-reader/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/facetless-placements-second-reader/data/verdicts.tsv) |
