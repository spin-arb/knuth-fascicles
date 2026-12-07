# Dancing cells

> Knuth's sparse-set replacement for dancing links in exact-cover solvers.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/dancing-cells/

Concept `dancing-cells`, type technique.

# Dancing cells

Knuth's sparse-set replacement for dancing links in exact-cover solvers.

- **Record**: `dancing-cells` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/dancing-cells.toml))
- **Type**: technique
- **Aliases**: Solnon's dancing cells

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 62 (draft pagination); observed): One routine hide(i, c) replaces cover, hide, commit and purify: it removes each option of i's list (except, for secondary i with colour c != 0, those colouring i with c) from the lists of its other items; no unhide is needed. If a primary item is about to lose its last option, hide sets FLAG and stops so the search backtracks at once (exercises 313, 317).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.62
- **construction** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 61 (draft pagination); observed): Memory layout (Table 3, for the toy problem 7.2.2.1-(49)): arrays ITEM, SET and NODE; NODE entries have fields ITM, LOC, CLR. SET\[i...\] lists where item i occurs, SET\[i-1\] is SIZE(i) and SET\[i-2\] is POS(i), the item's index in ITEM; spacers between options store the option lengths.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.61
- **invariant** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 62 (draft pagination); observed): ITEM/POS and SET/LOC are inverse pairs like DOM/IDOM: POS(ITEM\[k\]) = k, ITEM\[POS(i)\] = i, LOC(SET\[i\]) = i and SET\[LOC(x)\] = x (eqs. (114)-(115)); active items occupy ITEM\[0..ACTIVE-1\] and i's current options are SET\[i..i+SIZE(i)-1\], its domain when the XCC is seen as a CSP (eq. (116)); ITM and CLR never change.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.62

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 64 (draft pagination); observed): Extreme XC with all 2^n - 1 options on n = 15 items: all 1,382,958,545 solutions in 432 gigamems (313 mems per solution, 10.8 per update) against 611 gigamems (442, 15.2) for dancing links; 108,056,025 matchings of the 'bizarre' graph (q = r = 6) in 15.2 G against 19.4 G.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.64
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 64 (draft pagination); observed): On thirteen XCC benchmarks (table (119)) the dancing-cells/dancing-links time ratio ranges from 0.558 (O) to 5.816 (R); Knuth: you win some, you lose some, and it is not clear why. With the forced-move streamlining of Algorithm C+ (exercise 318, table (120)) the range becomes 0.557 to 3.515.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.64

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/), p. 61 (draft pagination); observed): Christine Solnon asked the author in 2020 whether sparse sets could compete with the dancing links at the core of Algorithm 7.2.2.1C; the answer was yes, she proposed the name 'dancing cells', and Algorithm 7.2.2.3C includes many of her ideas.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz) p.61

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf7a/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/sparse-set/) | (observed) | pf7a p.61 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |
| → variant-of | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/dancing-links/) | (observed) | pf7a p.61 (sparse sets in place of doubly linked lists) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/xcc-problem/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |
| ← implemented by | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.63 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |
| ← implemented by | [Algorithm S (XCC with supports)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/algorithm-7-2-2-3s/) | (observed) | pf7a p.69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Sparse-set MCC solving (Algorithm F)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/mcc-sparse-set-method/) | (observed) | pf7a p.77 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/errata/#err4f7-textxt-42) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/v4f7/) | p. 63, near the top | cross-ref | Adds exercise 315 to a cross-reference near the top of page 63 and adds 'at a dangerous time' to a statement about domains becoming empty. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | broader external class | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | related | (provisional) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | broader external class | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Dancing links' is about Q2393251 ('Dancing Links') ([`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)); match strength is a judgement: Dancing Links, the technique it replaces (programs.html SSXCC0) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Exact cover' is about Q388260 ('exact cover') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: exact cover, the problem family its solvers address |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikipedia/) | `en:Dancing links` | related | (provisional) | article title confirmed as the enwiki sitelink of Q2393251 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q2393251 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
