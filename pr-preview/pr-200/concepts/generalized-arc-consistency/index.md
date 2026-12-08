# Domain consistency (DC)

> Keep every active binding viable (Definition V) during a CSP search, by filtering domains after each branch; Knuth's measurements show when this look-ahead repays its cost over forward consistency. (The record id follows the constraint-programming name, generalised arc consistency; that identificati

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/generalized-arc-consistency/

Concept `generalized-arc-consistency`, type technique.

# Domain consistency (DC)

Keep every active binding viable (Definition V) during a CSP search, by filtering domains after each branch; Knuth's measurements show when this look-ahead repays its cost over forward consistency. (The record id follows the constraint-programming name, generalised arc consistency; that identification is our judgement and is not made on these pages.)

- **Record**: `generalized-arc-consistency` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/generalized-arc-consistency.toml))
- **Type**: technique
- **Aliases**: domain consistency, DC, maintaining domain consistency

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 51 (draft pagination); observed): DC holds when every value in every active domain has a supporting tuple in every constraint on that variable (Definition V).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.51

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 54 (draft pagination); observed): 16 queens (14772512 solutions): the plain backtrack tree has 1,141,190,303 nodes; as exact cover with Algorithm 7.2.2.1X (forward consistency and MRV) 193,021,021 nodes, a 6-fold reduction; maintaining full DC before each branch 139,562,927 nodes, under 10 per solution; with symmetry (exercise 483) about 5 million.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.54
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 54 (draft pagination); observed): Time per node decides: the bitwise backtracker (Algorithm 7.2.2W) finds all 16-queens solutions in 9 G against 40 G for Algorithm 7.2.2.1X; the 5-meganode DC method of exercise 483 with C. Bessiere's AC6 (Artificial Intelligence 65, 1994) still needs 26 G.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.54
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 55 (draft pagination); observed): Knuth found FC faster than DC in most problems he studied; preprocessing an XCC with Algorithm 7.2.2.1P is like applying DC once. D. Sabin and E. Freuder (LNCS 874, 1994) showed random CSPs with suitable parameters favour DC, but random problems can mislead.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.55
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 56 (draft pagination); observed): Exercise 283: the (n-1,n)-modstep tree has about 2^n n nodes under FC but about n^(3/2) under DC. The (23,24) case: Algorithm 7.2.2.1C finds its 575 solutions in 267 gigamems, Algorithm S in 29 megamems.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.56
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 56 (draft pagination); observed): Slow growth permutations (p_{k+1} \<= p_k + 1; 2^(n-1) of them, exercise 287), n = 24: Algorithm 7.2.2.1C takes 3 teramems and a 3.5-giganode tree, Algorithm S 96 gigamems and 42 meganodes; but an improved model (exercise 288) lets Algorithm 7.2.2.1C win with FC only (17.4 gigamems, 33.6 meganodes) while Algorithm S slows to 132 G.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.56
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 56 (draft pagination); observed): Algorithm S beats Algorithm 7.2.2.1C on modstep for n \>= 8 and on slow growth for n \>= 12, but is usually worse than the best FC methods on Section 7.2.2.1's problems; exceptions include double word squares, alphabet blocks, radio link frequency assignment (RLFAP; Cabon, de Givry, Lobjois, Schiex and Warners, Constraints 4, 1999) and fillomino puzzles (exercises 289-297).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.56
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 74 (draft pagination); observed): On thirteen XCC benchmarks (table (130)) FC was always the method of choice, marginally (D, O, R, Y) or spectacularly (L, S); DC sometimes even gave larger trees (C, R, S) yet cut nodes by an order of magnitude on H, O, U, Y (65-fold on O); mems per node ranged from about 200 (FC on L, M, S) to over 100,000 (DC on U, Y) and a million (O).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.74
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 74 (draft pagination); observed): On eleven problems chosen as hard for FC (table (131): A, E, F, G, I, N, P, T, V, Z) a DC variant of Algorithm S won all but G, where the FRB heuristic with FC won (41.7 G); e.g. Z (the (23,24)-modstep) 203.7 G with the best FC against 29.4 M with DC-MRV, F (a fillomino) 10.5 G against 139.1 M with DC-WTD.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.74

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 55 (draft pagination); observed): (d,n)-modstep problem: d-ary sequences x0...x_{n-1} with each next value equal to the current one or one more mod d (eq. (93)); for d = 3, n = 4 there are 15 solutions. For d = 4, n = 5 after x0 \<- 0, FC reduces two domains while DC also shrinks the other two.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.55

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/constraint-satisfaction-problem/) | (observed) | pf7a pp.50-56 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → requires | [Definition V (viable and weakly viable bindings; forward and domain consistency)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/definition-7-2-2-3v/) | (observed) | pf7a p.51 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← implemented by | [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/xcc-supports/) | (observed) | pf7a p.70 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.51, 54: maintaining domain consistency prunes the search tree (16 queens: 139,562,927 nodes); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.51: domain consistency: every active binding has a supporting tuple in every constraint on its variable; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010207` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Discrete space search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.54: a look-ahead that shrinks the search tree, traded against time per node; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q3407510`](https://www.wikidata.org/wiki/Q3407510) | related | (provisional) | Wikidata item 'local consistency' (no English description), enwiki sitelink en:Local_consistency, fetched from Special:EntityData rev 2577669908 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the item's article (target of enwiki 'Arc consistency') defines generalised arc consistency as one local consistency; the record does not name the general notion, so not broadMatch |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Local_consistency`](https://en.wikipedia.org/wiki/Local_consistency) | related | (provisional) | enwiki sitelink of Wikidata Q3407510 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the item's article (target of enwiki 'Arc consistency') defines generalised arc consistency as one local consistency; the record does not name the general notion, so not broadMatch |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
