# Theorem 7.2.2.1S (strong solutions exist)

> Theorem S: if an exact cover problem has a solution, it has one that avoids, for every canonical bipair, the half not containing the smallest option; so half of each bipair can be forbidden safely.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/theorem-7-2-2-1s/

Concept `theorem-7-2-2-1s`, type theorem.

# Theorem 7.2.2.1S (strong solutions exist)

Theorem S: if an exact cover problem has a solution, it has one that avoids, for every canonical bipair, the half not containing the smallest option; so half of each bipair can be forbidden safely.

- **Record**: `theorem-7-2-2-1s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-1s.toml))
- **Type**: theorem
- **Aliases**: Theorem S, bipair theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 43 (draft pagination); observed): A bipair (alpha, beta; alpha', beta') is four distinct options with alpha, beta disjoint, alpha', beta' disjoint and alpha + beta = alpha' + beta' as 0-1 vectors; solutions with alpha and beta correspond to solutions with alpha' and beta'.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.43
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): Fix any order of the options; a bipair is canonical if alpha \< beta, alpha \< alpha' and alpha' \< beta'. An exact cover is strong for a set of canonical bipairs if it never contains both alpha' and beta' of one of them.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.44

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): If an exact cover problem has a solution, it has a strong solution.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.44
- **proof** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): Write a solution as x_1..x_M; if it contains alpha', beta' of a canonical bipair, swapping them for alpha, beta gives another solution whose vector is lexicographically greater; repeat until strong.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.44

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): Perfect matching in K_{2q+1}: Omega(2^q q!) mems for Algorithm X; with Theorem S in natural option order, Theta(q^4) mems using Theta(q^3) of the Theta(q^4) bipairs; with a cleverer order Theta(q^2) mems and a search tree of 2q + 1 nodes, optimal (exercise 215).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.44

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 43 (draft pagination); observed): Arbitrary choices among overlapping bipairs can remove every solution: forbidding six careless halves in K_{3,3} perfect matching leaves no solutions.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.43

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:thm-S` (no unit record yet) |
| defined | `v4b:7.2.2.1:thm-S` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/local-equivalence/) | (observed) | pf5c:7.2.2.1 p.44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz)): Theorem S justifies excluding one half of each canonical bipair |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:193`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f6-textxt-193) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/) | p. 276, new line for answer 465 | cross-ref | Adds to answer 465 a pointer to the more general Theorem 7.2.2.1S. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: Theorem S: if an exact cover problem has a solution it has a strong one; a statement about covers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: a theorem about exact cover problems; related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
